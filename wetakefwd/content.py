from city_service_pages import NESTED_CITY_SERVICE_PAGES

SITE_URL = "https://www.wetakefwd.online"

CASE_STUDIES = [
    dict(
        slug="woodland-affairs-website-redesign", client="Woodland Affairs", sector="Hospitality & experiences",
        service="Website redesign", logo="wva.png", logo_width=2000, logo_height=1080,
        title="Giving Woodland Affairs a clearer digital presence",
        summary="We redesigned an outdated website into a clearer, more modern experience that better presents the brand online.",
        challenge="The previous Woodland Affairs website no longer represented the quality of the brand or made its offering easy to understand.",
        work=["Reviewed the existing website and content", "Restructured the visitor journey", "Created a modern, responsive website experience", "Improved the clarity of important information and contact paths"],
        gallery=[
            dict(file="woodland-old-home.png", width=1327, height=580, label="Before", alt="Previous Woodland Affairs homepage", caption="The previous homepage gave the venue limited hierarchy and few clear next steps."),
            dict(file="woodland-old-outlets.png", width=1131, height=577, label="Before", alt="Previous Woodland Affairs outlets page", caption="The previous outlet listing relied on dense, disconnected information cards."),
            dict(file="woodland-new-home.png", width=1337, height=611, label="After", alt="Redesigned Woodland Affairs homepage", caption="The redesigned homepage leads with the atmosphere, offering and primary visitor actions."),
            dict(file="woodland-new-outlets.png", width=1244, height=532, label="After", alt="Redesigned Woodland Affairs restaurant locations", caption="Restaurant locations now present useful details and contact actions in a consistent system."),
        ],
        outcome="Woodland Affairs now has a cleaner digital foundation that presents the brand more confidently and gives visitors a more direct route to understand and contact it.",
        related="/website-redesign", related_label="Explore website redesign services",
        service_companion=dict(path="/web-development", label="Explore website development services"),
    ),
    dict(
        slug="dhumari-public-school-app", client="Dhumari Public School", sector="Education",
        service_companion=dict(path="/custom-software-development", label="Explore custom software development"),
        service="Custom application", logo="dhumari-public-school.png", logo_width=250, logo_height=250,
        title="A custom application for Dhumari Public School",
        summary="We built a dedicated application to support the school's digital operations and give its community a more useful digital experience.",
        challenge="The school needed an application shaped around its own operational requirements instead of relying only on disconnected general-purpose tools.",
        work=["Mapped the school's application requirements", "Designed the experience for practical day-to-day use", "Built the custom application", "Prepared the product for continued improvement as requirements evolve"],
        gallery=[
            dict(file="dps-app-home.png", width=1350, height=609, label="Website + app", alt="Dhumari Public School website with installable app prompt", caption="A school website that can be installed as an app for faster access on everyday devices."),
            dict(file="dps-app-portals.png", width=1332, height=604, label="Role-based access", alt="Dhumari Public School student teacher accounts and administration portals", caption="Separate access paths support students, teachers, accounts staff and administration."),
        ],
        outcome="The school has a purpose-built application foundation that can support its operational needs and future digital services.",
        related="/mobile-app-development", related_label="Explore app development services",
    ),
    dict(
        slug="dr-lokman-das-public-school-website", client="Dr. Lokman Das Public School", sector="Education",
        service="School website", logo="dr-lokman-das-public-school.png", logo_width=447, logo_height=447,
        title="A focused website for Dr. Lokman Das Public School",
        summary="We designed and built the school's website to create a clearer, more accessible online presence for families and the wider community.",
        challenge="The school needed a dependable website where important information could be presented clearly on desktop and mobile devices.",
        work=["Organised the school's website information", "Designed a responsive interface", "Built and launched the website", "Created clearer routes for families to find information and make contact"],
        gallery=[
            dict(file="lokman-home.png", width=1366, height=768, label="Homepage", alt="Dr. Lokman Das Public School website homepage", caption="A focused school homepage brings admissions, school information and important actions together."),
            dict(file="lokman-about.png", width=1366, height=768, label="School story", alt="Dr. Lokman Das Public School about section", caption="The responsive editorial layout gives families a clearer introduction to the school."),
            dict(file="lokman-leadership.png", width=1366, height=768, label="Leadership", alt="Principal and chairman messages on the Dr. Lokman Das Public School website", caption="Leadership messages are presented with readable typography and a consistent visual system."),
        ],
        outcome="The school now has a dedicated online presence that is easier to navigate and better suited to communicating with prospective and current families.",
        related="/web-development", related_label="Explore website development services",
        local_related=dict(path="/school-website-development/etah", label="School website development in Etah"),
    ),
    dict(
        slug="tirvu-digital-management", client="Tirvu", sector="Digital product",
        service="Ongoing digital management", logo="tirvu.png", logo_width=256, logo_height=87,
        title="Ongoing digital management for Tirvu",
        summary="We work with Tirvu as an ongoing digital partner, managing and improving its digital presence rather than treating the work as a one-time launch.",
        challenge="Tirvu needed consistent ownership across its digital work so updates, improvements and new requirements could move forward together.",
        work=["Ongoing management of digital requirements", "Coordination of updates and improvements", "Technical and experience support", "Continuous prioritisation as the product and business evolve"],
        gallery=[
            dict(file="tirvu-home.png", width=1308, height=615, label="Lead journey", alt="Tirvu clinic management software homepage and demo form", caption="The product landing experience explains the offer and gives clinics a direct demo path."),
            dict(file="tirvu-product.png", width=1293, height=603, label="Product story", alt="Tirvu clinic management product section", caption="Clear product storytelling translates daily clinic workflows into practical benefits."),
        ],
        outcome="Tirvu has one continuing digital relationship for maintaining momentum, resolving needs and improving the experience over time.",
        related="/services/ongoing-support", related_label="Explore ongoing website and software support",
    ),
    dict(
        slug="ss-cafe-food-delivery-app", client="SS Cafe Dhumari", sector="Food & hospitality",
        service="Food delivery application", logo="ss-cafe-dhumari.png", logo_width=150, logo_height=150,
        title="A food delivery application for SS Cafe",
        summary="We built a custom application that gives SS Cafe a direct digital channel for its food delivery experience.",
        challenge="SS Cafe needed a digital ordering experience shaped around its own brand and delivery requirements.",
        work=["Defined the cafe's application flow", "Designed the food browsing and ordering experience", "Built the delivery application", "Created a foundation for ongoing menu and service improvements"],
        gallery=[
            dict(file="ss-cafe-home.png", width=720, height=1600, label="Customer app", alt="SS Cafe branded customer ordering app homepage", caption="Customers enter through a clearly branded mobile homepage and can move directly into the menu.", portrait=True),
            dict(file="ss-cafe-cart.png", width=720, height=1600, label="Cart + delivery", alt="SS Cafe customer cart and delivery checkout screen", caption="The cart keeps the order, charges and delivery step visible before checkout.", portrait=True),
            dict(file="ss-cafe-counter.png", width=265, height=491, label="Staff counter", alt="SS Cafe live order counter for staff", caption="A separate staff view keeps incoming orders and fulfilment status visible.", portrait=True),
        ],
        outcome="SS Cafe has its own application-based delivery channel and a stronger foundation for serving customers digitally.",
        related="/mobile-app-development", related_label="Explore app development services",
        local_related=dict(path="/ecommerce-development/etah", label="Ecommerce development in Etah"),
    ),
]

SERVICES = [
    dict(slug="ai-business-automation", title="AI Business Automation", short_title="AI business automation", category="AUTOMATE", summary="Remove repetitive steps and connect the systems your team already uses.", intro="Business automation connects repeated tasks, data and decisions across your existing tools. We identify the manual steps that slow your team down, then design a workflow with clear ownership and human review where it matters.", detail="A typical first phase could capture an enquiry, send it to the right person, create a CRM record and schedule a follow-up. We begin with the process and success measure before choosing tools.", includes=["Workflow mapping and prioritisation", "Integrations with existing tools", "Approvals, alerts and exception handling", "Documentation and ongoing improvement"], use_case="For a service business, an enquiry from a website can be logged, assigned, acknowledged and followed up without copying details between tools.", faq=[("What should we automate first?", "Start with a repetitive process that takes measurable time or causes missed opportunities. We assess volume, complexity and risk before recommending a first build.")]),
    dict(slug="ai-agents-chatbots", title="AI Agents & Chatbots", short_title="AI agents & chatbots", category="AI SYSTEMS", summary="Give customers and teams faster answers with a reliable human handoff.", intro="AI agents and chatbots can answer questions, search approved knowledge and help people complete routine tasks. The useful version is grounded in your actual business information and has a clear escalation path.", detail="We define what the assistant is allowed to do, connect the right sources, test common and difficult questions, and make it easy for a person to take over.", includes=["Website support assistants", "Internal knowledge assistants", "Lead qualification flows", "Testing, guardrails and escalation"], use_case="A support assistant can answer repeated questions about services and pass complex enquiries to a team member with the relevant context.", faq=[("Will the chatbot invent answers?", "No AI assistant is perfect. We reduce errors with approved sources, scoped tasks, testing and a clear human handoff.")]),
    dict(slug="whatsapp-crm-automation", title="WhatsApp & CRM Automation", short_title="WhatsApp & CRM", category="CUSTOMER JOURNEY", summary="Keep enquiries organised and follow up without losing context.", meta_description="Capture WhatsApp enquiries, assign them in your CRM and follow up without losing context. Request a free 20-minute workflow audit with WeTakeFWD.", intro="WhatsApp and CRM automation helps teams capture, organise and respond to conversations consistently. It connects the first enquiry to assignment, follow-up and reporting.", detail="We map consent and messaging requirements, then design workflows that fit your team rather than burying them under notifications.", includes=["Lead capture and CRM setup", "Conversation routing", "Follow-up reminders and templates", "Pipeline visibility"], use_case="A customer messages your WhatsApp Business number. The workflow can log the enquiry in your CRM, assign it to the right person and flag it if no one has followed up. Unusual requests go to a person for review.", faq=[("Can this work with our current CRM?", "Often yes. We check your CRM’s connector or API, WhatsApp setup and ownership rules before estimating work. You may not need to replace either tool."), ("Do we need to automate customer replies?", "No. You can begin by logging, assigning and tracking incoming enquiries while your team still replies. Enable outbound automation only after agreeing permissions, message rules and human handoffs.")]),
    dict(slug="lead-generation", title="Lead Generation", short_title="Lead generation", category="GROWTH", summary="Make the path from first visit to meaningful enquiry easier to follow.", intro="Lead generation is the combined work of reaching the right audience, explaining your offer and making it simple to enquire. The goal is a measurable pipeline, not just more form submissions.", detail="We can align landing pages, campaigns, tracking and follow-up so your team sees where enquiries come from and what happens next.", includes=["Audience and offer planning", "Landing pages and forms", "Conversion tracking", "Lead handoff and follow-up"], use_case="A local service campaign can send relevant visitors to a focused page with a clear call to action and an organised response process.", faq=[("Do you guarantee a number of leads?", "No. Lead volume and quality depend on the offer, budget, competition and sales process. We define measurable work and optimise from real data.")]),
    dict(slug="website-app-development", title="Website & App Development", short_title="Websites & apps", category="BUILD", summary="Create fast, accessible digital experiences that help people take action.", intro="A website or app should explain the business clearly and make important tasks easy. We design and build pages, portals and applications around real users and business goals.", detail="We consider content structure, mobile use, performance, accessibility and search visibility from the beginning.", includes=["Business websites and landing pages", "Web apps and portals", "Mobile-friendly interfaces", "Analytics and maintenance planning"], use_case="A new business website can combine service explanations, clear contact paths and the technical foundations search engines need to crawl it.", faq=[("Can you improve an existing website?", "Yes. We review the current site, identify what is useful, and scope the highest-value improvements.")]),
    dict(slug="meta-google-ads", title="Meta & Google Ads", short_title="Meta & Google Ads", category="MARKET", summary="Run focused campaigns with clear landing pages and useful reporting.", intro="Paid advertising can create demand or capture existing intent. We plan campaigns around the audience, offer and next step, then connect the ads to a relevant page and lead handling process.", detail="Meta and Google campaigns need ongoing review. We look at search terms, creative, audience fit, conversion data and lead quality.", includes=["Campaign planning and setup", "Creative and landing page direction", "Conversion tracking", "Ongoing optimisation and reporting"], use_case="A Google search campaign for a high-intent service can connect to a dedicated page and feed enquiries into your CRM.", faq=[("Is ad spend included?", "Media spend is normally paid directly to the advertising platform. Management and production scope are quoted separately.")]),
    dict(slug="seo-services", title="SEO Services", short_title="SEO", category="SEARCH", summary="Make your expertise easier for search engines and customers to understand.", intro="Search engine optimisation improves how a site is structured, crawled and understood while helping visitors find useful answers. It combines technical work, service content and earned authority.", detail="We prioritise accurate pages, clear internal links, performance, structured data where appropriate and reporting through search tools.", includes=["Technical SEO review", "Service page architecture", "On-page content and internal links", "Search Console and measurement guidance"], use_case="A service business can publish dedicated pages that explain each offer, answer real buyer questions and connect to relevant next steps.", meta_title="SEO Services in India | WeTakeFWD", faq=[("Can you guarantee first place on Google?", "No provider can guarantee a ranking. We improve the site and content while tracking what search engines actually show.")]),
    dict(slug="social-content", title="Social Media & Content", short_title="Social & content", category="MARKET", summary="Explain your offer consistently across the places your buyers pay attention.", intro="Content works when it reflects real expertise, answers customer questions and supports the sales conversation. We can plan and create social posts, website copy and campaign assets around your positioning.", detail="The content calendar should serve a purpose: explaining a service, addressing an objection or showing authentic work.", includes=["Content strategy and calendars", "Social posts and creative", "Website and landing page copy", "Measurement and refinement"], use_case="A recurring set of educational posts can turn common customer questions into useful explanations linked back to service pages.", faq=[("Can you create case studies?", "Yes, when there is a real project, permission to share it and evidence we can verify.")]),
    dict(slug="custom-software", title="Custom Software", short_title="Custom software", category="BUILD", summary="Build operational tools around your business instead of forcing awkward workarounds.", intro="Custom software is useful when a critical workflow does not fit off-the-shelf tools. We can scope dashboards, portals, CRM features and operational systems based on the people who use them.", detail="We begin with the smallest reliable release, define roles and data needs, then plan integrations, security and ongoing ownership.", includes=["Workflow and product discovery", "Dashboards and portals", "CRM, ERP and process tools", "Integrations and maintenance"], use_case="A school could bring admission enquiries, student records and staff workflows into a single role-based system.", faq=[("Do we own the software?", "Ownership, hosting, access and support terms are agreed in the proposal before work starts.")]),
    dict(slug="ongoing-support", title="Ongoing Support", short_title="Ongoing support", category="CARE", summary="Keep digital systems current, useful and aligned with changing priorities.", intro="A launch is the start of a working system. Ongoing support keeps websites, automation and campaigns maintained while new information and user feedback guide improvements.", detail="We can agree a support scope that covers monitoring, updates, small enhancements and periodic review, with clear response expectations.", includes=["Maintenance and updates", "Performance and issue review", "Reporting and recommendations", "Prioritised improvements"], use_case="After a new lead flow launches, support can address broken integrations, adjust messaging and improve conversion paths over time.", faq=[("Is support available after launch?", "Yes. We scope ongoing support around the systems delivered and the level of help your team needs.")]),
]

