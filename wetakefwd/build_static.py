"""Render public pages to dist/. No application server is needed after export."""
from pathlib import Path
import shutil
import re
from html.parser import HTMLParser
from urllib.parse import urlsplit
from html import unescape

from flask import render_template
from app import app, CASE_STUDIES, GUIDES, SEO_PAGES, SERVICES

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT.parent / 'dist'


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.targets = []

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        for key in ('href', 'src', 'action'):
            target = attrs.get(key, '')
            if target.startswith('/') and not target.startswith('//'):
                self.targets.append(urlsplit(target).path)


def build():
    if OUTPUT.resolve().parent != ROOT.parent.resolve():
        raise RuntimeError('Static output must stay beside the source directory')
    if OUTPUT.exists():
        shutil.rmtree(OUTPUT)
    OUTPUT.mkdir(exist_ok=True)
    shutil.copytree(ROOT / 'static', OUTPUT / 'static', dirs_exist_ok=True)
    shutil.copy2(ROOT / 'static' / 'favicon.ico', OUTPUT / 'favicon.ico')
    routes = (['/', '/about', '/services', '/work', '/guides', '/ai-for-business', '/tools', '/tools/automation-opportunity-calculator', '/tools/ai-workflow-readiness-assessment', '/tools/automation-pilot-worksheet', '/privacy', '/terms'] + ['/services/' + item['slug'] for item in SERVICES] +
              ['/guides/' + item['slug'] for item in GUIDES] +
              ['/work/' + item['slug'] for item in CASE_STUDIES] +
              [item['path'] for item in SEO_PAGES])
    with app.test_client() as client:
        for route in routes:
            response = client.get(route)
            if response.status_code != 200:
                raise RuntimeError(f'Cannot export {route}: {response.status_code}')
            destination = OUTPUT / route.strip('/') / 'index.html'
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_bytes(response.data)
        for name in ('robots.txt', 'sitemap.xml', 'llms.txt'):
            response = client.get('/' + name)
            if response.status_code != 200:
                raise RuntimeError(f'Cannot export {name}')
            (OUTPUT / name).write_bytes(response.data)
    with app.test_request_context('/'):
        thanks = render_template('thank_you.html')
    (OUTPUT / 'thank-you').mkdir(exist_ok=True)
    (OUTPUT / 'thank-you' / 'index.html').write_text(thanks, encoding='utf-8')
    seo_records = []
    for page in OUTPUT.rglob('*.html'):
        html = page.read_text(encoding='utf-8')
        if '{{' in html or '{%' in html:
            raise RuntimeError(f'Unrendered template in {page}')
        links = Links()
        links.feed(html)
        for link in links.targets:
            target = OUTPUT / link.lstrip('/')
            if not target.is_file() and not (target / 'index.html').is_file():
                raise RuntimeError(f'Missing target {link} in {page}')
        robots = re.search(r'<meta name="robots" content="([^"]+)"', html)
        if robots and robots.group(1).startswith('noindex'):
            continue
        title = re.search(r'<title>(.*?)</title>', html, re.S)
        description = re.search(r'<meta name="description" content="([^"]*)"', html)
        canonical = re.search(r'<link rel="canonical" href="([^"]+)"', html)
        h1_count = len(re.findall(r'<h1(?:\s|>)', html))
        if not title or not title.group(1).strip():
            raise RuntimeError(f'Missing title in {page}')
        if not description or not 70 <= len(unescape(description.group(1))) <= 180:
            raise RuntimeError(f'Missing or unsuitable description in {page}')
        if not canonical or not canonical.group(1).startswith('https://www.wetakefwd.online/'):
            raise RuntimeError(f'Missing or invalid canonical in {page}')
        if h1_count != 1:
            raise RuntimeError(f'Expected one H1 in {page}, found {h1_count}')
        seo_records.append((page, unescape(title.group(1).strip()), canonical.group(1)))
    for label, index in (("title", 1), ("canonical", 2)):
        values = [record[index] for record in seo_records]
        duplicates = sorted({value for value in values if values.count(value) > 1})
        if duplicates:
            raise RuntimeError(f'Duplicate SEO {label}: {duplicates}')
    home = (OUTPUT / 'index.html').read_text(encoding='utf-8')
    assert 'action="https://api.web3forms.com/submit"' in home
    assert re.search(r'name="access_key" value="[0-9a-f-]{36}"', home)
    assert 'name="redirect" value="https://www.wetakefwd.online/thank-you/"' in home
    assert 'name="botcheck"' in home
    assert not (OUTPUT / 'admin').exists()
    assert not (OUTPUT / 'contact').exists()
    print(f'Exported and checked {len(routes) + 1} public HTML pages in {OUTPUT}')


if __name__ == '__main__':
    build()
