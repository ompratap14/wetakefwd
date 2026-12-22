import os
from contextlib import closing
import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch, Mock

import requests
from werkzeug.security import generate_password_hash
import app as site


class WebsiteTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.database = patch.object(site, "DB_PATH", Path(self.temp.name) / "leads.db")
        self.database.start()
        self.addCleanup(self.database.stop)
        self.env = patch.dict(os.environ, {}, clear=True)
        self.env.start()
        self.addCleanup(self.env.stop)
        self.client = site.app.test_client()
        self.values = dict(name="Test visitor", email="test@example.com", company="", service="Not sure yet", message="Test enquiry")

    def test_ai_sample_is_on_the_indexable_india_service_page_only(self):
        national = "/ai-development-services-india"
        delhi = "/ai-development-company-delhi"
        home = "https://www.wetakefwd.online"
        page = self.client.get(national)
        city = self.client.get(delhi)
        sitemap = self.client.get("/sitemap.xml")
        self.assertEqual(page.status_code, 200)
        self.assertIn(b'content="index,follow,max-image-preview:large"', page.data)
        self.assertIn(b'ILLUSTRATIVE DEMO / SAMPLE DATA', page.data)
        self.assertIn(b'Sample Onboarding Policy, section 2', page.data)
        self.assertIn(b'routes the question to the policy owner', page.data)
        self.assertIn(b'href="/#contact"', page.data)
        self.assertIn((home + national + "</loc>").encode(), sitemap.data)
        self.assertIn(b'content="noindex,follow"', city.data)
        self.assertNotIn(b'ILLUSTRATIVE DEMO / SAMPLE DATA', city.data)
        self.assertNotIn((home + delhi + "</loc>").encode(), sitemap.data)

    def test_local_automation_examples(self):
        for city in ('mathura', 'ghaziabad', 'agra', 'aligarh', 'noida'):
            path = '/ai-automation/' + city
            self.assertIn(path, self.client.get('/ai-automation-services-india').get_data(as_text=True))
            self.assertIn(site.SITE_URL + path, self.client.get('/sitemap.xml').get_data(as_text=True))
            self.assertNotIn('href="' + path + '"', self.client.get('/services').get_data(as_text=True))
            self.assertIn('Illustrative test', self.client.get(path).get_data(as_text=True))

    def test_roadmap_resource(self):
        import csv
        with (Path(__file__).parent / 'static/resources/ai-roadmap.csv').open(encoding='utf-8') as template:
            rows = list(csv.reader(template))
        self.assertEqual([len(row) for row in rows], [10]*5)
        self.assertEqual([int(r[2])*(int(r[3])-int(r[4]))/60-int(r[5]) for r in rows[1:3]], [17, 3])
        guide = self.client.get('/guides/ai-strategy-roadmap-for-business').data
        self.assertIn(b'id="roadmap-template"', guide)
        self.assertIn(b'/static/resources/ai-roadmap.csv', guide)
        self.assertIn(b'prevent duplicate quotes', self.client.get('/ai-agency-gurgaon').data)

    def test_roadmap_buyer_path_and_direct_worksheet(self):
        guide = self.client.get('/guides/ai-strategy-roadmap-for-business').get_data(as_text=True)
        service = self.client.get('/ai-automation-services-india').get_data(as_text=True)
        self.assertIn('href="/ai-automation-services-india">Explore AI automation services', guide)
        self.assertIn('href="/tools/automation-pilot-worksheet">Open the free automation pilot worksheet', service)
        self.assertIn('href="/#contact"', service)
        self.assertIn('href="/#contact"', guide)
        self.assertIn('href="/static/resources/ai-roadmap.csv"', guide)
        self.assertEqual(self.client.get('/tools/automation-pilot-worksheet').status_code, 200)

    def test_pages_and_primary_contact_link(self):
        for path in (["/", "/about", "/services", "/work", "/guides", "/ai-for-business", "/tools", "/tools/automation-opportunity-calculator", "/tools/ai-workflow-readiness-assessment", "/privacy", "/terms", "/robots.txt", "/sitemap.xml", "/llms.txt"] +
                     ["/services/" + s["slug"] for s in site.SERVICES] +
                     ["/work/" + case["slug"] for case in site.CASE_STUDIES] +
                     [page["path"] for page in site.SEO_PAGES]):
            with self.subTest(path=path):
                with self.client.get(path) as response:
                    self.assertEqual(response.status_code, 200)
        self.assertIn(b'Start a project', self.client.get("/").data)
        self.assertIn(b'class="floating-project-cta"', self.client.get("/").data)
        self.assertIn(b'>Tools</a>', self.client.get("/").data)
        self.assertIn(b"/services/ongoing-support", self.client.get("/services").data)
        self.assertEqual(self.client.get("/services/unknown").status_code, 404)

    def test_public_pages_have_distinct_seo_metadata_and_brand_logo(self):
        paths = (["/", "/about", "/services", "/ai-for-business"] + ["/services/" + s["slug"] for s in site.SERVICES] +
                 [page["path"] for page in site.SEO_PAGES])
        titles = set()
        for path in paths:
            with self.subTest(path=path):
                html = self.client.get(path).get_data(as_text=True)
                self.assertIn(f'<link rel="canonical" href="{site.SITE_URL}{path}">', html)
                self.assertIn('<meta name="description" content="', html)
                self.assertIn('/static/images/official-logo.png', html)
                self.assertEqual(html.count('<h1'), 1)
                title = html.split('<title>', 1)[1].split('</title>', 1)[0]
                self.assertNotIn(title, titles)
                titles.add(title)
        home = self.client.get('/').get_data(as_text=True)
        self.assertIn('AI-powered operator uses technology to move faster', home)
        self.assertIn('action="https://api.web3forms.com/submit"', home)
        self.assertIn('name="redirect" value="https://www.wetakefwd.online/thank-you/"', home)
        self.assertIn('"@type": "Organization"', home)
        self.assertIn('"@type": "WebSite"', home)
        self.assertIn('WeTakeForward', home)
        self.assertIn('/ai-development-services-india', home)
        clinic = self.client.get('/ai-automation-for-clinics-delhi-ncr').get_data(as_text=True)
        self.assertIn('Free 20-minute AI Automation Audit', clinic)
        self.assertIn('"@type": "Offer"', clinic)
        self.assertNotIn('class="intro-skip"', home)
        self.assertIn('Your next growth move isn', home)
        self.assertIn('builds AI automation, custom software and connected digital systems', home)
        self.assertIn('https://insights.wetakefwd.online/article/ai-for-business-use-cases', home)
        self.assertIn('data-quick-signup', home)
        self.assertIn('No account and no separate signup page', home)
        self.assertIn('name="consent"', home)
        self.assertIn('I agree to receive occasional AI and automation emails', home)
        self.assertIn('Your email is sent to WeTakeFWD only for these updates', home)
        self.assertIn('<em>It', home)
        self.assertNotIn('data-video-intro', home)
        self.assertIn('Watch our introduction', home)
        self.assertIn('<video controls playsinline preload="none"', home)
        self.assertNotIn('<video data-intro-video autoplay', home)
        self.assertIn('/static/images/brands/wva-homepage.webp', home)
        self.assertIn('/static/images/brands/dr-lokman-das-public-school-homepage.webp', home)
        self.assertIn('/static/video/wetakefwd-intro.mp4', home)
        self.assertIn('playsinline', home)
        self.assertIn('/static/js/premium.js', home)
        self.assertIn('We can only see a short distance ahead', home)
        self.assertIn('/static/images/alan-turing-1951.jpg', home)
        self.assertIn('<meta name="viewport" content="width=device-width,initial-scale=1">', home)
        self.assertEqual(home.count('GTM-PFS3L983'), 2)
        self.assertNotIn('GTM-MH9995L4', home)
        directory = self.client.get('/services').get_data(as_text=True)
        self.assertIn('data-filter="systems"', directory)
        self.assertIn('data-filter-count', directory)
        service = self.client.get('/services/ai-business-automation').get_data(as_text=True)
        self.assertIn('data-example-tab="future"', service)
        self.assertIn('data-example-panel="future" hidden', service)
        sitemap = self.client.get('/sitemap.xml').get_data(as_text=True)
        indexable_count = (7 + len(site.SERVICES) + len([page for page in site.SEO_PAGES if not page.get('noindex')]) +
                           2 + 1 + len(site.CASE_STUDIES) + 1 + len(site.GUIDES))
        self.assertEqual(sitemap.count('<url>'), indexable_count)
        self.assertEqual(sitemap.count('<lastmod>'), indexable_count)
        self.assertIn('<priority>1.0</priority>', sitemap)
        self.assertIn(f'<loc>{site.SITE_URL}/privacy</loc>', sitemap)
        self.assertIn(f'<loc>{site.SITE_URL}/terms</loc>', sitemap)
        self.assertIn(f'<loc>{site.SITE_URL}/tools/automation-opportunity-calculator</loc>', sitemap)
        self.assertIn(f'<loc>{site.SITE_URL}/tools/ai-workflow-readiness-assessment</loc>', sitemap)
        self.assertIn(f'<loc>{site.SITE_URL}/tools</loc>', sitemap)
        calculator = self.client.get('/tools/automation-opportunity-calculator').get_data(as_text=True)
        self.assertIn('AI Automation ROI Calculator', calculator)
        self.assertIn('data-automation-calculator', calculator)
        self.assertIn('"@type": "WebApplication"', calculator)
        readiness = self.client.get('/tools/ai-workflow-readiness-assessment').get_data(as_text=True)
        self.assertIn('AI Workflow Readiness Assessment', readiness)
        self.assertIn('data-readiness-assessment', readiness)
        self.assertIn('data-readiness-form', readiness)
        self.assertIn('ai-readiness-assessment.js', readiness)
        self.assertIn('"@type": "WebApplication"', readiness)
        self.assertIn('"@type": "FAQPage"', readiness)
        tools = self.client.get('/tools').get_data(as_text=True)
        self.assertIn('Free AI Tools for Business', tools)
        self.assertIn('/tools/ai-workflow-readiness-assessment', tools)
        self.assertIn('/tools/automation-opportunity-calculator', tools)
        self.assertIn('"@type": "CollectionPage"', tools)
        self.assertIn('"@type": "FAQPage"', tools)
        about = self.client.get('/about').get_data(as_text=True)
        self.assertIn('AboutPage', about)
        self.assertIn('What is', about)
        self.assertIn('shortened form of “We Take Forward.”', about)
        with self.client.get('/robots.txt') as robots_response:
            self.assertIn('OAI-SearchBot', robots_response.get_data(as_text=True))
        privacy = self.client.get('/privacy').get_data(as_text=True)
        self.assertIn('Email updates', privacy)
        self.assertIn('Subscription is optional', privacy)

    def test_core_services_have_distinct_buyer_guides_and_enquiry_links(self):
        cases = [
            ("/ai-automation-services-india", "What an automation pilot should prove", "/tools/automation-opportunity-calculator", "ai-automation-buyer-page"),
            ("/web-development", "What to check before your website goes live", "/work/woodland-affairs-website-redesign", "website-development-buyer-page"),
            ("/website-redesign", "Decide what to keep before you redesign", "/work/woodland-affairs-website-redesign", "website-redesign-buyer-page"),
            ("/custom-software-development", "What to agree before a custom software build", "/work/dhumari-public-school-app", "custom-software-buyer-page"),
        ]
        for path, heading, target, tracking in cases:
            with self.subTest(path=path):
                response = self.client.get(path)
                self.assertEqual(response.status_code, 200)
                page = response.get_data(as_text=True)
                self.assertIn(f'id="buyer-brief-title">{heading}', page)
                self.assertIn(f'href="{target}"', page)
                self.assertIn(f'href="/#contact" data-track="audit_cta" data-track-location="{tracking}"', page)
                self.assertIn(f'rel="canonical" href="https://www.wetakefwd.online{path}"', page)
        whatsapp = self.client.get("/services/whatsapp-crm-automation").get_data(as_text=True)
        self.assertIn('name="description" content="Capture WhatsApp enquiries, assign them in your CRM', whatsapp)
        self.assertNotIn('id="buyer-brief-title"', whatsapp)

    def test_worksheet_opens_in_browser_and_keeps_a_plain_text_fallback(self):
        sheet = "/tools/automation-pilot-worksheet"
        original = "/static/resources/automation-pilot-worksheet.txt"
        alternative = "/static/resources/automation-pilot-worksheet-download.txt"
        original_response = self.client.get(original)
        self.assertEqual(original_response.status_code, 307)
        self.assertEqual(original_response.headers["Location"], sheet)
        page = self.client.get(sheet).get_data(as_text=True)
        self.assertIn('id="baseline"', page)
        self.assertIn('aria-describedby="baseline-hint"', page)
        self.assertIn("Print or save as PDF", page)
        self.assertIn("noindex,follow", page)
        self.assertIn(f'href="{alternative}" download', page)
        self.assertNotIn("<form", page)
        with self.client.get(alternative) as response:
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.mimetype, "text/plain")
            self.assertIn(b"ONE-WORKFLOW AUTOMATION PILOT", response.data)
        guide = self.client.get("/guides/business-processes-to-automate-first").get_data(as_text=True)
        self.assertIn(f'href="{sheet}"', guide)

    def test_redesign_guidance_connects_existing_case_and_enquiry_guide(self):
        redesign = self.client.get("/website-redesign").get_data(as_text=True)
        self.assertIn("Choose a refresh, a redesign or a rebuild", redesign)
        self.assertIn("What affects the cost of a website redesign?", redesign)
        self.assertIn('href="/guides/website-whatsapp-enquiry-to-crm"', redesign)
        self.assertIn('href="/website-redesign">Redesign an existing website',
                      self.client.get("/web-development").get_data(as_text=True))

    def test_automation_services_have_distinct_jobs_and_connect_to_each_other(self):
        ai = self.client.get("/ai-automation-services-india").get_data(as_text=True)
        process = self.client.get("/business-automation-services").get_data(as_text=True)
        self.assertIn("interpret free-text enquiries", ai)
        self.assertIn('href="/business-automation-services">rules-based business process automation', ai)
        self.assertIn("when the next action follows a rule", process)
        self.assertIn('href="/ai-automation-services-india">AI workflow automation with human review', process)

    def test_ai_automation_cost_and_handover_guidance_is_visible(self):
        html = self.client.get("/ai-automation-services-india").get_data(as_text=True)
        self.assertIn("What does a one-workflow automation cost?", html)
        self.assertIn("Plan the handover before launch", html)
        self.assertIn("at your normal volume and during a busy month", html)
        self.assertIn('href="/tools/automation-pilot-worksheet"', html)
        self.assertIn("What should I share to get an automation estimate?", html)
        self.assertIn('id="pilot-worksheet"', self.client.get("/guides/business-processes-to-automate-first").get_data(as_text=True))

    def test_service_hub_and_evidence_paths_are_connected(self):
        hub = self.client.get("/services").get_data(as_text=True)
        primary_section = hub.split('aria-labelledby="primary-services-heading"', 1)[1].split("</section>", 1)[0]
        for path in ("/ai-automation-services-india", "/web-development", "/custom-software-development"):
            self.assertIn(f'href="{path}"', primary_section)
        school = self.client.get("/work/dhumari-public-school-app").get_data(as_text=True)
        self.assertIn('href="/custom-software-development">Explore custom software development', school)
        redesign = self.client.get("/work/woodland-affairs-website-redesign").get_data(as_text=True)
        self.assertIn('href="/web-development">Explore website development services', redesign)
        guide = self.client.get("/guides/business-processes-to-automate-first").get_data(as_text=True)
        self.assertIn('href="/tools">free WeTakeFWD business tools', guide)

    def test_ai_for_business_pillar_is_indexable_and_connected(self):
        html = self.client.get('/ai-for-business').get_data(as_text=True)
        self.assertIn('<link rel="canonical" href="https://www.wetakefwd.online/ai-for-business">', html)
        self.assertIn('index,follow,max-image-preview:large', html)
        self.assertIn('AI Strategy and Roadmap for Business', html)
        self.assertIn('RAG and AI Knowledge Systems for Business', html)
        self.assertIn('AI Evaluation and Governance for Business', html)
        self.assertIn('"@type": "CollectionPage"', html)
        self.assertIn('"@type": "FAQPage"', html)
        self.assertIn('AI Use Cases for Business: 12 Practical Workflows for 2027', html)
        self.assertIn('/ai-for-business', self.client.get('/guides').get_data(as_text=True))
        self.assertIn('>AI Hub</a>', self.client.get('/').get_data(as_text=True))

    def test_automation_guides_link_to_each_other_and_have_distinct_intents(self):
        workflow_path = "/guides/business-processes-to-automate-first"
        costs_path = "/guides/how-ai-can-reduce-operational-expenses"
        workflow = self.client.get(workflow_path).get_data(as_text=True)
        costs = self.client.get(costs_path).get_data(as_text=True)
        self.assertIn("5 Business Processes You Should Stop Doing Manually", workflow)
        self.assertIn("How AI Can Reduce Operational Expenses", costs)
        self.assertIn("freeing 44 hours", costs)
        cover = "/static/images/guides/operational-expenses-cover.webp"
        self.assertIn(f'property="og:image" content="{site.SITE_URL}{cover}"', costs)
        self.assertIn(f'src="{cover}" width="1200" height="675"', costs)
        self.assertIn("The chart does not show measured costs or predict savings.", costs)
        self.assertIn(f'src="{cover}"', self.client.get("/guides").get_data(as_text=True))
        self.assertNotIn(cover, workflow)
        with self.client.get(cover) as response:
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.mimetype, "image/webp")
        self.assertIn(f'href="{costs_path}"', workflow)
        self.assertIn(f'href="{workflow_path}"', costs)
        self.assertIn('href="/guides/ai-automation-roi-calculator-india"', costs)
        self.assertIn('id="pilot-worksheet"', workflow)
        self.assertIn(f'href="/tools/automation-pilot-worksheet"', workflow)

    def test_evergreen_guides_are_indexable_and_discoverable(self):
        index_html = self.client.get('/guides').get_data(as_text=True)
        sitemap = self.client.get('/sitemap.xml').get_data(as_text=True)
        self.assertIn('AI guides for', index_html)
        self.assertIn('"@type": "CollectionPage"', index_html)
        for guide in site.GUIDES:
            with self.subTest(slug=guide['slug']):
                path = f"/guides/{guide['slug']}"
                html = self.client.get(path).get_data(as_text=True)
                self.assertIn(f'<link rel="canonical" href="{site.SITE_URL}{path}">', html)
                self.assertIn('index,follow,max-image-preview:large', html)
                self.assertIn('"@type": "Article"', html)
                self.assertIn('"@type": "FAQPage"', html)
                self.assertIn(guide['title'], html)
                self.assertIn(f'<loc>{site.SITE_URL}{path}</loc>', sitemap)

    def test_whatsapp_crm_integration_page_sets_clear_setup_and_messaging_expectations(self):
        page = self.client.get("/services/whatsapp-crm-automation").get_data(as_text=True)
        self.assertIn('id="whatsapp-crm-integration">How WhatsApp CRM integration works', page)
        self.assertIn("built-in connector fits", page)
        self.assertIn("Do we need to automate customer replies?", page)
        self.assertIn('href="/guides/website-whatsapp-enquiry-to-crm"', page)
        self.assertIn('data-track-location="whatsapp-crm-hero"', page)
        self.assertIn('rel="canonical" href="https://www.wetakefwd.online/services/whatsapp-crm-automation"', page)

    def test_website_whatsapp_enquiry_guide_supports_service_and_has_publish_date(self):
        path = "/guides/website-whatsapp-enquiry-to-crm"
        service = "/services/whatsapp-crm-automation"
        page = self.client.get(path).get_data(as_text=True)
        self.assertIn("Run four tests before customers use it", page)
        self.assertIn(f'href="{service}"', page)
        self.assertIn('"datePublished": "2026-12-08"', page)
        self.assertIn(f'href="{path}"', self.client.get(service).get_data(as_text=True))
        self.assertIn(f'href="{path}"', self.client.get("/guides").get_data(as_text=True))
        self.assertIn(f'<loc>{site.SITE_URL}{path}</loc><lastmod>2026-12-08</lastmod>',
                      self.client.get("/sitemap.xml").get_data(as_text=True))

    def test_ai_development_cluster_answers_buyer_intent(self):
        service = self.client.get('/ai-development-services-india').get_data(as_text=True)
        guide_path = '/guides/ai-development-services-india-cost-process-use-cases'
        guide = self.client.get(guide_path).get_data(as_text=True)
        self.assertIn('AI Development Services in India', service)
        self.assertIn('What affects AI development cost?', service)
        self.assertIn('From business problem', service)
        self.assertIn(guide_path, service)
        self.assertIn('/tools/automation-opportunity-calculator', service)
        self.assertIn('AI Development Services in India: Cost, Process and Use Cases', guide)
        self.assertIn('/ai-development-services-india', guide)

    def test_2027_guides_are_substantial_and_transparent(self):
        for slug in ('ai-trends-business-2027', 'ai-small-business-india-2027', 'ai-agents-business-2027'):
            with self.subTest(slug=slug):
                page = self.client.get(f'/guides/{slug}').get_data(as_text=True)
                self.assertIn('2027', page)
                self.assertIn('EDITORIAL NOTE', page)
                self.assertIn('published 1 December 2026', page)
                self.assertIn(f'<link rel="canonical" href="https://www.wetakefwd.online/guides/{slug}">', page)

    def test_search_growth_guides_are_indexable_and_interlinked(self):
        slugs = ('ai-use-cases-by-department', 'ai-implementation-plan-90-days', 'ai-readiness-checklist-business', 'rag-vs-fine-tuning-business')
        sitemap = self.client.get('/sitemap.xml').get_data(as_text=True)
        hub = self.client.get('/ai-for-business').get_data(as_text=True)
        for slug in slugs:
            with self.subTest(slug=slug):
                path = f'/guides/{slug}'
                page = self.client.get(path).get_data(as_text=True)
                self.assertEqual(self.client.get(path).status_code, 200)
                self.assertIn(f'<loc>{site.SITE_URL}{path}</loc>', sitemap)
                self.assertIn(f'<link rel="canonical" href="{site.SITE_URL}{path}">', page)
                self.assertIn('Related practical guides', page)
                self.assertIn(path, hub)

    def test_case_studies_are_real_work_pages_and_indexable(self):
        self.assertEqual(len(site.CASE_STUDIES), 5)
        sitemap = self.client.get('/sitemap.xml').get_data(as_text=True)
        work = self.client.get('/work').get_data(as_text=True)
        for case in site.CASE_STUDIES:
            with self.subTest(slug=case['slug']):
                path = f"/work/{case['slug']}"
                self.assertIn(path, work)
                self.assertIn(f"<loc>{site.SITE_URL}{path}</loc>", sitemap)
                html = self.client.get(path).get_data(as_text=True)
                self.assertIn(case['client'], html)
                self.assertIn(case['title'], html)
                self.assertIn('"@type": "CreativeWork"', html)
                for image in case['gallery']:
                    self.assertIn(image['file'], html)
                    self.assertIn(image['alt'], html)

    def test_evidence_backed_etah_pages_are_indexable_and_link_to_real_work(self):
        expected_paths = {
            "/digital-growth-automation-etah", "/app-development/etah",
            "/website-development/etah", "/software-development/etah",
            "/ecommerce-development/etah", "/school-website-development/etah",
            "/seo-services/etah", "/google-ads/etah", "/meta-ads/etah",
            "/social-media-marketing/etah",
        }
        sitemap = self.client.get('/sitemap.xml').get_data(as_text=True)
        services_html = self.client.get('/services').get_data(as_text=True)
        for path in expected_paths:
            with self.subTest(path=path):
                page = next(item for item in site.SEO_PAGES if item['path'] == path)
                self.assertFalse(page.get('noindex', False))
                self.assertFalse(page.get('show_in_directory', True))
                self.assertIn(f"<loc>{site.SITE_URL}{path}</loc>", sitemap)
                self.assertNotIn(f'href="{path}"', services_html)
                html = self.client.get(path).get_data(as_text=True)
                self.assertIn('index,follow,max-image-preview:large', html)
                if page.get('featured_case_slugs'):
                    self.assertIn('REAL PROJECT EVIDENCE', html)
                    for slug in page['featured_case_slugs']:
                        self.assertIn(f'/work/{slug}', html)

    def test_unsupported_local_pages_remain_noindex(self):
        html = self.client.get('/ai-automation-company-delhi').get_data(as_text=True)
        self.assertIn('<meta name="robots" content="noindex,follow">', html)

    def test_search_descriptions_are_complete_sentences(self):
        for page in site.SEO_PAGES:
            with self.subTest(path=page['path']):
                self.assertLessEqual(len(page['meta_description']), 158)
                self.assertTrue(page['meta_description'].endswith(('.', '!', '?')))

    def test_industry_pages_are_discoverable_outside_the_services_directory(self):
        hub = self.client.get("/ai-automation-services-india").get_data(as_text=True)
        directory = self.client.get("/services").get_data(as_text=True)
        sitemap = self.client.get("/sitemap.xml").get_data(as_text=True)
        self.assertEqual(len({item["path"] for item in site.INDUSTRIES}), 10)
        for item in site.INDUSTRIES:
            path = item["path"]
            with self.subTest(path=path):
                html = self.client.get(path).get_data(as_text=True)
                self.assertIn(f'href="{path}"', hub)
                self.assertNotIn(f'href="{path}"', directory)
                self.assertEqual(sitemap.count(f"<loc>{site.SITE_URL}{path}</loc>"), 1)
                self.assertEqual(html.count('rel="canonical"'), 1)
                self.assertNotIn("noindex", html)
                self.assertIn('href="/ai-automation-services-india#industries"', html)
                self.assertIn(item["process"][0][0], html)

    def test_keyword_landing_pages_own_their_search_intent(self):
        for page in site.SEO_PAGES:
            with self.subTest(path=page["path"]):
                html = self.client.get(page["path"]).get_data(as_text=True)
                self.assertIn(page["primary_keyword"], html)
                self.assertIn(f'<link rel="canonical" href="{site.SITE_URL}{page["path"]}">', html)
                self.assertIn('"@type": "Service"', html)
                self.assertIn('"@type": "FAQPage"', html)

    def test_local_marketing_pages_are_unique_and_discoverable(self):
        self.assertEqual(len(site.LOCATION_MARKETING_PAGES), 9)
        titles = {page["meta_title"] for page in site.LOCATION_MARKETING_PAGES}
        descriptions = {page["meta_description"] for page in site.LOCATION_MARKETING_PAGES}
        self.assertEqual(len(titles), 9)
        self.assertEqual(len(descriptions), 9)
        for page in site.LOCATION_MARKETING_PAGES:
            with self.subTest(path=page["path"]):
                html = self.client.get(page["path"]).get_data(as_text=True)
                self.assertIn(page["location"], html)
                self.assertIn('"areaServed"', html)
                self.assertIn('<meta name="robots" content="noindex,follow">', html)

    def test_local_ai_pages_are_unique_and_discoverable(self):
        self.assertEqual(len(site.AI_LOCATION_PAGES), 6)
        self.assertEqual(len({page["meta_title"] for page in site.AI_LOCATION_PAGES}), 6)
        self.assertEqual(len({page["meta_description"] for page in site.AI_LOCATION_PAGES}), 6)
        for page in site.AI_LOCATION_PAGES:
            with self.subTest(path=page["path"]):
                html = self.client.get(page["path"]).get_data(as_text=True)
                self.assertIn(page["primary_keyword"], html)
                self.assertIn(page["location"], html)
                self.assertIn('"areaServed"', html)
                self.assertIn('<meta name="robots" content="noindex,follow">', html)

    def test_city_service_hubs_are_unique_and_discoverable(self):
        self.assertEqual(len(site.CITY_SERVICE_PAGES), 2)
        self.assertEqual({page["location"] for page in site.CITY_SERVICE_PAGES}, {"Etah", "Agra"})
        self.assertEqual(len({page["meta_title"] for page in site.CITY_SERVICE_PAGES}), 2)
        self.assertEqual(len({page["meta_description"] for page in site.CITY_SERVICE_PAGES}), 2)
        for page in site.CITY_SERVICE_PAGES:
            with self.subTest(path=page["path"]):
                html = self.client.get(page["path"]).get_data(as_text=True)
                self.assertIn(page["primary_keyword"], html)
                self.assertIn(page["location"], html)
                self.assertIn('"areaServed"', html)
                self.assertIn('href="/custom-software-development"', html)
                self.assertIn('href="/business-automation-services"', html)

    def test_city_app_development_pages_are_unique_and_discoverable(self):
        expected = {"Etah", "Agra", "Aligarh", "Mathura", "Ghaziabad", "Noida"}
        self.assertEqual(len(site.APP_DEVELOPMENT_CITY_PAGES), 6)
        self.assertEqual({page["location"] for page in site.APP_DEVELOPMENT_CITY_PAGES}, expected)
        self.assertEqual(len({page["meta_title"] for page in site.APP_DEVELOPMENT_CITY_PAGES}), 6)
        self.assertEqual(len({page["meta_description"] for page in site.APP_DEVELOPMENT_CITY_PAGES}), 6)
        for page in site.APP_DEVELOPMENT_CITY_PAGES:
            with self.subTest(path=page["path"]):
                html = self.client.get(page["path"]).get_data(as_text=True)
                self.assertIn(page["primary_keyword"], html)
                self.assertIn(page["location"], html)
                self.assertIn('"areaServed"', html)
                self.assertIn('href="/mobile-app-development"', html)
                self.assertIn('href="/custom-software-development"', html)

    def test_nested_city_service_pages_are_complete_and_connected(self):
        requested = {
            "/website-development/etah", "/website-development/agra", "/website-development/aligarh", "/website-development/mathura",
            "/app-development/etah", "/app-development/agra", "/app-development/aligarh", "/app-development/mathura",
            "/software-development/etah", "/software-development/agra", "/software-development/aligarh", "/software-development/mathura",
            "/ecommerce-development/etah", "/ecommerce-development/agra", "/ecommerce-development/aligarh", "/ecommerce-development/mathura",
            "/ai-automation/etah", "/ai-automation/agra", "/ai-automation/aligarh", "/ai-automation/noida",
            "/business-automation/etah", "/business-automation/agra",
            "/school-website-development/etah", "/school-website-development/agra",
            "/restaurant-website-development/etah", "/restaurant-website-development/agra",
            "/custom-crm-development/agra", "/custom-software-development/noida",
            "/seo-services/etah", "/google-ads/etah", "/meta-ads/etah", "/social-media-marketing/etah",
        }
        self.assertEqual({page["path"] for page in site.CITY_SERVICE_DETAIL_PAGES}, requested)
        self.assertEqual(len({page["meta_title"] for page in site.CITY_SERVICE_DETAIL_PAGES}), len(requested))
        self.assertEqual(len({page["meta_description"] for page in site.CITY_SERVICE_DETAIL_PAGES}), len(requested))
        sitemap = self.client.get("/sitemap.xml").get_data(as_text=True)
        for page in site.CITY_SERVICE_DETAIL_PAGES:
            with self.subTest(path=page["path"]):
                html = self.client.get(page["path"]).get_data(as_text=True)
                if page.get("noindex"):
                    self.assertNotIn(f"<loc>{site.SITE_URL}{page['path']}</loc>", sitemap)
                    self.assertIn('<meta name="robots" content="noindex,follow">', html)
                else:
                    self.assertIn(f"<loc>{site.SITE_URL}{page['path']}</loc>", sitemap)
                    self.assertIn('index,follow,max-image-preview:large', html)
                self.assertIn(page["primary_keyword"], html)
                self.assertIn('"areaServed"', html)
                self.assertIn(page["related_paths"][0], html)

    def test_etah_ai_automation_page_is_indexable_and_locally_useful(self):
        html = self.client.get("/ai-automation/etah").get_data(as_text=True)
        sitemap = self.client.get("/sitemap.xml").get_data(as_text=True)
        self.assertIn("AI Automation Services in Etah", html)
        self.assertIn("Etah city, Jalesar, Aliganj and Awagarh", html)
        self.assertIn("WhatsApp, website, inbox and CRM connections", html)
        self.assertIn('index,follow,max-image-preview:large', html)
        self.assertIn(f"<loc>{site.SITE_URL}/ai-automation/etah</loc>", sitemap)
        self.assertIn('href="/ai-automation/etah"', self.client.get("/digital-growth-automation-etah").get_data(as_text=True))

    def test_us_business_automation_page_is_substantial_and_indexable(self):
        path = "/business-automation-services-usa"
        html = self.client.get(path).get_data(as_text=True)
        sitemap = self.client.get("/sitemap.xml").get_data(as_text=True)
        self.assertIn("Business Automation Services for US Businesses", html)
        self.assertIn("delivered remotely from India", html)
        self.assertIn("We do not claim a US office", html)
        self.assertIn("Workflow audit and automation opportunity map", html)
        self.assertIn("What affects business automation cost?", html)
        self.assertIn("What business processes can a US small business automate?", html)
        self.assertIn('"areaServed": {', html)
        self.assertIn('"name": "United States"', html)
        self.assertIn('index,follow,max-image-preview:large', html)
        self.assertIn(f"<loc>{site.SITE_URL}{path}</loc>", sitemap)
        self.assertIn('href="/business-automation-services-usa"', self.client.get("/business-automation-services").get_data(as_text=True))

    def test_old_app_city_urls_redirect_to_nested_urls(self):
        for old_slug, destination in site.LEGACY_PATH_REDIRECTS.items():
            with self.subTest(old_slug=old_slug):
                response = self.client.get(f"/{old_slug}")
                self.assertEqual(response.status_code, 301)
                self.assertEqual(response.headers["Location"], destination)

    def test_legacy_keyword_urls_redirect_permanently(self):
        for old_slug, new_slug in site.LEGACY_SEO_REDIRECTS.items():
            with self.subTest(old_slug=old_slug):
                response = self.client.get(f"/{old_slug}")
                self.assertEqual(response.status_code, 301)
                self.assertEqual(response.headers["Location"], f"/{new_slug}")

    def test_old_database_preserved_and_contact_saved(self):
        with closing(sqlite3.connect(site.DB_PATH)) as db, db:
            db.execute("CREATE TABLE leads (id INTEGER PRIMARY KEY, name TEXT, email TEXT, company TEXT, service TEXT, message TEXTn)")
            db.execute("INSERT INTO leads VALUES (1, 'Existing', 'old@example.com', '', '', 'Keep this')")
        result = self.client.post("/contact", data=self.values, follow_redirects=True)
        self.assertEqual(result.status_code, 200)
        self.assertIn(b"email notification could not be sent", result.data)
        with closing(sqlite3.connect(site.DB_PATH)) as db, db:
            rows = db.execute("SELECT name, message, created_at FROM leads ORDER BY id").fetchall()
        self.assertEqual(rows[0], ("Existing", "Keep this", None))
        self.assertEqual(rows[1][0], "Test visitor")
        self.assertTrue(rows[1][2])
        self.client.post("/contact", data=self.values)

    def test_invalid_form_does_not_send_email(self):
        with patch.object(site, "send_enquiry_email") as mail:
            for changes in [dict(email="bad"), dict(name=""), dict(message=""), dict(message="x" * 5001)]:
                self.assertEqual(self.client.post("/contact", data=self.values | changes).status_code, 400)
            mail.assert_not_called()

    def test_email_success(self):
        with patch.dict(os.environ, {"RESEND_API_KEY": "test-key"}), patch.object(site.requests, "post", return_value=Mock()) as mail:
            result = self.client.post("/contact", data=self.values, follow_redirects=True)
        self.assertIn(b"enquiry has been sent", result.data)
        self.assertEqual(mail.call_args.kwargs["timeout"], 15)
        self.assertEqual(mail.call_args.kwargs["json"]["reply_to"], "test@example.com")

    def test_email_failure_keeps_enquiry(self):
        for failure in [requests.Timeout("simulated"), requests.HTTPError("simulated")]:
            with self.subTest(failure=type(failure).__name__), patch.dict(os.environ, {"RESEND_API_KEY": "test-key"}), patch.object(site.requests, "post", side_effect=failure), self.assertLogs(site.app.logger, level="ERROR"):
                result = self.client.post("/contact", data=self.values, follow_redirects=True)
                self.assertIn(b"email notification could not be sent", result.data)
        with closing(sqlite3.connect(site.DB_PATH)) as db, db:
            self.assertEqual(db.execute("SELECT COUNT(*) FROM leads").fetchone()[0], 2)

    def test_admin_without_stable_secret_stays_disabled(self):
        with patch.dict(os.environ, {"ADMIN_USERNAME": "test-admin", "ADMIN_PASSWORD_HASH": generate_password_hash("test-password")}):
            result = self.client.post("/login", data=dict(username="test-admin", password="test-password"))
            self.assertEqual(result.status_code, 503)
            self.assertNotIn(b'type="password"', result.data)
            self.assertEqual(self.client.get("/admin").status_code, 302)

    def test_admin_requires_configured_credentials_and_csrf(self):
        self.assertEqual(self.client.get("/login").status_code, 503)
        self.assertEqual(self.client.get("/admin").status_code, 302)
        with patch.dict(os.environ, {"SECRET_KEY": "test-only-secret", "ADMIN_USERNAME": "test-admin", "ADMIN_PASSWORD_HASH": generate_password_hash("test-password")}):
            self.assertEqual(self.client.post("/login", data=dict(username="test-admin", password="wrong")).status_code, 401)
            result = self.client.post("/login", data=dict(username="test-admin", password="test-password"), follow_redirects=True)
            self.assertEqual(result.status_code, 200)
            self.client.post("/contact", data=self.values)
            self.assertIn(b"Test visitor", self.client.get("/admin").data)
            self.assertEqual(self.client.post("/delete/1").status_code, 403)
            self.client.get("/logout")
            self.assertEqual(self.client.get("/admin").status_code, 302)


if __name__ == "__main__":
    unittest.main()