HOME_FAQ = [
    dict(question="What does WeTakeFWD do?", answer="WeTakeFWD helps businesses use AI, automation and digital systems to grow and work more efficiently. We connect websites, marketing, AI and automation to help businesses get found, earn trust and turn interest into enquiries."),
    dict(question="Is WeTakeFWD the same as WeTakeForward?", answer="Yes. WeTakeFWD is the official brand name and shortened form of We Take Forward. People may also search for it as WeTakeForward or We Take Fwd; all refer to the same independent technology team at wetakefwd.online."),
    dict(question="Can you work with our existing website or CRM?", answer="Yes. We review what you already use, keep what works and plan integrations or improvements around the gaps."),
    dict(question="Do we need an AI solution?", answer="Not always. We first identify the bottleneck. A better website, clearer campaign or simpler workflow may be the right first step."),
    dict(question="How do projects begin?", answer="We start with a discovery conversation, review the goal and current setup, then propose a scoped first phase with deliverables and timeline."),
    dict(question="Can you guarantee rankings or sales?", answer="No. Search rankings and sales depend on many factors. We can define the work we control, measure progress and improve the system over time."),
]

# Dedicated search landing pages. Each URL owns one primary intent so the
# homepage and service directory do not compete for the same queries.
SEO_PAGES = [
    dict(
        slug="ai-development-services-india", path="/ai-development-services-india",
        primary_keyword="AI Development Services", title="AI Development Services in India",
        short_title="AI development", category="AI DEVELOPMENT",
        summary="Custom AI applications, assistants and integrations designed around a measurable business outcome—with evaluation, human oversight and dependable software delivery.",
        intro="WeTakeFWD provides AI development services for businesses that need more than a generic chatbot. We turn a defined operating problem into a focused application that can use approved knowledge, connect with business systems and hand uncertain or consequential decisions to people.",
        detail="The work can include AI opportunity discovery, rapid prototyping, retrieval-augmented generation, model and API integration, evaluation, deployment and monitoring. We select the least complex architecture that can produce a dependable result rather than forcing AI into every step.",
        includes=["AI product discovery and feasibility", "Knowledge-grounded assistants and search", "AI agents, model APIs and system integration", "Evaluation, guardrails and human review", "Deployment, monitoring and improvement", "Technical documentation and team handover"],
        outcomes=[
            ("Faster knowledge access", "Help teams find approved information with citations instead of searching across scattered documents."),
            ("More consistent customer handling", "Prepare grounded responses, collect required information and escalate cases that need judgement."),
            ("Less document administration", "Extract, classify and validate information while routing uncertain fields for review."),
            ("AI inside existing software", "Add a focused AI capability to an existing portal, CRM, dashboard or operational product."),
        ],
        process=[
            ("Define the outcome", "Choose one user, workflow and measurable result. Record the current baseline and the decisions that must remain human."),
            ("Prove feasibility", "Test the required information, model behaviour, integrations and difficult cases before committing to a complete build."),
            ("Build the controlled workflow", "Combine application logic, approved knowledge, permissions, validation and a clear escalation path."),
            ("Evaluate before release", "Measure quality against a representative test set, including ambiguous, incorrect and sensitive requests."),
            ("Deploy and improve", "Monitor usage, failures, cost and changing source information with a named operational owner."),
        ],
        cost_factors=["Number and complexity of workflows", "Quality and accessibility of business data", "Required software and API integrations", "Security, permission and compliance requirements", "Evaluation depth and human-review design", "Expected usage, support and monitoring"],
        fit_for=["A repeated business problem has a visible cost or delay", "Approved information and workflow owners are available", "Success can be measured within a contained pilot", "The team accepts human review where consequences are higher"],
        use_case="A service team can use an internal AI assistant to retrieve approved policies, cite the source, prepare a response and ask a team member to review it before anything is sent.",
        offer="Free 20-minute AI workflow review",
        meta_title="AI Development Services | Custom AI Solutions — WeTakeFWD",
        meta_description="Build custom AI applications, agents, RAG knowledge systems and integrations with evaluation and human oversight. Explore WeTakeFWD's AI development services.",
        faq=[
            ("What do AI development services include?", "A project may include opportunity discovery, prototyping, knowledge retrieval, model integration, application development, evaluation, deployment and monitoring. The scope should be based on one defined business outcome."),
            ("What can WeTakeFWD build with AI?", "We build focused AI applications, knowledge assistants, document workflows, customer-support tools, agent workflows and AI features inside existing software. Feasibility depends on the information, integrations and acceptable risk."),
            ("How much does custom AI development cost in India?", "Cost depends on workflow complexity, data readiness, integrations, security, evaluation and expected usage. We begin with a contained discovery or pilot so assumptions can be tested before a larger commitment."),
            ("How long does an AI development project take?", "A narrow feasibility prototype may take a few weeks, while a production system with integrations and evaluation takes longer. We confirm a timeline only after reviewing the workflow and dependencies."),
            ("Do you train an AI model from scratch?", "Usually not. Many business outcomes are faster and safer with established models, approved data, retrieval, application logic and careful evaluation. Training or fine-tuning is considered only when evidence supports it."),
            ("Can AI connect with our existing CRM or software?", "Often yes when the product provides suitable APIs, webhooks and permissions. We verify access, data flow and failure handling before confirming the integration."),
            ("How do you reduce incorrect AI answers?", "We limit the job, ground responses in approved information where appropriate, test representative cases, show sources, set escalation rules and keep human approval for consequential actions."),
            ("Can we start with a small AI pilot?", "Yes. A contained pilot is usually the strongest starting point because it tests usefulness, quality, cost and adoption before more systems or responsibilities are added."),
            ("Does WeTakeFWD provide custom AI development in Delhi?", "Yes. WeTakeFWD works with Delhi and Delhi NCR businesses on focused AI applications, agents, retrieval systems and integrations. The engagement begins with the workflow, approved information, measurable outcome and controls required for dependable use."),
        ],
    ),
    dict(slug="ai-automation-services-india", path="/ai-automation-services-india", primary_keyword="AI Automation Services", title="AI Automation Services", short_title="AI automation", category="AI AUTOMATION", summary="Use AI to classify, extract or draft when your workflow receives information that rules alone can't interpret.", intro="Choose AI automation when someone has to interpret free-text enquiries, read different document layouts or draft a reply from approved information. Start with one of those steps; use ordinary rules to move the result between systems.", detail="A safe automation defines its trigger, allowed actions, validation rules and human checkpoint. We design those controls before connecting your website, inbox, CRM, documents or internal tools.", includes=["Workflow and automation discovery", "AI-assisted classification and drafting", "System integrations and approvals", "Monitoring, documentation and support"], use_case="A new enquiry can be classified, added to the CRM, assigned to the right person and acknowledged automatically while unusual requests wait for review.", meta_title="AI Automation Services in India | WeTakeFWD", meta_description="Practical AI automation services in India for connected workflows, less repetitive work and controlled human decisions.", faq=[("What should a business automate first?", "Start with a frequent, predictable process where delay or repetition has a measurable cost and exceptions can be reviewed safely."), ("Will automation replace our team?", "The goal is to remove avoidable administration and improve consistency. People remain responsible for judgement, relationships and high-impact decisions."), ("Does WeTakeFWD provide AI automation services near me?", "WeTakeFWD serves businesses across India remotely and can agree on-site requirements during discovery. We review the workflow, systems, information and responsible owner before recommending an automation scope.")]),
    dict(slug="ai-agent-development", path="/ai-agent-development", primary_keyword="AI Agent Development", title="AI Agent Development", short_title="AI agents", category="AI AGENTS", summary="Build AI agents that can use approved knowledge, tools and workflows with clear limits and escalation.", intro="AI agent development goes beyond a chat interface. An agent can interpret a request, retrieve relevant information, use permitted tools and prepare or complete a defined action. The useful version is narrow enough to test and transparent enough to supervise.", detail="We define the agent’s role, permissions, data sources, tools and stopping conditions. Evaluation covers routine requests, difficult cases and the handoff to a person when confidence or authority is insufficient.", includes=["Agent use-case and permission design", "Tool, API and knowledge connections", "Guardrails and human escalation", "Evaluation, logs and ongoing refinement"], use_case="An operations agent can review an incoming request, find the customer record, prepare the next action and ask for approval before making an external commitment.", meta_title="AI Agent Development in India | WeTakeFWD", meta_description="AI agent development for businesses in India, including tool integrations, approved knowledge, guardrails, evaluation and human handoff.", faq=[("What is the difference between an AI agent and chatbot?", "A chatbot mainly holds a conversation. An agent can also use authorised tools and follow a multi-step workflow to pursue a defined outcome."), ("How do you keep an AI agent controlled?", "We restrict tools and data, validate actions, log activity, set escalation rules and require approval for sensitive steps.")]),
    dict(slug="ai-chatbot-development", path="/ai-chatbot-development", primary_keyword="AI Chatbot Development", title="AI Chatbot Development", short_title="AI chatbots", category="CONVERSATIONAL AI", summary="Create website and support chatbots that answer from approved information and hand complex conversations to people.", intro="AI chatbot development should make it easier for customers or employees to find a reliable answer. We design the conversation around real questions, connect approved sources and make the human handoff obvious.", detail="The chatbot can live on a website, portal or supported messaging channel. We test answer quality, missing information, tone, privacy boundaries and escalation before launch.", includes=["Conversation and intent design", "Approved knowledge connections", "Lead capture and support workflows", "Testing, analytics and human handoff"], use_case="A website chatbot can explain services, collect the details needed for an enquiry and pass the conversation to the team when a question needs judgement.", meta_title="AI Chatbot Development in India | WeTakeFWD", meta_description="AI chatbot development in India for websites, customer support and internal knowledge, with approved answers and reliable human escalation.", faq=[("Can the chatbot use our website content?", "Yes. We can connect selected pages, documents or structured data and define which sources are approved for answers."), ("Can it capture leads?", "Yes. A chatbot can collect relevant details and send them into a CRM or enquiry workflow with consent and clear expectations.")]),
    dict(slug="custom-software-development", path="/custom-software-development", primary_keyword="Custom Software Development", title="Custom Software Development", short_title="custom software", category="SOFTWARE", summary="Build secure, practical business software around workflows that generic tools, spreadsheets and disconnected apps cannot support well.", intro="WeTakeFWD provides custom software development for businesses with an important process held together by spreadsheets, repeated manual work or disconnected tools. We design the product around the people using it, the decisions they need to make and the data that must stay accurate.", detail="A custom software project can include dashboards, customer portals, internal operations systems, CRM or ERP features and API integrations. Discovery clarifies the smallest useful release, permissions, technical ownership, hosting, security and the plan for support before development starts.", includes=["Product, workflow and technical discovery", "Dashboards, portals and internal business tools", "CRM, ERP, API and third-party integrations", "Testing, deployment, ownership and maintenance planning"], use_case="A service business can replace scattered spreadsheets with a role-based operations portal for enquiries, tasks, documents and reporting, while each team member sees only the information and actions relevant to their role.", meta_title="Custom Software Development in India | WeTakeFWD", meta_description="Custom software development in India for dashboards, portals, CRM and ERP features, operational tools and API integrations shaped around real workflows.", faq=[("What is included in custom software development?", "The scope can include discovery, workflow design, user experience, architecture, dashboards or portals, integrations, testing, deployment and an agreed support plan."), ("When is custom software better than an off-the-shelf tool?", "It makes sense when a critical workflow creates repeated workarounds, integration gaps or requirements that standard products cannot meet economically."), ("Can you integrate custom software with our current tools?", "Often yes. We assess the available APIs, data quality, permissions and security requirements before confirming the integration scope."), ("Who owns the code and system?", "Ownership, repositories, hosting, access and support responsibilities are agreed clearly in the proposal before development begins.")]),
    dict(slug="web-development", path="/web-development", primary_keyword="Website Development Services", title="Website Development Services", short_title="website development", category="WEB DEVELOPMENT", summary="Plan, design and build fast, mobile-friendly websites that make it easier for the right customers to understand your offer and get in touch.", intro="WeTakeFWD provides website development services for businesses that need a clearer digital presence and a dependable path from visit to enquiry. We plan the structure, messaging and user journey before developing a responsive website that works across phones, tablets and desktops.", detail="The work can include a new business website, service landing pages, a customer portal or an existing website redesign. Performance, accessibility, technical SEO, analytics and maintainable content are considered from the beginning, so the site can support growth after launch.", includes=["Website strategy, messaging and information architecture", "Responsive website design and development", "Landing pages, forms and enquiry journeys", "Performance, accessibility, technical SEO and analytics"], use_case="A professional-services business can use a focused website to explain each core service, answer buyer questions, route enquiries to the right person and create a stronger foundation for long-term search visibility.", meta_title="Website Development Services in India | WeTakeFWD", meta_description="Website development services in India for responsive sites, landing pages, portals and redesigns built for performance, enquiries and search visibility.", faq=[("What is included in website development services?", "The scope is shaped around your business, but it can include strategy, page structure, copy direction, responsive design, development, forms, analytics, technical SEO and launch support."), ("Can you redesign an existing website?", "Yes. We review the current content, performance and conversion paths, preserve what is useful and improve the areas that are no longer helping the business."), ("Will the website work on mobile?", "Yes. Responsive layouts, touch targets, readable content, page speed and real-device testing are part of the website development process."), ("Can the website help us get more enquiries?", "A website can make the next step clearer by combining the right messaging, service pages, calls to action, forms and reliable lead routing. Results also depend on traffic quality, offer and follow-up." )]),
    dict(slug="mobile-app-development", path="/mobile-app-development", primary_keyword="App Development Services", title="App Development Services", short_title="app development", category="MOBILE APPS", summary="Design and build practical mobile and web applications that make a valuable customer, field-team or operations task easier.", intro="WeTakeFWD provides app development services for businesses that need a focused customer application, internal tool or connected workflow. We begin with the user journey, the business task and the systems the app needs to work with before choosing the right technology.", detail="The scope can include product discovery, UX, responsive interfaces, mobile app development, web apps, APIs, authentication, notifications, integrations, testing and release planning. We prioritise a useful first version that solves one clear problem rather than a long feature list that delays launch.", includes=["App strategy, product discovery and user experience", "Mobile apps, responsive web apps and portals", "Backend APIs, authentication and business integrations", "Testing, release planning and improvement after launch"], use_case="A field-service business can give staff their assigned jobs, customer context, checklists and status updates in one application while managers see progress and exceptions without relying on multiple chat groups.", meta_title="App Development Services in India | WeTakeFWD", meta_description="App development services in India for mobile apps, web apps, customer portals and connected workflows, from discovery through testing and launch.", faq=[("What is included in app development services?", "A scope can include discovery, user experience, interface design, application development, APIs, integrations, authentication, testing, deployment and a plan for ongoing improvement."), ("Should we build a mobile app or web app?", "The best choice depends on the user task, device features, distribution needs, budget and how often the product will change. We assess these before recommending a build path."), ("Can you build the backend too?", "Yes. We can scope the APIs, database, authentication, integrations and administration tools required by the application."), ("Can you improve an existing app?", "Yes. We can review the current product, user journey, technical constraints and feedback, then prioritise the most valuable improvements.")]),
    dict(slug="business-automation-services", path="/business-automation-services", primary_keyword="Business Automation", title="Business Automation Services", short_title="process automation", category="OPERATIONS", summary="Automate approvals, reminders and handoffs with clear rules across the tools your team already uses.", intro="Choose business process automation when the next action follows a rule your team already knows. An approved purchase request can notify finance; an incomplete onboarding form can create a reminder. Neither step needs a model to interpret text.", detail="The result may combine forms, CRM updates, notifications, approvals, documents and reporting. Every workflow retains an owner and a clear way to handle exceptions.", includes=["Process mapping and bottleneck analysis", "Forms, rules and system integrations", "Approval and exception workflows", "Operational dashboards and documentation"], use_case="Employee onboarding can move from an accepted offer through document collection, account requests, approvals and reminders without chasing each step manually.", meta_title="Business Automation Services in India | WeTakeFWD", meta_description="Business automation services in India connecting forms, approvals, CRM, documents and reporting into reliable workflows with clear ownership.", faq=[("Does process automation always use AI?", "No. Reliable rules and integrations are often enough. We use AI only when it improves a step such as classification, extraction or drafting."), ("Can you automate across our current tools?", "Often yes, when the products provide suitable APIs, webhooks or integration options. We review access before confirming scope.")]),
    dict(slug="erp-development", path="/erp-development", primary_keyword="Custom ERP Development", title="Custom ERP Development", short_title="custom ERP", category="ERP SYSTEMS", summary="Build a role-based ERP around the operational information and controls your business actually needs.", intro="Custom ERP development can bring important operations into one controlled system when separate tools no longer provide a reliable view. We start with the processes and data model, then phase modules around the highest-value work.", detail="An ERP project requires careful ownership, permissions, migration and change management. We avoid an all-at-once replacement where a phased rollout can reduce risk and help teams adapt.", includes=["ERP discovery and process design", "Role-based modules and permissions", "Data migration and integrations", "Reporting, rollout and ongoing support"], use_case="A growing distributor can connect customer records, quotations, orders, inventory and management reporting while giving each role only the access it needs.", meta_title="Custom ERP Development in India | WeTakeFWD", meta_description="Custom ERP development in India for role-based operations, workflows, integrations, migration and reporting, delivered through practical phases.", faq=[("Should we customise an ERP or build one?", "We compare established products, configuration options, integration needs and long-term ownership before recommending a custom build."), ("Can an ERP be delivered in phases?", "Yes. A phased rollout by workflow or module usually lowers migration risk and gives users time to validate the system.")]),
]

# Core service pages are the pages WeTakeFWD wants search engines to rank.
SEO_PAGES.extend([
    dict(slug="crm-development", path="/crm-development", primary_keyword="Custom CRM Development", title="Custom CRM Development", short_title="CRM development", category="CRM SYSTEMS", summary="Design a CRM around the way your sales, service and operations teams actually capture, manage and follow up with customers.", intro="Custom CRM development is useful when customer information is spread across WhatsApp, spreadsheets, forms and individual inboxes. We create a clear system for capturing enquiries, assigning ownership, tracking the next step and keeping useful customer context in one place.", detail="The right CRM may include lead capture, pipelines, follow-up rules, reporting, permissions and connections to your website, WhatsApp or existing business tools. We start with the workflow and team adoption, then build only the features that support reliable use.", includes=["CRM workflow and pipeline design", "Lead capture, assignment and follow-up", "Customer records, roles and reporting", "Website, WhatsApp and business-tool integrations"], use_case="A service business can turn website and WhatsApp enquiries into assigned CRM records, schedule follow-ups and give managers a clear view of active opportunities.", meta_title="Custom CRM Development in India | WeTakeFWD", meta_description="Custom CRM development in India for lead capture, sales pipelines, customer records, follow-up automation, reporting and connected business workflows.", faq=[("When do we need a custom CRM?", "A custom CRM is useful when your customer process has requirements that off-the-shelf tools cannot support cleanly, or when important context is being lost between disconnected tools."), ("Can a CRM connect with our website and WhatsApp?", "Often yes. We assess the available integration options, permissions and consent requirements before confirming the scope."), ("Can we move data from spreadsheets?", "Yes. We can review the structure and quality of existing data, plan a safe migration and define who will own ongoing data quality.")]),
    dict(slug="ecommerce-development", path="/ecommerce-development", primary_keyword="Ecommerce Development Services", title="Ecommerce Development Services", short_title="ecommerce development", category="ECOMMERCE", summary="Build ecommerce websites that make it easy for customers to browse, trust, buy and receive the right follow-up.", intro="WeTakeFWD provides ecommerce development services for businesses that need an online store connected to their real catalogue, payments, operations and customer journey. We plan product discovery, purchase flow and the information buyers need before building the storefront.", detail="The work can include ecommerce website development, product structure, payment integration, order notifications, customer accounts, analytics and connections to CRM or operations tools. The goal is a reliable buying experience, not just a product grid.", includes=["Ecommerce strategy and customer journey design", "Product catalogue and storefront development", "Payments, orders and operational integrations", "Analytics, conversion improvements and support planning"], use_case="A growing retailer can give customers a mobile-friendly store, send order information into its internal workflow and retain the customer context needed for support and repeat purchases.", meta_title="Ecommerce Development Services in India | WeTakeFWD", meta_description="Ecommerce development services in India for online stores, product catalogues, payment and order integrations, customer journeys and connected operations.", faq=[("Can you build a custom ecommerce website?", "Yes. We can scope a storefront around your product catalogue, buying journey, operations and any integrations that are genuinely needed."), ("Can the store connect with payments and CRM tools?", "Often yes. We confirm the platforms, API access and operational requirements before designing the integration."), ("Can you improve an existing ecommerce site?", "Yes. We can review mobile experience, product discovery, checkout flow, performance and the connection between orders and customer support.")]),
    dict(slug="api-integration", path="/api-integration", primary_keyword="API Integration Services", title="API Integration Services", short_title="API integrations", category="INTEGRATIONS", summary="Connect the business tools you already use so data, tasks and customer context move reliably between them.", intro="API integration services help remove the repeated copying, missed updates and disconnected handoffs that appear when important tools do not share information. We map the trigger, data, rules, owner and exceptions before connecting systems.", detail="Integrations can connect websites, forms, CRM, WhatsApp, payment systems, ERP, documents and internal software. We design secure data handling, validation and monitoring so an automation can be understood and maintained after launch.", includes=["Integration discovery and system mapping", "API, webhook and data-flow implementation", "Validation, alerts and exception handling", "Documentation, monitoring and maintenance planning"], use_case="A website form can create a CRM record, notify the correct owner and send a confirmation while invalid or unusual requests remain visible for review.", meta_title="API Integration Services in India | WeTakeFWD", meta_description="API integration services in India connecting websites, CRM, WhatsApp, payments, ERP, documents and business tools into reliable workflows.", faq=[("What can API integration connect?", "It can connect compatible tools such as websites, forms, CRM, payments, messaging, ERP, documents and custom software when suitable APIs or webhooks are available."), ("Will we lose control of the process?", "No. We define validation rules, alerts, owners and exception paths so people can review and manage important cases."), ("Can you integrate our existing software?", "Often yes. We first assess its API access, documentation, data quality, permissions and security requirements.")]),
    dict(slug="website-redesign", path="/website-redesign", primary_keyword="Website Redesign Services", title="Website Redesign Services", short_title="website redesign", category="WEBSITE STRATEGY", summary="Redesign an outdated website around clearer messaging, stronger mobile experience and a better route to enquiry.", intro="Website redesign should solve a business problem, not only change colours or layouts. We review the current website, the customer journey, service information, search visibility and enquiry path before deciding what needs to be preserved, improved or rebuilt.", detail="A redesign can improve page structure, copy direction, responsive design, performance, accessibility, conversion paths and technical SEO. We plan migration carefully so valuable pages, content and links are not discarded without reason.", includes=["Website audit and redesign strategy", "Content structure and conversion-path improvement", "Responsive design, performance and accessibility", "SEO-aware migration, launch and measurement"], use_case="A professional-services business can replace a confusing, slow website with clearer service pages, useful buyer information and a contact journey that routes enquiries properly.", meta_title="Website Redesign Services in India | WeTakeFWD", meta_description="Website redesign services in India for clearer messaging, responsive design, faster performance, SEO-aware migration and stronger enquiry journeys.", faq=[("Should we redesign or improve our existing website?", "We review what is working, what customers struggle with and what search engines already understand before recommending a focused improvement or a full redesign."), ("Will a redesign affect SEO?", "It can if handled carelessly. We plan URLs, redirects, page content and technical checks so valuable search signals are protected during launch."), ("Can you redesign only key pages?", "Yes. A focused redesign of core service, landing or enquiry pages can be a sensible first step when the rest of the site does not need immediate replacement.")]),
    dict(slug="digital-marketing", path="/digital-marketing", primary_keyword="Digital Marketing Services", title="Digital Marketing Services", short_title="digital marketing", category="DIGITAL MARKETING", summary="Build a practical digital marketing system that connects visibility, clear offers, landing pages and timely lead follow-up.", intro="WeTakeFWD provides digital marketing services for businesses that want a more connected path from discovery to meaningful enquiry. We begin with the audience, offer, service pages and response process before selecting the right mix of search, paid campaigns, content or automation.", detail="The work can include search visibility, conversion-focused landing pages, Google and Meta campaign support, analytics, lead tracking and follow-up workflows. We measure the quality of conversations and opportunities, not only traffic or reach.", includes=["Digital marketing strategy and audience research", "SEO, landing pages and conversion improvement", "Google and Meta campaign support", "Analytics, lead tracking and follow-up systems"], use_case="A service business can connect search campaigns to a relevant landing page, track real enquiries and acknowledge requests quickly while the team follows up with the needed context.", meta_title="Digital Marketing Services in India | WeTakeFWD", meta_description="Digital marketing services in India combining SEO, landing pages, Google and Meta campaigns, analytics, lead tracking and practical automation.", faq=[("What is included in digital marketing services?", "The right scope may include audience research, search visibility, campaigns, landing pages, content, analytics and enquiry follow-up. It depends on the business goal and current setup."), ("Do you guarantee leads or rankings?", "No. Results depend on the offer, market, budget, competition, website and sales process. We define measurable work and improve based on evidence."), ("Can digital marketing connect to our CRM?", "Yes. We can connect forms, campaign tracking and lead sources to a CRM so the team has useful context when following up.")]),
])

# Local marketing pages use distinct market context rather than swapping only
# a city name. This keeps each landing page useful to a local searcher and
# avoids thin, duplicated doorway-page content.
LOCATION_MARKETING_PAGES = [
    dict(slug="marketing-agency-delhi", path="/marketing-agency-delhi", location="Delhi", primary_keyword="Marketing Agency in Delhi", title="Marketing Agency in Delhi", short_title="Delhi growth marketing", category="DELHI / LOCAL GROWTH", summary="AI-powered marketing, websites and lead systems for businesses competing across Delhi's fast-moving local market.", intro="Delhi buyers move between search, social media, maps, websites and WhatsApp before they enquire. WeTakeFWD brings those touchpoints into one practical plan, helping service businesses explain their offer clearly, reach relevant local demand and respond without losing context.", detail="We shape the work around your audience, service area and sales process. That may combine local search pages, campaign landing pages, paid media, content and an automated enquiry flow—measured by qualified conversations rather than surface-level traffic.", includes=["Delhi-focused search and content strategy", "Landing pages and conversion journeys", "Google and Meta campaign support", "CRM, WhatsApp and follow-up automation"], use_case="A Delhi professional-services firm can connect a focused local service page with search campaigns, call and form tracking, and an immediate WhatsApp acknowledgement before a team member follows up.", meta_title="Marketing Agency in Delhi | AI-Powered Growth — WeTakeFWD", meta_description="WeTakeFWD is an AI-powered marketing agency serving Delhi businesses with local SEO, performance campaigns, conversion-focused websites and lead automation.", faq=[("Do you work with businesses across Delhi?", "Yes. We can support businesses serving individual neighbourhoods, multiple Delhi zones or the wider NCR, with the campaign and page structure matched to the real service area."), ("What should a Delhi business improve first?", "We normally review local visibility, the clarity of the offer, the enquiry path and response time before deciding whether SEO, advertising, content or automation should lead.")]),
    dict(slug="marketing-agency-noida", path="/marketing-agency-noida", location="Noida", primary_keyword="Marketing Agency in Noida", title="Marketing Agency in Noida", short_title="Noida growth marketing", category="NOIDA / LOCAL GROWTH", summary="Connected digital marketing for Noida companies that need clearer positioning, stronger lead generation and faster follow-up.", intro="Noida has a dense mix of technology, professional services, education, healthcare and property businesses competing for the same digital attention. We help companies turn that competition into a focused growth system built around the right audience and a clear next step.", detail="The work can connect search visibility, campaign creative, conversion-focused pages, CRM routing and AI-assisted follow-up. We report on meaningful enquiries and progression, so the marketing plan remains tied to commercial outcomes.", includes=["Noida market and competitor positioning", "SEO and high-intent service pages", "Performance campaigns and landing pages", "Lead routing and response automation"], use_case="A Noida B2B company can publish pages for its highest-value services, run a tightly scoped search campaign and send every enquiry into a shared pipeline with ownership and response reminders.", meta_title="Marketing Agency in Noida | Digital Growth — WeTakeFWD", meta_description="Marketing agency serving Noida businesses with SEO, paid campaigns, high-converting websites and AI-powered lead management built around measurable growth.", faq=[("Can you support a Noida B2B company?", "Yes. We can align service positioning, search content, campaigns and lead handling around a longer B2B buying journey."), ("Do you provide local SEO in Noida?", "Yes. Local SEO can include service-area structure, on-page optimisation, business profile guidance, useful local content and measurement through search tools.")]),
    dict(slug="marketing-agency-gurgaon", path="/marketing-agency-gurgaon", location="Gurugram", primary_keyword="Marketing Agency in Gurgaon", title="Marketing Agency in Gurgaon", short_title="Gurgaon growth marketing", category="GURGAON / LOCAL GROWTH", summary="Strategy, creative and automation for Gurgaon businesses selling to demanding B2B and consumer audiences.", intro="Gurgaon's business market rewards clear positioning and a polished buying experience. We help growing teams connect brand communication, demand generation and lead operations so the promise in an advertisement continues through the website and sales handoff.", detail="A plan may include executive-led content, search pages, paid acquisition, landing-page experiments and automated qualification. We use Gurgaon and Gurugram naturally across search content while keeping the writing useful for people rather than repetitive for algorithms.", includes=["B2B positioning and demand strategy", "Search, content and paid acquisition", "Conversion-focused website experiences", "Lead qualification and CRM workflows"], use_case="A Gurgaon consultancy can turn its expertise into a search-led content series, route high-intent enquiries to the right practice and nurture earlier-stage prospects without manual spreadsheet tracking.", meta_title="Marketing Agency in Gurgaon (Gurugram) | WeTakeFWD", meta_description="AI-powered marketing agency for Gurgaon and Gurugram businesses, combining B2B strategy, SEO, paid acquisition, websites and lead automation.", faq=[("Do you optimise for both Gurgaon and Gurugram searches?", "Yes. We use both recognised location names where they fit naturally, while keeping one clear canonical page instead of creating duplicate versions."), ("Can you work with an in-house marketing team?", "Yes. We can take ownership of a defined workstream or support strategy, technology and automation alongside your internal team.")]),
    dict(slug="marketing-agency-lucknow", path="/marketing-agency-lucknow", location="Lucknow", primary_keyword="Marketing Agency in Lucknow", title="Marketing Agency in Lucknow", short_title="Lucknow growth marketing", category="LUCKNOW / LOCAL GROWTH", summary="Local visibility and lead-generation systems for Lucknow businesses ready to build a stronger digital presence.", intro="Lucknow businesses often grow through a combination of reputation, referrals and increasingly competitive online discovery. We help translate real credibility into a clear digital experience that can be found, understood and acted on by local customers.", detail="We can strengthen service pages, local search foundations, campaign landing pages, social communication and enquiry follow-up. The plan is matched to your category and capacity so growth does not depend on publishing more content without a purpose.", includes=["Lucknow local-search foundations", "Service pages and website improvement", "Social and paid campaign planning", "WhatsApp and enquiry follow-up"], use_case="A Lucknow healthcare or education business can create clear location and service information, capture the right enquiry details and automatically confirm the next step while keeping sensitive decisions with staff.", meta_title="Marketing Agency in Lucknow | Local Growth — WeTakeFWD", meta_description="Marketing agency serving Lucknow with local SEO, websites, social and paid campaigns, plus practical automation that helps teams respond to leads faster.", faq=[("Is local SEO useful for a Lucknow service business?", "It can be, especially when customers search by service and location. The page, business information, reviews strategy and enquiry experience need to support one another."), ("Can you improve our existing Lucknow business website?", "Yes. We can audit the current structure, speed, mobile experience, content and conversion path before recommending focused improvements.")]),
    dict(slug="marketing-agency-kanpur", path="/marketing-agency-kanpur", location="Kanpur", primary_keyword="Marketing Agency in Kanpur", title="Marketing Agency in Kanpur", short_title="Kanpur growth marketing", category="KANPUR / LOCAL GROWTH", summary="Practical digital growth for Kanpur manufacturers, service companies and local brands seeking better-quality enquiries.", intro="Kanpur combines established manufacturing and trade with a growing base of modern service and consumer businesses. We help companies present their capabilities clearly online and build a dependable route from search or campaign to a qualified business conversation.", detail="For industrial and B2B companies, that may mean technical service pages, enquiry qualification and CRM visibility. For local consumer businesses, the focus may shift to maps, offers, landing pages and rapid response. The channel follows the buying journey.", includes=["B2B and local-market positioning", "SEO service and capability pages", "Campaign landing pages and tracking", "Qualified enquiry and CRM workflows"], use_case="A Kanpur manufacturer can create capability pages for the products buyers actually search, capture specifications in the enquiry form and route requests by product line before sales follow-up.", meta_title="Marketing Agency in Kanpur | SEO & Leads — WeTakeFWD", meta_description="Marketing agency for Kanpur businesses, delivering SEO, websites, paid campaigns and lead automation for manufacturers, services and local brands.", faq=[("Do you work with manufacturing businesses in Kanpur?", "Yes. We can structure technical capabilities for search and buyers, then improve qualification and routing so the sales team receives useful context."), ("Can you run campaigns outside Kanpur too?", "Yes. A Kanpur-based company can target regional, national or export audiences when the offer, landing page and sales capability support that reach.")]),
    dict(slug="marketing-agency-ghaziabad", path="/marketing-agency-ghaziabad", location="Ghaziabad", primary_keyword="Marketing Agency in Ghaziabad", title="Marketing Agency in Ghaziabad", short_title="Ghaziabad growth marketing", category="GHAZIABAD / LOCAL GROWTH", summary="Local and NCR-wide marketing systems for Ghaziabad businesses that want more consistent discovery and follow-up.", intro="Ghaziabad businesses can serve a highly local catchment or compete across the wider Delhi NCR. We define the true market first, then create the pages, campaigns and response journey needed to reach it without scattering the budget across unrelated audiences.", detail="Local search and maps may lead for neighbourhood services, while B2B companies may need regional search pages, paid campaigns and stronger qualification. In both cases, tracking and timely follow-up make the activity accountable.", includes=["Ghaziabad and NCR search strategy", "Local pages and conversion design", "Google and social campaign support", "Lead tracking and automated follow-up"], use_case="A Ghaziabad home-services business can organise pages by real service coverage, track calls and forms by campaign, and automatically acknowledge requests while dispatch staff review availability.", meta_title="Marketing Agency in Ghaziabad | WeTakeFWD", meta_description="AI-powered marketing agency serving Ghaziabad with local SEO, websites, paid campaigns and connected lead follow-up across Ghaziabad and Delhi NCR.", faq=[("Should we target Ghaziabad or all of Delhi NCR?", "That depends on delivery capacity, margins and how customers search. We recommend the smallest accurate service area first, then expand from performance evidence."), ("Can you help with Google Business Profile visibility?", "We can guide profile accuracy, service information, landing-page alignment, measurement and a responsible review process; rankings cannot be guaranteed.")]),
    dict(slug="marketing-agency-agra", path="/marketing-agency-agra", location="Agra", primary_keyword="Marketing Agency in Agra", title="Marketing Agency in Agra", short_title="Agra growth marketing", category="AGRA / LOCAL GROWTH", summary="Digital marketing for Agra businesses across tourism, hospitality, retail, professional services and local commerce.", intro="Agra attracts local buyers and visitors with very different needs. We help businesses separate those audiences, communicate the right value at the right moment and make booking, calling or enquiring straightforward on mobile.", detail="Depending on the business, the plan can combine local discovery, multilingual or visitor-friendly content, campaign landing pages, reputation signals and WhatsApp response flows. Clear measurement shows which audience and offer create useful demand.", includes=["Local and visitor audience strategy", "Mobile-first pages and local SEO", "Search and social campaign support", "Booking and WhatsApp enquiry flows"], use_case="An Agra hospitality or experience business can connect high-intent visitor searches to a fast mobile landing page, capture date and group details and confirm receipt immediately on WhatsApp.", meta_title="Marketing Agency in Agra | Local Digital Growth — WeTakeFWD", meta_description="Marketing agency serving Agra businesses with local SEO, mobile websites, paid campaigns and enquiry automation for hospitality, retail and services.", faq=[("Can you market an Agra tourism business?", "Yes. We can separate visitor segments and search intent, improve mobile information and create a clearer booking or enquiry path."), ("Do you create content for local customers too?", "Yes. Content and campaigns can be planned separately for residents, domestic visitors, international visitors or B2B buyers where relevant.")]),
    dict(slug="marketing-agency-varanasi", path="/marketing-agency-varanasi", location="Varanasi", primary_keyword="Marketing Agency in Varanasi", title="Marketing Agency in Varanasi", short_title="Varanasi growth marketing", category="VARANASI / LOCAL GROWTH", summary="Search, content and conversion systems for Varanasi businesses serving residents, visitors and wider regional markets.", intro="Varanasi has strong local identity and year-round visitor demand, but not every business serves the same audience. We build marketing around the real customer journey—whether that begins with a nearby search, travel research, social discovery or a referral.", detail="Useful local content, mobile speed and clear contact information form the foundation. Campaigns and automation can then extend reach and improve response while preserving an authentic business voice.", includes=["Varanasi audience and search planning", "Local SEO and useful content", "Mobile landing pages and campaigns", "Enquiry capture and response automation"], use_case="A Varanasi experience, hospitality or professional-services business can create distinct journeys for local and visitor enquiries, collect the right details and route them without mixing every request in one inbox.", meta_title="Marketing Agency in Varanasi | WeTakeFWD", meta_description="Marketing agency for Varanasi businesses, combining local SEO, content, mobile-first websites, campaigns and practical enquiry automation.", faq=[("Can you target both local customers and visitors to Varanasi?", "Yes. We separate their intent, messaging and conversion path so each audience reaches relevant information rather than one generic page."), ("Can the website support more than one language?", "Yes, when the audience needs it. Language pages should be properly translated and maintained, not automatically duplicated solely for rankings.")]),
    dict(slug="marketing-agency-delhi-ncr", path="/marketing-agency-delhi-ncr", location="Delhi NCR", primary_keyword="Marketing Agency in Delhi NCR", title="Marketing Agency in Delhi NCR", short_title="Delhi NCR growth marketing", category="DELHI NCR / REGIONAL GROWTH", summary="One connected marketing and automation partner for businesses operating across Delhi, Noida, Gurgaon, Ghaziabad and the wider NCR.", intro="Delhi NCR is not one uniform market. Search behaviour, competition, customer value and service capacity can change by city and business category. We help multi-location and region-wide businesses build one strategy with clear local relevance instead of duplicating the same page everywhere.", detail="The system can combine regional positioning, accurate location pages, central campaign measurement, shared CRM processes and location-aware lead routing. Each market earns its place through genuine service coverage and useful information.", includes=["Delhi NCR market and location architecture", "Regional SEO and performance campaigns", "Shared landing-page and tracking system", "Location-aware CRM and lead routing"], use_case="A business serving Delhi, Noida and Gurgaon can run one reporting framework while routing enquiries by location, service and availability to the right team with a consistent response standard.", meta_title="Marketing Agency in Delhi NCR | AI Growth — WeTakeFWD", meta_description="Marketing agency for Delhi NCR businesses, connecting regional SEO, paid campaigns, conversion-focused websites and location-aware lead automation.", faq=[("Should every NCR location have its own page?", "Only when the business genuinely serves that location and can provide useful, location-specific information. Otherwise, a strong regional page is more honest and maintainable."), ("Can you manage leads across several NCR locations?", "Yes. We can design forms, CRM rules and notifications that route enquiries by location, service, ownership or availability.")]),
]

SEO_PAGES.extend(LOCATION_MARKETING_PAGES)

# Broad city hubs combine closely related capabilities around one local business
# journey. They are intentionally distinct from single-service location pages.
CITY_SERVICE_PAGES = [
    dict(
        slug="digital-growth-automation-etah", path="/digital-growth-automation-etah",
        location="Etah", area_type="AdministrativeArea", primary_keyword="Digital Growth and Automation Services in Etah",
        title="Digital Growth and Automation Services in Etah", short_title="Etah digital systems",
        category="ETAH / DIGITAL GROWTH + AUTOMATION",
        summary="Websites, marketing, custom software and practical automation for Etah businesses ready to improve how they attract customers and manage everyday work.",
        intro="Businesses in Etah often manage enquiries, follow-ups, records and customer communication through a mix of phone calls, WhatsApp, paper and spreadsheets. WeTakeFWD helps turn those disconnected steps into a clearer digital journey—from being discovered online to responding quickly and keeping important work organised.",
        detail="The right starting point depends on the bottleneck. A school may need a clearer admissions and parent communication flow; a retailer may need local discovery and faster enquiry handling; a clinic or service business may need appointment, reminder and follow-up automation. We begin with one useful outcome, preserve human ownership and build only what the team can maintain.",
        includes=["Website, app and ecommerce development", "SEO, Google Ads, Meta Ads and social content", "WhatsApp enquiry and follow-up workflows", "Custom software and AI-assisted automation"],
        use_case="An Etah school can connect its website enquiry form to an organised admissions workflow, acknowledge parents immediately, assign follow-up to the right staff member and keep every conversation visible without replacing the personal support families expect.",
        meta_title="Digital Growth & Automation Services in Etah | WeTakeFWD",
        meta_description="Websites, apps, SEO, Google and Meta ads, software and AI automation for schools, shops and growing businesses across Etah district.",
        faq=[
            ("What services does WeTakeFWD provide for Etah businesses?", "We can combine websites, apps, ecommerce, SEO, Google Ads, Meta Ads, social content, lead handling, WhatsApp and CRM workflows, custom software and practical AI automation. The first scope is based on the business problem rather than a fixed package."),
            ("Which areas around Etah can you support?", "We can work remotely with organisations across Etah district, including Etah city, Jalesar, Aliganj, Awagarh and nearby areas. Any on-site requirement, availability or local presence is confirmed accurately before work begins."),
            ("Can you work with schools, shops, clinics and restaurants in Etah?", "Yes. We shape the workflow around the organisation, its customers and the tools already in use. Any sector-specific privacy, consent or professional requirement must be reviewed before implementation."),
            ("Do you need to replace our current tools?", "Not always. We first assess the website, WhatsApp process, spreadsheets, CRM or other systems already in use and keep what still works."),
            ("Can you guarantee that an Etah business will rank first on Google?", "No. Search visibility depends on relevance, competition, technical quality, reviews, authority and ongoing work. We improve the elements we can control and measure performance through Search Console and enquiry data."),
        ],
    ),
    dict(
        slug="digital-growth-automation-agra", path="/digital-growth-automation-agra",
        location="Agra", primary_keyword="Digital Growth and Automation Services in Agra",
        title="Digital Growth and Automation Services in Agra", short_title="Agra digital systems",
        category="AGRA / DIGITAL GROWTH + AUTOMATION",
        summary="Connected marketing, websites, custom software and automation for Agra businesses serving local customers, visitors and wider markets.",
        intro="Agra businesses can serve very different audiences: residents looking for a nearby service, visitors planning an experience, buyers comparing products and teams managing operations behind the scenes. WeTakeFWD helps create a clear digital path for each audience instead of sending every customer into the same generic page or inbox.",
        detail="A useful system may combine fast mobile pages, search and campaign journeys, WhatsApp response flows, booking or enquiry capture, CRM visibility and custom operational tools. Hospitality and tourism businesses may prioritise visitor information and booking; retailers and service teams may need local discovery, follow-up and repeat-customer workflows; growing operations may benefit from dashboards or custom software.",
        includes=["Local and visitor-focused websites and marketing", "Booking, WhatsApp and CRM automation", "Custom software, portals and operational dashboards", "AI-assisted customer and team workflows"],
        use_case="An Agra hospitality business can separate local and visitor enquiries, collect dates and group details on a mobile-friendly page, acknowledge the request through WhatsApp and route it to the right person while unusual requests remain visible for review.",
        meta_title="Digital Growth & Automation Services in Agra | WeTakeFWD",
        meta_description="Digital growth, websites, custom software, WhatsApp and AI automation services for hospitality, retail and growing businesses in Agra.",
        faq=[
            ("How can WeTakeFWD support a business in Agra?", "We can improve the journey from discovery to enquiry and follow-up through websites, search, campaigns, WhatsApp and CRM automation, custom software and focused AI workflows."),
            ("Can you support both local customers and visitors to Agra?", "Yes. We can separate the content, landing pages and enquiry paths for residents, domestic visitors, international visitors or B2B buyers where those audiences genuinely differ."),
            ("Do you build custom software for Agra businesses?", "Yes. When standard tools cannot support an important workflow economically, we can scope dashboards, portals, booking or operations tools and integrations around the people who will use them."),
            ("Will one project include marketing, software and automation together?", "It can, but it does not have to. We normally start with the highest-value bottleneck and connect additional capabilities only when they support a measurable outcome."),
        ],
    ),
]

SEO_PAGES.extend(CITY_SERVICE_PAGES)

APP_DEVELOPMENT_CITY_PAGES = [
    dict(
        slug="app-development-etah", path="/app-development/etah", location="Etah", parent_path="/mobile-app-development",
        primary_keyword="App Development in Etah", title="App Development in Etah",
        short_title="Etah app development", category="ETAH / APP DEVELOPMENT",
        summary="Focused mobile and web applications for Etah schools, service businesses, retailers and growing operational teams.",
        intro="An app is useful when customers or staff need to complete an important task repeatedly. For Etah organisations, that may mean admissions and parent communication, bookings, field updates, customer orders or a simpler way to manage work that currently moves through calls, paper and chat groups.",
        detail="We begin with the users, the repeated task and the information they need. The first release stays focused, works well on everyday mobile devices and includes the administration, permissions and support plan required to keep it useful after launch.",
        includes=["Mobile product and workflow discovery", "Responsive web apps and cross-platform applications", "Secure logins, roles and administration", "APIs, notifications and existing-system integrations"],
        use_case="An Etah school can give parents one mobile-friendly place for notices, fee information and approved student updates while staff manage content through role-based controls.",
        meta_title="App Development in Etah | Mobile & Web Apps — WeTakeFWD",
        meta_description="App development in Etah for schools, shops and service businesses, including mobile-friendly web apps, portals, integrations and support.",
        faq=[
            ("What kinds of apps can you build for Etah businesses?", "We can build customer portals, booking and enquiry apps, school and staff workflows, field-service tools, dashboards and other focused applications based on a defined operational need."),
            ("Do we need separate Android and iPhone apps?", "Not always. A responsive web app or cross-platform build may cover the audience more efficiently. We recommend an approach after reviewing device needs, offline use, notifications and budget."),
            ("Can you improve an existing app or portal?", "Yes. We can review usability, performance, architecture and unfinished workflows before recommending a focused improvement plan."),
        ],
    ),
    dict(
        slug="app-development-agra", path="/app-development/agra", location="Agra", parent_path="/mobile-app-development",
        primary_keyword="App Development in Agra", title="App Development in Agra",
        short_title="Agra app development", category="AGRA / APP DEVELOPMENT",
        summary="Mobile and web applications for Agra hospitality, tourism, retail, professional services and operational teams.",
        intro="Agra businesses may serve residents, visitors, partners and staff through very different journeys. A focused app can make booking, service information, ordering, customer support or internal coordination easier without forcing every user through the same process.",
        detail="We map the customer or team journey first, then define the smallest release that creates value. Projects can include multilingual content, booking and payment integrations, notifications, dashboards and a controlled handoff to staff when a request needs personal attention.",
        includes=["Customer journey and app experience design", "Booking, ordering and service applications", "Payment, CRM and notification integrations", "Admin dashboards, analytics and ongoing improvement"],
        use_case="An Agra experience provider can offer mobile booking, date and group selection, confirmation and support while its team manages availability and exceptions from one dashboard.",
        meta_title="App Development in Agra | Mobile & Web Apps — WeTakeFWD",
        meta_description="App development in Agra for hospitality, tourism, retail and service businesses, from product planning and UX to integrations and support.",
        faq=[
            ("Can you build a booking app for an Agra business?", "Yes. The scope can include availability, booking details, confirmations, payment integration and an administration view, subject to the operational and provider requirements."),
            ("Can an app support more than one language?", "Yes, when the audience requires it. The content and interface should be properly translated, reviewed and maintained rather than automatically duplicated."),
            ("Will the app connect with our website or CRM?", "Often yes. We assess the available APIs, data ownership and security requirements before confirming each integration."),
        ],
    ),
    dict(
        slug="app-development-aligarh", path="/app-development/aligarh", location="Aligarh", parent_path="/mobile-app-development",
        primary_keyword="App Development in Aligarh", title="App Development in Aligarh",
        short_title="Aligarh app development", category="ALIGARH / APP DEVELOPMENT",
        summary="Practical mobile and web apps for Aligarh manufacturers, educational organisations, distributors and service teams.",
        intro="An Aligarh organisation may need an application for customers, dealers, students, field staff or internal operations. The right product begins with the workflow—such as quotations, order visibility, service requests, attendance or document access—not with a long feature list.",
        detail="We define roles, data, approvals and integrations before development. A phased release can prove the most important workflow first and reduce the risk of replacing spreadsheets, messaging groups or older software all at once.",
        includes=["B2B, education and operations app discovery", "Dealer, customer and staff portals", "Workflow, document and approval features", "Backend APIs, dashboards and phased rollout"],
        use_case="An Aligarh distributor can give dealers a mobile-friendly catalogue and enquiry flow while the sales team receives structured product, quantity and location details in an internal dashboard.",
        meta_title="App Development in Aligarh | Business Apps — WeTakeFWD",
        meta_description="App development in Aligarh for manufacturers, education, distribution and service teams, including portals, workflows, APIs and dashboards.",
        faq=[
            ("Can you build an app for a manufacturing or distribution workflow?", "Yes. We can scope catalogue, enquiry, dealer, order-status, field-service or internal approval workflows around the systems and roles already in place."),
            ("Can the app work with weak or intermittent connectivity?", "Where the workflow requires it, we can plan caching or limited offline behaviour. The exact capability depends on the data, conflict rules and device environment."),
            ("How do you decide the first version?", "We prioritise the smallest set of features that completes one valuable user journey and can be tested with real users before expansion."),
        ],
    ),
    dict(
        slug="app-development-mathura", path="/app-development/mathura", location="Mathura", parent_path="/mobile-app-development",
        primary_keyword="App Development in Mathura", title="App Development in Mathura",
        short_title="Mathura app development", category="MATHURA / APP DEVELOPMENT",
        summary="Customer and operations applications for Mathura hospitality, local services, education, retail and visitor-focused businesses.",
        intro="Mathura organisations can serve local customers, visitors and distributed teams with different information needs. A well-scoped app can simplify reservations, service requests, schedules, customer communication or staff coordination while keeping the human support route obvious.",
        detail="We plan mobile usability, content management, permissions and integrations together. Where users do not need an app-store download, a progressive web app can offer a fast home-screen experience with easier distribution and maintenance.",
        includes=["Visitor and local-customer journey design", "Reservations, schedules and service-request apps", "Progressive web and cross-platform development", "Content, notification and administration tools"],
        use_case="A Mathura hospitality or experience team can publish current service information, collect reservation details and send confirmations while staff handle changes and special requests personally.",
        meta_title="App Development in Mathura | Mobile & Web Apps — WeTakeFWD",
        meta_description="App development in Mathura for hospitality, local services, education and retail, including booking, customer and operations applications.",
        faq=[
            ("Can you build an app for visitors as well as local customers?", "Yes. We can separate journeys, content and actions for each audience where their needs genuinely differ."),
            ("Would a progressive web app be enough?", "Often it can be. A progressive web app is easier to open and update, while a native or cross-platform app may be better when deeper device features or app-store distribution are important."),
            ("Can staff update information without a developer?", "Yes. We can include an administration area for approved staff to manage content, availability or workflow data based on their roles."),
        ],
    ),
    dict(
        slug="app-development-ghaziabad", path="/app-development-ghaziabad", location="Ghaziabad",
        primary_keyword="App Development in Ghaziabad", title="App Development in Ghaziabad",
        short_title="Ghaziabad app development", category="GHAZIABAD / APP DEVELOPMENT",
        summary="Mobile and web applications for Ghaziabad service teams, distributors, field operations and growing businesses.",
        intro="Ghaziabad teams often coordinate customers, field staff, inventory, documents and approvals across several tools. A focused application can create one dependable workflow while preserving the roles and checks that matter to the business.",
        detail="Projects can cover customer portals, field-service apps, dealer workflows, task and document systems or operational dashboards. We define security, integration and ownership early so the application can be supported as usage grows.",
        includes=["Customer, dealer and field-service applications", "Role-based tasks, documents and approvals", "CRM, ERP and third-party integrations", "Testing, deployment and maintenance planning"],
        use_case="A Ghaziabad field-service team can receive assigned jobs, view customer context, complete a checklist and submit status updates while managers monitor exceptions from a dashboard.",
        meta_title="App Development in Ghaziabad | Business Apps — WeTakeFWD",
        meta_description="App development in Ghaziabad for customer portals, field operations, dealers and service teams, with integrations and role-based workflows.",
        faq=[
            ("Can you build a field-service app for a Ghaziabad team?", "Yes. The app can support assignments, customer details, checklists, documents, status updates and escalation based on the confirmed workflow."),
            ("Can the application connect to an ERP or CRM?", "Often yes when the existing product provides suitable APIs and access. We verify technical and security dependencies before committing to an integration."),
            ("Do you provide maintenance after launch?", "Yes. Monitoring, updates, support response and ongoing improvements are scoped clearly before launch."),
        ],
    ),
    dict(
        slug="app-development-noida", path="/app-development-noida", location="Noida",
        primary_keyword="App Development in Noida", title="App Development in Noida",
        short_title="Noida app development", category="NOIDA / APP DEVELOPMENT",
        summary="Product-focused mobile and web application development for Noida startups, B2B teams and operational businesses.",
        intro="Noida product and operations teams may need a customer application, an internal platform or a new workflow inside an existing system. We start with the user outcome, product boundaries and evidence needed to decide whether the first release is working.",
        detail="The build can combine product discovery, interface design, backend APIs, authentication, integrations, analytics and deployment. We can collaborate with an internal engineering team or own a clearly defined product scope with documented responsibilities.",
        includes=["Product discovery, prototyping and UX", "Cross-platform mobile and responsive web apps", "Backend APIs, authentication and integrations", "Analytics, testing and release planning"],
        use_case="A Noida B2B team can launch a customer portal for onboarding, documents, tasks and support, then use real adoption data to prioritise the next release.",
        meta_title="App Development in Noida | Product & Business Apps — WeTakeFWD",
        meta_description="App development in Noida for startups and B2B teams, covering product discovery, UX, mobile and web apps, APIs, integrations and launch.",
        faq=[
            ("Can you work with an existing Noida engineering team?", "Yes. We can own a defined product component or collaborate on discovery, UX, architecture, implementation, testing and release planning."),
            ("Can you build an MVP?", "Yes. We define the smallest release that completes a valuable user journey and produces evidence for the next product decision, rather than treating an MVP as an unfinished full product."),
            ("Can the app include AI features?", "Yes, when AI supports a defined user outcome. We scope approved data, evaluation, limitations and human review alongside the feature."),
        ],
    ),
]

SEO_PAGES.extend(APP_DEVELOPMENT_CITY_PAGES)

SEO_PAGES.extend(NESTED_CITY_SERVICE_PAGES)
CITY_SERVICE_DETAIL_PAGES = [
    page for page in APP_DEVELOPMENT_CITY_PAGES
    if page["location"] in {"Etah", "Agra", "Aligarh", "Mathura"}
] + NESTED_CITY_SERVICE_PAGES

for page in CITY_SERVICE_DETAIL_PAGES:
    city_peers = [
        candidate["path"] for candidate in CITY_SERVICE_DETAIL_PAGES
        if candidate["location"] == page["location"] and candidate["path"] != page["path"]
    ]
    if page["location"] == "Etah":
        page["related_paths"] = [page["parent_path"], "/digital-growth-automation-etah", *city_peers[:1]]
    else:
        page["related_paths"] = [page["parent_path"], *city_peers[:2]]

AI_LOCATION_PAGES = [
    dict(slug="ai-agency-delhi", path="/ai-agency-delhi", location="Delhi", primary_keyword="AI Agency in Delhi", title="AI Agency in Delhi", short_title="Delhi AI solutions", category="DELHI / AI SOLUTIONS", summary="Practical AI agents, automation and custom applications for Delhi businesses that want measurable operational improvement.", intro="WeTakeFWD helps Delhi businesses move from AI ideas to controlled, useful systems. We begin with a specific workflow, the information it depends on and the decisions that must remain with people, then design the smallest reliable solution that can prove value.", detail="Projects can combine AI agents, knowledge assistants, document processing, CRM automation and custom software. Every scope includes clear permissions, testing, human escalation and a plan for what happens after launch—not just a demonstration.", includes=["AI opportunity and workflow discovery", "AI agents and knowledge assistants", "Business automation and integrations", "Evaluation, guardrails and human review"], use_case="A Delhi service company can use an AI assistant to classify enquiries, find approved service information, prepare a response and ask a team member to approve it before anything is sent.", meta_title="AI Agency in Delhi | Agents & Automation — WeTakeFWD", meta_description="AI agency serving Delhi businesses with AI agents, workflow automation, knowledge assistants and custom AI applications built with human oversight.", faq=[("What should I look for in the best AI agency in Delhi?", "Look for clear problem definition, evidence-based scoping, secure data handling, evaluation, human controls and realistic ownership after launch—not broad claims or a model demo alone."), ("Does WeTakeFWD work with businesses throughout Delhi?", "Yes. We can deliver remotely and shape the solution around your team, systems and service area. Any on-site requirement is agreed during discovery.")]),
    dict(slug="ai-automation-company-delhi", path="/ai-automation-company-delhi", location="Delhi", primary_keyword="AI Automation Services in Delhi", title="AI Automation Services in Delhi", short_title="Delhi AI automation", category="DELHI / AI AUTOMATION", summary="Connect enquiries, documents, CRM updates and repetitive team workflows with controlled AI automation.", intro="AI automation is most valuable when it removes repeated handling without hiding important decisions. We map the trigger, data, owner, exceptions and approval points first, then connect the systems needed to move the process forward reliably.", detail="For Delhi businesses, this can include website and WhatsApp enquiries, email classification, document extraction, proposal drafting, CRM updates and operational reminders. Sensitive or unusual cases stay visible to the responsible person.", includes=["Workflow mapping and automation design", "Email, WhatsApp and CRM connections", "AI classification, extraction and drafting", "Approvals, monitoring and exception handling"], use_case="A Delhi sales team can capture an enquiry, classify the requested service, create a CRM record, prepare an acknowledgement and alert the right owner while uncertain requests wait for review.", meta_title="AI Automation Services in Delhi | WeTakeFWD", meta_description="AI automation services for Delhi businesses, connecting enquiries, documents, CRM updates and approvals into reliable workflows with people in control.", faq=[("What process should a Delhi business automate first?", "Start with a frequent, predictable workflow where delays or repeated data handling have a measurable cost and exceptions can be reviewed safely."), ("Will AI automation replace our employees?", "Our goal is to remove avoidable administration and improve consistency. People retain responsibility for judgement, relationships and high-impact decisions."), ("Can you provide AI automation services near our Delhi business?", "Yes. WeTakeFWD serves Delhi and Delhi NCR remotely and can agree on-site requirements during discovery. The first step is a focused review of one workflow and its systems, information, owner and exceptions.")]),
    dict(slug="ai-development-company-delhi", path="/ai-development-company-delhi", location="Delhi", primary_keyword="Custom AI Development in Delhi", title="Custom AI Development in Delhi", short_title="Delhi AI development", category="DELHI / AI DEVELOPMENT", summary="Design and build custom AI applications around your data, users and real business workflows.", intro="Custom AI development should begin with a product outcome rather than a model choice. We define the users, approved knowledge, actions, risks and success measures before selecting the architecture and building a focused first release.", detail="The solution may use established language or vision models, retrieval, application logic, APIs and conventional software. We test routine and difficult cases, document limitations and plan monitoring so the system remains useful as information changes.", includes=["AI product discovery and prototyping", "Retrieval and approved knowledge systems", "Model, API and software integration", "Testing, deployment and improvement"], use_case="A Delhi operations team can build an internal application that searches approved procedures, cites its sources, drafts the next action and records staff feedback for evaluation.", meta_title="Custom AI Development in Delhi | Apps, Agents & RAG", meta_description="Custom AI development in Delhi for focused AI applications, agents, RAG knowledge systems and integrations with evaluation and human oversight.", faq=[("What custom AI solutions can you build in Delhi?", "Projects can include AI applications, knowledge assistants, document workflows, agent systems and AI features inside existing software, based on a defined business outcome."), ("Do you train AI models from scratch?", "Usually not. Most business products are faster and safer with established models, approved data, retrieval, application logic and careful evaluation."), ("Can you integrate AI into existing software?", "Often yes, when the existing product offers suitable APIs, data access and security controls. We assess those dependencies before confirming the scope.")]),
    dict(slug="ai-agency-delhi-ncr", path="/ai-agency-delhi-ncr", location="Delhi NCR", primary_keyword="AI Agency in Delhi NCR", title="AI Agency in Delhi NCR", short_title="Delhi NCR AI systems", category="DELHI NCR / AI SOLUTIONS", summary="AI automation and application development for organisations operating across Delhi, Noida, Gurgaon and the wider NCR.", intro="Teams across Delhi NCR often work through several offices, tools and handoffs. WeTakeFWD designs AI systems that create a consistent operating flow while preserving location, role and approval differences where they genuinely matter.", detail="A regional implementation can share one knowledge layer, evaluation approach and monitoring standard while routing work by team, location or service. We phase delivery so one useful workflow proves the design before wider rollout.", includes=["Multi-team AI opportunity mapping", "Shared knowledge and agent systems", "Location-aware workflow automation", "Phased rollout, governance and monitoring"], use_case="An NCR-wide service group can use one enquiry system to classify requests and retrieve approved answers while routing each opportunity to the correct location and responsible team.", meta_title="AI Agency in Delhi NCR | Practical AI Systems — WeTakeFWD", meta_description="AI agency serving Delhi NCR with agents, automation, knowledge systems and custom AI development for teams across Delhi, Noida and Gurgaon.", faq=[("Can one AI system support multiple NCR locations?", "Yes. Shared components can be combined with location-specific permissions, routing, information and escalation rules."), ("Do you start with an organisation-wide rollout?", "Usually no. We prefer a contained workflow with clear evidence, then expand after users and owners validate the result.")]),
    dict(slug="ai-agency-noida", path="/ai-agency-noida", location="Noida", primary_keyword="AI Agency in Noida", title="AI Agency in Noida", short_title="Noida AI solutions", category="NOIDA / AI SOLUTIONS", summary="AI agents, automation and custom software for Noida technology, service and operations teams.", intro="Noida companies often have strong software foundations but fragmented operational work around them. We help identify where AI can improve an existing product or workflow, then connect it with the required data, APIs and human review.", detail="The engagement can cover an internal knowledge assistant, customer-support agent, document workflow, sales automation or AI feature inside an existing platform. Evaluation and operational ownership are designed alongside the build.", includes=["AI product and workflow discovery", "Agent and assistant development", "API, CRM and product integrations", "Evaluation, observability and support"], use_case="A Noida B2B software company can add an approved-knowledge assistant to its support workflow, suggest answers with citations and send low-confidence cases to a specialist.", meta_title="AI Agency in Noida | Agents & Automation — WeTakeFWD", meta_description="AI agency serving Noida businesses with AI agents, product integrations, workflow automation and custom applications designed for dependable use.", faq=[("Can you add AI to an existing Noida software product?", "Yes, subject to the product architecture, data access and security requirements. We first define the user outcome and how quality will be measured."), ("Can you work with our internal engineering team?", "Yes. We can own a defined component or collaborate on architecture, integration, evaluation and release planning.")]),
    dict(
        slug="ai-agency-gurgaon", path="/ai-agency-gurgaon", location="Gurugram",
        primary_keyword="AI Automation Services in Gurgaon", title="AI Automation Services in Gurgaon", short_title="Gurgaon AI solutions",
        category="GURGAON / AI SOLUTIONS",
        summary="AI automation for Gurgaon businesses: route enquiries, search internal knowledge or process documents without losing human oversight.",
        intro="Start with one workflow your Gurugram team handles every day. If enquiries arrive in email, on your website and in WhatsApp, we can bring them into a shared queue, route them to the right person and leave unusual requests for review.",
        detail="We work with the tools your team already uses where they support a reliable integration. Routing by a known field usually needs rules, not AI. AI can help when someone needs to read free-text requests, extract fields from documents or draft an answer from approved material.",
        includes=["Enquiry routing and CRM handoffs", "Internal knowledge and support assistants", "Document processing and approval workflows", "Testing, human escalation and handover"],
        use_case="For example, a Gurgaon consultancy can route quote requests by service line, send unclear requests to a named reviewer and compare first-response time and missed assignments against the old inbox process. No quote is sent automatically in the first pilot.",
        meta_title="AI Automation Services in Gurgaon (Gurugram) | WeTakeFWD",
        meta_description="Connect WhatsApp enquiries to your CRM in Gurugram. Test custom AI workflows for duplicate quotes, missed leads and handover before choosing a provider.",
        faq=[
            ("Can you connect our existing CRM and help desk?", "Often, if the tools provide suitable access. We check native integrations first and agree who owns the queue and what happens when a connection fails."),
            ("How do you scope and price a first AI pilot?", "Bring one anonymised example, monthly volume and the tools you use. We define the work, review steps and success criteria, then separate one-time setup from monthly usage and support."),
            ("Do you work with Gurgaon businesses remotely?", "Yes. We can deliver remotely for teams in Gurugram and agree on any on-site requirement during discovery."),
        ],
        buyer_brief={
            "heading": "What a first AI pilot should prove",
            "tracking": "gurgaon-ai-pilot",
            "cta": "Discuss one workflow",
            "items": [
                ("Pick one bottleneck", "Bring one anonymised request or document, the current handling time and who owns it. Keep the first pilot to one queue or team."),
                ("Agree on a fallback", "Test normal, incomplete and duplicate requests. Decide who handles uncertain cases and when the system should stop and ask for help."),
                ("Measure before expanding", "Compare time to first response, routing accuracy or rework with your baseline. Expand only if the improvement holds after staff review."),
            ],
            "links": [
                ("Compare AI automation costs in India", "https://insights.wetakefwd.online/article/ai-automation-cost-india-2027-pricing-roi-guide"),
                ("Plan a pilot with the free worksheet", "/tools/automation-pilot-worksheet"),
                ("See how WhatsApp and CRM enquiry routing works", "/services/whatsapp-crm-automation"),
            ],
        },
        related_paths=["/ai-agency-delhi-ncr", "/ai-automation-services-india", "/custom-software-development"],
    ),
]

SEO_PAGES.extend(AI_LOCATION_PAGES)

CLINIC_AUTOMATION_PAGE = dict(
    slug="ai-automation-for-clinics-delhi-ncr", path="/ai-automation-for-clinics-delhi-ncr",
    location="Delhi NCR", primary_keyword="AI Automation for Clinics in Delhi NCR",
    title="AI Automation for Clinics in Delhi NCR", short_title="clinic AI automation",
    category="HEALTHCARE / DELHI NCR", offer="Free 20-minute AI Automation Audit",
    summary="Find one practical way to reduce repetitive enquiry, appointment and follow-up work while keeping clinic staff in control.",
    intro="Clinics and diagnostic centres often manage appointment questions, reminders, reports and follow-ups across calls, WhatsApp and reception desks. WeTakeFWD's free 20-minute AI Automation Audit maps one high-friction workflow and identifies a sensible first improvement without forcing a large technology project.",
    detail="The audit focuses on operations rather than clinical decisions. We review how a request arrives, who handles it, where information is repeated, what requires consent and when a person must step in. You receive a concise first-step recommendation covering the workflow, possible tools, safeguards and what would need to be verified before implementation.",
    includes=["20-minute workflow discovery call", "One prioritised automation opportunity", "Suggested human checkpoints and safeguards", "A concise recommended first step"],
    use_case="A clinic receiving appointment requests through WhatsApp can acknowledge the request, collect non-clinical booking details and alert reception, while changes, sensitive questions and exceptions remain with authorised staff.",
    meta_title="AI Automation for Clinics in Delhi NCR | Free Audit",
    meta_description="Book a free 20-minute AI automation audit for clinics and diagnostic centres in Delhi NCR. Identify a practical first workflow with human oversight.",
    faq=[
        ("What happens during the free clinic automation audit?", "We map one repeated administrative workflow, identify the main delay or duplication and discuss a practical first improvement. It is a discovery conversation, not a medical or compliance assessment."),
        ("Will AI communicate medical advice to patients?", "That is not the purpose of this offer. We focus on administrative workflows such as enquiry handling, appointment coordination, reminders and routing, with clear human control and appropriate professional review."),
        ("Do we need to replace our existing software?", "Not necessarily. We first review the tools and channels already in use. Any integration, privacy, consent or security dependency must be confirmed before implementation."),
    ],
)
SEO_PAGES.append(CLINIC_AUTOMATION_PAGE)

US_BUSINESS_AUTOMATION_PAGE = dict(
    slug="business-automation-services-usa", path="/business-automation-services-usa",
    location="United States", area_type="Country",
    primary_keyword="Business Automation Services USA",
    title="Business Automation Services for US Businesses",
    short_title="US workflow automation", category="UNITED STATES / BUSINESS AUTOMATION",
    summary="Remote business automation services for US small and midsize teams that want faster lead response, cleaner handoffs and less repetitive administration.",
    intro="Many US service businesses lose time between a new enquiry and the next useful action. Information is copied between forms, inboxes, spreadsheets, calendars and CRMs; follow-up depends on memory; reporting arrives late. WeTakeFWD maps one workflow, connects the tools already in use and keeps exceptions visible to the person responsible for the outcome.",
    detail="Projects are delivered remotely from India for businesses in the United States. We do not claim a US office or US-based legal entity. Before implementation, we confirm working hours, data access, vendor terms, security responsibilities and any industry or state-specific requirements that the client must have reviewed by qualified advisers. The first release is deliberately narrow so its effect can be measured before expansion.",
    includes=[
        "Workflow audit and automation opportunity map",
        "Lead intake, CRM and follow-up automation",
        "Email, document, calendar and reporting workflows",
        "AI-assisted classification, extraction and drafting",
        "Approvals, exception handling, monitoring and handover",
    ],
    outcomes=[
        ("Respond while intent is fresh", "Capture enquiries, collect the missing context, create the right record and notify an owner without waiting for manual copying."),
        ("Make ownership visible", "Assign follow-up, reminders and exceptions to a named person so work does not disappear between inboxes and tools."),
        ("Reduce repeat administration", "Move approved information between systems, prepare routine drafts and surface only the cases that need judgement."),
        ("Measure the change", "Compare response time, work completed, corrections and conversion before and after the workflow launches."),
    ],
    process=[
        ("Map one costly workflow", "Document the trigger, systems, information, owner, exceptions and current baseline before selecting technology."),
        ("Design the controlled flow", "Define what runs automatically, what AI may assist with and where approval or escalation is mandatory."),
        ("Build and test with real cases", "Connect the required tools, test normal and difficult inputs and verify permissions, logs and failure handling."),
        ("Launch, measure and hand over", "Release the smallest useful version, compare outcomes with the baseline and document how the team can operate it."),
    ],
    process_heading="From workflow audit to measurable automation.",
    process_intro="Automation should improve a business result, not merely connect more software. Each phase keeps ownership and evidence visible.",
    cost_heading="What affects business automation cost?",
    cost_intro="Pricing depends on the workflow and risk—not a generic package. A focused first implementation is easier to test, operate and improve.",
    cost_factors=[
        "Number and quality of system integrations",
        "Workflow volume, branches and exception rate",
        "AI usage, approved knowledge and evaluation needs",
        "Authentication, permissions, logging and security requirements",
        "Documentation, training, monitoring and ongoing support",
    ],
    fit_heading="When is workflow automation a strong fit?",
    fit_intro="The best candidates are repetitive enough to matter, clear enough to test and owned by someone who can handle exceptions.",
    fit_for=[
        "The same task happens every day or every week",
        "Information is repeatedly copied between reliable systems",
        "Delays, missed follow-up or corrections have a measurable cost",
        "A person owns the workflow and can review exceptions",
        "The business can compare a before-and-after baseline",
    ],
    use_case="A US professional-services firm receives a website enquiry. The workflow validates the fields, creates or updates the CRM contact, classifies the requested service, prepares an acknowledgement from approved information and assigns the opportunity. Low-confidence or sensitive requests wait for a person instead of receiving an automated answer.",
    supporting_links=[
        ("Which business processes should you automate first?", "/guides/business-processes-to-automate-first"),
        ("Explore 30 AI use cases by department", "/guides/ai-use-cases-by-department"),
        ("Assess your workflow's automation readiness", "/tools/ai-workflow-readiness-assessment"),
    ],
    meta_title="Business Automation Services USA | Workflow Automation",
    meta_description="Business automation services for US small and midsize teams. Improve lead response, CRM follow-up, documents and reporting with human oversight.",
    faq=[
        ("What business processes can a US small business automate?", "Common starting points include lead intake, CRM updates, appointment reminders, onboarding tasks, document extraction, invoice follow-up, internal notifications and recurring reports. The first process should be frequent, measurable and easy for an owner to review."),
        ("What is the difference between workflow automation and AI automation?", "Workflow automation moves information or triggers actions using defined rules. AI automation can also classify, extract, retrieve, summarize or draft when inputs vary. A dependable system may use both, with human review where judgement matters."),
        ("Can WeTakeFWD work with US businesses remotely?", "Yes. We can deliver discovery, implementation, testing, documentation and support remotely from India. We do not claim a US office. Working hours, communication, access and client-side legal or compliance responsibilities are agreed before the project starts."),
        ("Which tools can you connect?", "Depending on available APIs and permissions, a workflow may connect websites, email, calendars, forms, spreadsheets, CRMs, help desks, document stores, databases and approved AI services. Compatibility is verified during discovery."),
        ("How long does business automation take to implement?", "A narrow workflow may be delivered in a few weeks when the process and systems are clear. Multi-team, high-risk or heavily integrated work takes longer because access, testing, security, exception handling and change management must be designed properly."),
        ("How much do business automation services cost?", "Cost depends on integrations, workflow branches, volume, AI usage, security, documentation and support. We scope one measurable workflow first instead of publishing a price that ignores those differences."),
        ("Will automation replace our employees?", "The objective is to reduce avoidable handling and missed steps. People remain responsible for relationships, exceptions, approvals and decisions with financial, legal, safety or reputational consequences."),
    ],
    related_paths=["/business-automation-services", "/ai-automation-services-india", "/custom-software-development"],
    show_in_directory=True,
)
SEO_PAGES.append(US_BUSINESS_AUTOMATION_PAGE)

# Keep unsupported city and agency URLs accessible to visitors with direct
# links, but do not use them as the site's indexable SEO strategy.
for _local_page in [*LOCATION_MARKETING_PAGES, *CITY_SERVICE_PAGES, *APP_DEVELOPMENT_CITY_PAGES, *NESTED_CITY_SERVICE_PAGES, *AI_LOCATION_PAGES, CLINIC_AUTOMATION_PAGE]:
    _local_page["noindex"] = True

# These Etah pages are supported by real, published project evidence. Each is
# linked to the most relevant case study rather than relying on generic local
# claims. Other city variants remain noindex until equivalent evidence exists.
LOCAL_PROOF_CASES = {
    "/digital-growth-automation-etah": ["dhumari-public-school-app", "dr-lokman-das-public-school-website", "ss-cafe-food-delivery-app"],
    "/app-development/etah": ["dhumari-public-school-app", "ss-cafe-food-delivery-app"],
    "/website-development/etah": ["dr-lokman-das-public-school-website"],
    "/software-development/etah": ["dhumari-public-school-app"],
    "/ecommerce-development/etah": ["ss-cafe-food-delivery-app"],
    "/school-website-development/etah": ["dr-lokman-das-public-school-website", "dhumari-public-school-app"],
}
for _local_page in SEO_PAGES:
    if _local_page.get("path") in LOCAL_PROOF_CASES:
        _local_page["noindex"] = False
        # Keep focused search landing pages out of the public service directory.
        # They remain crawlable through the XML sitemap and available by direct URL.
        _local_page["show_in_directory"] = False
        _local_page["featured_case_slugs"] = LOCAL_PROOF_CASES[_local_page["path"]]

# These are services WeTakeFWD offers across Etah district. They are indexable
# service-area pages, but deliberately do not borrow unrelated project case
# studies as evidence of advertising or SEO performance.
ETAH_SERVICE_AREA_PATHS = {
    "/ai-automation/etah", "/seo-services/etah", "/google-ads/etah", "/meta-ads/etah", "/social-media-marketing/etah",
}
for _local_page in SEO_PAGES:
    if _local_page.get("path") in ETAH_SERVICE_AREA_PATHS:
        _local_page["noindex"] = False
        _local_page["show_in_directory"] = False

_etah_hub = next(page for page in CITY_SERVICE_PAGES if page["path"] == "/digital-growth-automation-etah")
_etah_hub["local_service_links"] = [
    next(page for page in SEO_PAGES if page["path"] == path)
    for path in (
        "/website-development/etah", "/app-development/etah", "/software-development/etah",
        "/ecommerce-development/etah", "/school-website-development/etah", "/ai-automation/etah", "/seo-services/etah",
        "/google-ads/etah", "/meta-ads/etah", "/social-media-marketing/etah",
    )
]

# Etah is the first focused local AI market. Keep this page genuinely useful
# and distinct rather than publishing the same city-swapped copy everywhere.
_etah_ai = next(page for page in SEO_PAGES if page["path"] == "/ai-automation/etah")
_etah_ai.update(
    primary_keyword="AI Automation Services in Etah",
    title="AI Automation Services in Etah",
    short_title="Etah AI automation",
    category="ETAH / AI AUTOMATION",
    summary="Practical AI automation services in Etah for enquiries, follow-up, documents and everyday operational work—with people responsible for every important decision.",
    intro="Etah schools, shops, restaurants, clinics and service teams often coordinate work through calls, WhatsApp, paper registers and spreadsheets. AI automation can help when one repeated step is slowing the team down: sorting enquiries, preparing follow-ups, extracting information or making an overdue task visible. We begin with that workflow rather than selling a large AI platform.",
    detail="We map how the work arrives, which information is approved, what the system may prepare or update, when a person must review it and how success will be measured. Delivery can be remote across Etah district, including Etah city, Jalesar, Aliganj and Awagarh. WeTakeFWD does not claim a physical Etah office; any on-site requirement is agreed accurately before work begins.",
    includes=[
        "One-workflow AI automation audit",
        "WhatsApp, website, inbox and CRM connections",
        "AI classification, extraction and first-draft assistance",
        "Human approvals, exception handling and measurement",
    ],
    use_case="An Etah school can route admission enquiries, collect missing non-sensitive details and prepare a reply for staff review. A local restaurant can organise order or event enquiries and alert the responsible person. A service business can turn website and WhatsApp enquiries into an owned follow-up list without hiding unusual requests from the team.",
    meta_title="AI Automation Services in Etah | WeTakeFWD",
    meta_description="AI automation services in Etah for enquiries, WhatsApp follow-up, documents and operations. Start with one measurable workflow and human oversight.",
    faq=[
        ("What can an Etah business automate with AI?", "Useful starting points include enquiry classification, approved reply drafts, follow-up reminders, document data extraction, internal knowledge search and weekly reporting. The right first workflow depends on volume, data quality, risk and who owns the result."),
        ("Can AI automation work with WhatsApp and our existing website?", "Often yes. We first confirm the available APIs, consent, data access and the current follow-up process. The workflow should improve ownership and response speed without sending uncertain or sensitive messages automatically."),
        ("How much does AI automation cost in Etah?", "Cost depends on the workflow, integrations, usage, security and support required. We recommend a narrow measurable pilot before any larger investment rather than quoting one generic package for every business."),
        ("Does WeTakeFWD have an office in Etah?", "We support organisations across Etah district remotely and can agree suitable on-site requirements when needed. We do not claim a physical Etah office unless one is established and verified."),
        ("Will AI replace our staff?", "The purpose is to reduce repetitive handling and missed follow-up. Staff remain responsible for customer relationships, exceptions and decisions that require judgement."),
    ],
    related_paths=["/business-automation-services", "/digital-growth-automation-etah", "/ai-automation-services-india"],
)


def _short_meta(text, limit=158):
    """Keep search snippets concise without cutting a word in half."""
    if len(text) <= limit:
        return text
    return text[:limit].rsplit(" ", 1)[0].rstrip(" ,;:-") + "."


for _service in SERVICES:
    _service["meta_description"] = _short_meta(_service.get("meta_description") or
        f"{_service['summary']} Explore WeTakeFWD's practical approach for businesses in India."
    )

LOCAL_DESCRIPTIONS = {
    "/ai-automation/etah": "AI automation services in Etah for enquiries, WhatsApp follow-up, documents and operations. Start with one measurable workflow and human oversight.",
    "/school-website-development/etah": "Mobile-friendly school websites in Etah for admissions, notices and parent enquiries. See our work for Dr. Lokman Das Public School.",
    "/ecommerce-development/etah": "Plan an online store in Etah with a product catalogue, cart and delivery checkout. Explore SS Cafe’s ordering app for a local example.",
    "/seo-services/etah": "SEO services in Etah for stronger local visibility, useful service pages, Google Business Profile guidance and measurable enquiries.",
    "/google-ads/etah": "Google Ads management in Etah with focused search campaigns, relevant landing pages, conversion tracking and lead-quality reviews.",
    "/meta-ads/etah": "Meta Ads management in Etah for Facebook and Instagram campaigns, useful creative, lead tracking and dependable follow-up.",
    "/social-media-marketing/etah": "Social media marketing in Etah with useful content planning, creative production, publishing workflows and clearer enquiry paths.",
}
for _page in SEO_PAGES:
    _page["meta_description"] = LOCAL_DESCRIPTIONS.get(_page["path"], _short_meta(_page["meta_description"]))

# Decision-stage copy for the core service pages. Keep examples distinct from client results.
CORE_BUYER_BRIEFS = {
    "/ai-automation-services-india": {
        "meta_description": "AI automation services in India for enquiries, documents and follow-up. See what a one-workflow pilot costs to build and run, and how to plan handover.",
        "heading": "What an automation pilot should prove",
        "items": [
            ("Start with one handoff", "Bring a repeated task, such as assigning incoming enquiries or checking data copied from documents. We map the trigger, systems involved, exceptions and the person who owns the result."),
            ("Choose a measure before building", "Compare the new workflow with the current one using a measure that matters: response time, manual touches or corrections. Decide what success looks like before automating more."),
            ("Test failures as well as happy paths", "Review missed records, duplicate inputs and uncertain answers. Agree which actions need approval, what gets logged and how a person continues if the workflow stops."),
            ("Plan the handover before launch", "Agree who owns the connected accounts, who gets failure alerts and who can pause the workflow. Write down how your team handles exceptions manually and what ongoing support covers."),
        ],
        "links": [
            ("Download the one-workflow pilot worksheet", "/guides/business-processes-to-automate-first#pilot-worksheet"),
            ("Estimate the value of one workflow", "/tools/automation-opportunity-calculator"),
            ("Explore WhatsApp and CRM automation", "/services/whatsapp-crm-automation"),
        ],
        "cta": "Map your first workflow",
        "tracking": "ai-automation-buyer-page",
        "cost_heading": "What does a one-workflow automation cost?",
        "cost_intro": "Compare one-time implementation with the monthly cost of running the workflow. For example, routing website enquiries to a CRM has a different scope from also classifying free-text replies and sending WhatsApp follow-ups.",
        "cost_factors": [
            "Build: map the workflow, connect the form and CRM, test repeat enquiries and route failures to a person.",
            "Run: estimate hosting, subscriptions and any per-message or AI usage at your normal volume and during a busy month.",
            "Maintain: agree who handles failures, changes and training, and what is included instead of billed separately.",
            "Keep the pilot small: if a simple rule can assign the enquiry reliably, skip AI and add it only where it solves a problem.",
        ],
        "extra_faq": [
            ("What should I share to get an automation estimate?", "Bring one repeated task, the tools it touches, roughly how often it runs and any approval it needs. A short description or a redacted example is enough to start. Do not send customer records or login details."),
        ],
    },
    "/website-redesign": {
        "meta_description": "Website redesign services in India. Plan what to keep, test old links and mobile enquiries, and see the Woodland Affairs before-and-after.",
        "heading": "Decide what to keep before you redesign",
        "items": [
            ("Name the three pages you cannot afford to break", "Start with pages past customers bookmark or discover in search. Bring your current URL, one mobile task customers struggle to finish and any pages already generating enquiries."),
            ("Choose a refresh, a redesign or a rebuild", "Refresh the copy or layout if your current site is easy to maintain. Redesign key visitor journeys when people cannot find the right information. Consider a rebuild only when the platform gets in the way."),
            ("Prove the mobile journey before switching", "Run a path from a service page to a test enquiry on a phone. Check the receipt and where it lands. If addresses must change, test the old links against their new, relevant pages."),
            ("Compare enquiries after launch, not just visits", "Note the pages and enquiry channels that worked before launch. After switching, recheck old links, indexing and confirmed enquiries using comparable periods. Search positions can still change."),
        ],
        "links": [
            ("Compare the Woodland Affairs homepage and outlet pages before and after", "/work/woodland-affairs-website-redesign"),
            ("See how to route website enquiries into a CRM", "/guides/website-whatsapp-enquiry-to-crm"),
        ],
        "cta": "Review your current website",
        "tracking": "website-redesign-buyer-page",
        "extra_faq": [
            ("What affects the cost of a website redesign?", "The estimate depends on which pages need rewriting or redesigning, whether the platform changes, how many URLs move and which forms or integrations need retesting. Bring the current URL and the pages that matter most to scope the work."),
        ],
    },
    "/web-development": {
        "meta_description": "Get a mobile-friendly website or redesign with a clear enquiry path. Explore WeTakeFWD’s real projects, launch checks and handover approach.",
        "heading": "What to check before your website goes live",
        "items": [
            ("Design around the visitor’s next step", "Decide what a customer needs to find, believe or do on each key page. For an enquiry-led site, give visitors a clear route from the service page to the form or contact channel."),
            ("Keep useful old URLs working", "For a redesign, map important pages before launch. Keep relevant addresses where possible and redirect pages that genuinely move to the closest matching replacement."),
            ("Test a real mobile journey", "Check navigation, readable content and form completion on small screens. Agree how successful enquiries are counted and who receives them before launch."),
            ("Plan for updates after launch", "Decide who edits content, what the team can manage without a developer, and which changes or support need separate scope."),
        ],
        "links": [
            ("See the Woodland Affairs website redesign", "/work/woodland-affairs-website-redesign"),
            ("See the Dr. Lokman Das Public School website", "/work/dr-lokman-das-public-school-website"),
            ("Redesign an existing website and plan which URLs to keep", "/website-redesign"),
        ],
        "cta": "Discuss your website or redesign",
        "tracking": "website-development-buyer-page",
    },
    "/custom-software-development": {
        "meta_description": "Custom software development for portals, dashboards and workflows. Define the first release, integrations, data handover and ongoing support.",
        "heading": "What to agree before a custom software build",
        "items": [
            ("Decide whether custom is necessary", "If a standard product handles the workflow well, configuration or an integration may be enough. A custom build makes sense when key rules, roles or handoffs cannot fit existing tools."),
            ("Define the first release", "List the users, tasks, must-have integrations and acceptance checks. Build around a workflow people can use, then decide which improvements belong in later releases."),
            ("Separate build and operating costs", "Clarify what the project estimate covers and what depends on hosting, third-party services, integrations or continued maintenance."),
            ("Agree data and handover early", "Before development, document who owns accounts and code, how data is exported, what handover materials are included and who handles ongoing support."),
        ],
        "links": [
            ("See the Dhumari Public School custom application", "/work/dhumari-public-school-app"),
            ("Explore custom CRM development", "/crm-development"),
        ],
        "cta": "Scope your first software release",
        "tracking": "custom-software-buyer-page",
    },
}

for _page in SEO_PAGES:
    _brief = CORE_BUYER_BRIEFS.get(_page["path"])
    if _brief:
        _page["buyer_brief"] = _brief
        _page["meta_description"] = _short_meta(_brief["meta_description"])
        for _key in ("cost_heading", "cost_intro", "cost_factors"):
            if _key in _brief:
                _page[_key] = _brief[_key]
        if "extra_faq" in _brief:
            _page["faq"] = [*_page["faq"], *_brief["extra_faq"]]

_automation_examples = {
    "agra": (
        "Tour enquiries", "Coordinate pickup changes for Agra tours without losing the original itinerary.",
        "A family arriving at Agra Cantt moves its pickup to a hotel. The guide has already received the railway station address. How does the driver know which message to trust?",
        "Group requests by booking reference. Extract the requested pickup point and time from the latest message, then show the previous itinerary alongside it. A dispatcher confirms the change and requests acknowledgement from the driver.",
        ["Separate arrival time from pickup time", "Keep a version history for each itinerary", "Flag changes that the driver has yet to confirm"],
        "Change the pickup twice, then replay the first message. The driver should see only the last approved address. Measure how many trips still need a clarification call.",
        "Can the system promise entry times?", "No. A guide should check current availability and ticket conditions before confirming a visit."),
    "aligarh": (
        "Hardware orders", "Turn dealer messages into draft hardware orders with explicit checks for model, finish and pack size.",
        "An Aligarh lock supplier receives a voice note asking for another dozen of the same model, this time in brass. The last invoice lists two models. Which one should the warehouse pick?",
        "Use a transcript to find possible catalogue matches. Show the dealer the two item codes and request confirmation. Convert dozens to pieces only after identifying the unit, then check stock against the approved item.",
        ["Match dealer descriptions to catalogue codes", "Separate material from surface finish", "Hold incomplete orders for sales review"],
        "Ask for two dozen locks and then change only the finish. The draft should retain 24 pieces, invalidate the old price and require a fresh stock check. Track corrections before dispatch.",
        "What if dealers use their own product names?", "Keep a reviewed list of aliases per dealer. A new nickname should trigger a question before it becomes a permanent match."),
    "noida": (
        "Software support", "Route software support requests across shifts while protecting customer account boundaries.",
        "A Noida support team receives several reports of a failed export during a shift change. One customer includes a billing question. The next shift needs incident details without seeing unrelated account information.",
        "Group tickets by error signature and release version. Summarise shared symptoms in the incident record. Keep the billing request in its original restricted queue and require a support lead to approve customer updates.",
        ["Remove account identifiers from incident summaries", "Suggest relevant troubleshooting guides", "Assign unresolved tickets to the next shift"],
        "Replay two fictional tickets from different customers with the same error. Verify that both link to the incident and neither reply mentions the other customer. Measure reassignment time and reopened tickets together.",
        "Can AI close duplicate tickets?", "Start with suggested links only. A shared symptom can have different causes, so confirm resolution for each customer before closing a ticket."),
}
for _item in SEO_PAGES:
    _city = _item["path"].split("/")[-1]
    if _city in _automation_examples and _item["path"] == "/ai-automation/" + _city:
        _topic, _summary, _intro, _detail, _includes, _test, _question, _answer = _automation_examples[_city]
        _item.update(noindex=False, show_in_directory=False, summary=_summary, intro=_intro, detail=_detail,
                     includes=_includes, use_case="Illustrative test. " + _test, faq=[(_question, _answer)],
                     meta_title=f"{_item['title']} for {_topic} | WeTakeFWD", meta_description=_summary,
                     related_paths=["/business-automation-services", "/ai-automation-services-india", "/services/whatsapp-crm-automation"])

SEO_PAGES.extend([
    dict(slug="ai-automation-mathura", path="/ai-automation/mathura", location="Mathura",
         primary_keyword="AI Automation in Mathura", title="AI Automation in Mathura",
         short_title="Mathura booking enquiries", category="HOSPITALITY / MATHURA", show_in_directory=False,
         meta_title="AI Automation in Mathura for Hotel Bookings | WeTakeFWD",
         meta_description="Organise WhatsApp booking enquiries for Mathura and Vrindavan stays. Capture dates, flag missing details and keep availability checks with reception.",
         summary="Give your front desk a clear list of dates, room requests and open questions from WhatsApp and website enquiries.",
         intro="A family asks for two rooms near Vrindavan and a pickup from Mathura Junction. Then someone changes the arrival date in a second message. We design a booking enquiry queue that keeps the original request and flags the change for reception.",
         detail="AI can extract tentative dates and guest counts from Hindi or English messages. A booking calendar or receptionist must confirm inventory. If a guest says ‘next Friday’ or leaves the departure date open, the draft asks for exact dates before anyone offers a rate.",
         includes=["Group messages under a single enquiry reference", "Separate room nights from pickup times", "Draft a reply in the guest’s language for staff approval", "Flag unanswered enquiries at shift change"],
         use_case="Illustrative test for a Mathura hotel. Send a fictional two-night request, change it to three nights and cancel the pickup. Reception should see one open request, the revised stay and no transport task. Check that no confirmation went out before approval.",
         faq=[("Can we start with a shared spreadsheet?", "Yes. Give each request an owner, arrival and departure dates, room count, status and next action. Keep the booking register as the source for availability."),
              ("How can we measure a hotel enquiry pilot?", "Compare the time from the first message to a complete request across similar shifts. Count date corrections and duplicate reservations separately."),
              ("Do you need guest identity documents?", "No. Use fictional enquiries to design the first test. Leave identity documents and payment details out of the enquiry queue.")],
         supporting_links=[("Plan a WhatsApp enquiry workflow", "/guides/website-whatsapp-enquiry-to-crm")],
         related_paths=["/services/whatsapp-crm-automation", "/ai-chatbot-development", "/ai-automation-services-india"]),
    dict(slug="ai-automation-ghaziabad", path="/ai-automation/ghaziabad", location="Ghaziabad",
         primary_keyword="AI Automation in Ghaziabad", title="AI Automation in Ghaziabad",
         short_title="Ghaziabad supplier quotes", category="SUPPLIERS / GHAZIABAD", show_in_directory=False,
         meta_title="AI Automation in Ghaziabad for Supplier Quotes | WeTakeFWD",
         meta_description="Turn email and PDF quote requests into reviewable line items for Ghaziabad suppliers. Check units, track revisions and approve prices before sending.",
         summary="Prepare quote requests from emails and attachments for your sales desk, with checks for product codes, quantities and revisions.",
         intro="A buyer asks a Sahibabad supplier for 20 boxes of fasteners. The catalogue lists pieces, and a revised attachment changes the grade. A sales rep needs to spot both details before quoting. We build a review queue that puts each extracted line beside its source.",
         detail="Start with one product family. Match exact item codes against an approved catalogue and highlight uncertain matches. Keep the original unit, pack size and converted quantity in separate fields. Only apply a conversion when the catalogue confirms the pack size for that exact item.",
         includes=["Extract RFQ lines with references to the source page", "Compare revised quantities and specifications", "Route unknown items to purchasing", "Prepare a draft for pricing and dispatch approval"],
         use_case="Illustrative test for a Ghaziabad distributor. At 50 pieces per box, 20 boxes require 1,000 pieces. If the revised grade has no verified pack size, clear the conversion and hold the line. A reviewer should see the changed grade before any price is copied.",
         faq=[("Can we keep our existing ERP?", "Begin with a reviewable spreadsheet export. Test item codes, units and duplicate handling before enabling any ERP writes."),
              ("What should we bring to an RFQ review?", "Bring a redacted request, its revision, a few matching catalogue rows and the final approved quote. Remove customer identifiers and confidential prices."),
              ("How do we test accuracy?", "Compare each line with a staff-approved answer. Track missing lines, wrong units and review time per quote. Treat an unchecked grade change as a reason to pause.")],
         supporting_links=[("Design a small pilot", "/tools/automation-pilot-worksheet")],
         related_paths=["/erp-development", "/business-automation-services", "/ai-automation-services-india"]),
])

SEO_PAGES.extend([
    dict(slug="business-automation-services-uk", path="/business-automation-services-uk",
         location="United Kingdom", area_type="Country", show_in_directory=False,
         primary_keyword="UK Business Automation Services", title="Business Automation Services for UK Teams",
         short_title="UK workflow automation", category="UNITED KINGDOM / PROPERTY MANAGEMENT",
         meta_title="UK Business Automation Services for Letting Teams | WeTakeFWD",
         meta_description="Turn maintenance emails into assigned repair tickets. See how UK letting teams can use AI to flag duplicates and keep urgent decisions with staff.",
         summary="We help UK letting teams turn a shared repairs inbox into a queue of jobs with named owners.",
         intro="When a tenant sends a photo after reporting a leak, the second email can look like a new repair. We connect your inbox and property records so staff can see the history before dispatching a contractor.",
         detail="We deliver remotely from India. Start with anonymised messages and agree who monitors urgent reports during UK hours. Keep your existing emergency contact route available even if the inbox integration fails.",
         includes=["Extract the property reference, flat number and reported issue",
                   "Suggest matching open repairs for staff review",
                   "Route urgent or unclear reports to the duty team immediately",
                   "Draft an update using the approved job status"],
         use_case="Illustrative test for a Manchester letting office. Send two reports from flat 4 and one from flat 5 at the same postcode. The reviewer should see a possible duplicate for flat 4 and a separate job for flat 5. No ticket should close automatically.",
         faq=[("How do we measure a repairs pilot?", "Compare time to assignment and duplicate call-outs per 100 reports. Review every missed urgent flag before widening the pilot."),
              ("Can the AI approve contractor spend?", "In this design only an authorised staff member can approve a quote. The system attaches the quote and records who reviewed it.")],
         related_paths=["/business-automation-services", "/ai-agent-development", "/custom-software-development"]),
    dict(slug="business-automation-services-australia", path="/business-automation-services-australia",
         location="Australia", area_type="Country", show_in_directory=False,
         primary_keyword="Business Automation Services Australia", title="Business Automation Services for Australian Trades",
         short_title="Australian workflow automation", category="AUSTRALIA / FIELD SERVICES",
         meta_title="Business Automation Services Australia | Trades | WeTakeFWD",
         meta_description="Route quote requests by suburb, postcode and crew availability. See an Australian trades workflow for scheduling site visits across time zones.",
         summary="We connect quote forms, job calendars and customer records for Australian field service teams.",
         intro="A quote request can sit in the wrong branch inbox for hours. We use the job address to find the crew that covers the site and let the dispatcher confirm travel time before offering a visit.",
         detail="Our team works remotely from India. Your dispatcher sets the service map and local business hours. AI can summarise free-text job notes while your rules determine coverage and who may confirm a booking.",
         includes=["Check suburb, state and postcode against the service map",
                   "Request missing site details before assigning a crew",
                   "Show appointment windows in the job location’s time zone",
                   "Return unassigned quotes to a dispatcher for review"],
         use_case="Illustrative test for a Sydney office managing Perth jobs. Enter a Perth visit for 9 am local time in January and repeat in July. Both confirmations should say 9 am Perth time. Check the Sydney calendar separately and reject any slot already booked.",
         faq=[("What happens outside the service area?", "The request stays unbooked. A dispatcher can decline it or approve an exception after checking travel costs."),
              ("How can we check whether automation pays off?", "Multiply monthly quotes by minutes saved per quote and divide by 60. At 120 quotes and five minutes saved, that is ten hours of capacity. Compare its value in AUD with software and review costs.")],
         related_paths=["/business-automation-services", "/custom-software-development", "/erp-development"]),
])
