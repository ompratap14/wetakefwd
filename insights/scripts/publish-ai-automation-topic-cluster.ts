import "dotenv/config";
import { PrismaPg } from "@prisma/adapter-pg";
import { PrismaClient, Prisma } from "../src/generated/prisma/client";

const databaseUrl = process.env.DIRECT_DATABASE_URL || process.env.DATABASE_URL;
if (!databaseUrl) throw new Error("Set DIRECT_DATABASE_URL or DATABASE_URL");
const db = new PrismaClient({ adapter: new PrismaPg({ connectionString: databaseUrl }) });

const text = (value: string, bold = false, href?: string) => ({
  type: "text", text: value,
  ...(bold || href ? { marks: [
    ...(bold ? [{ type: "bold" }] : []),
    ...(href ? [{ type: "link", attrs: { href, target: "_blank", rel: "noopener noreferrer" } }] : []),
  ] } : {}),
});
const p = (...content: ReturnType<typeof text>[]) => ({ type: "paragraph", content });
const h = (value: string, level = 2) => ({ type: "heading", attrs: { level }, content: [text(value)] });
const li = (value: string, boldLead?: string) => ({ type: "listItem", content: [p(...(boldLead ? [text(boldLead, true), text(value)] : [text(value)]))] });
const ul = (...content: ReturnType<typeof li>[]) => ({ type: "bulletList", content });
const ol = (...content: ReturnType<typeof li>[]) => ({ type: "orderedList", content });
const doc = (...content: unknown[]) => ({ type: "doc", content });

const articles = [
  {
    slug: "ai-automation-small-business-workflows",
    title: "AI Automation for Small Business: 15 Workflows That Save Time",
    subtitle: "A practical list of repeatable workflows small teams can improve without trying to automate the whole business.",
    summary: "Explore 15 practical AI automation workflows for small businesses across leads, customer service, documents, finance and operations—plus a scorecard for choosing the first pilot.",
    seoTitle: "AI Automation for Small Business: 15 Workflows",
    seoDescription: "Explore 15 practical AI automation workflows for small business, learn what to automate first and use a simple scorecard to choose a measurable pilot.",
    coverImageUrl: "/images/ai-automation-business-editorial-v2.png",
    coverImageAlt: "AI automation workflow connecting small business enquiries, documents, customer service and reporting",
    tags: ["AI automation", "Small business AI", "Workflow automation", "Business operations"],
    body: doc(
      p(text("AI automation for a small business should remove a repeated bottleneck—not introduce another complicated system for the owner to manage. The best starting points are frequent, measurable and easy for a person to supervise.")),
      p(text("Recent OpenAI reporting describes small-business use across marketing, customer communication, finance, supply chain and everyday operations. That breadth is useful, but it does not mean every task should become an autonomous agent. A small team usually creates more value by improving one complete workflow.")),
      h("Quick answer: what should a small business automate first?"),
      p(text("Start with work that happens every day or week, follows a recognisable pattern, consumes visible time and has an owner who can review exceptions. Lead response, appointment reminders, document intake and recurring reporting are common candidates.")),
      h("15 practical AI automation workflows"),
      h("Leads and sales", 3),
      ul(
        li(" Capture website, campaign and WhatsApp enquiries in one queue.", "1. Enquiry capture:"),
        li(" Identify the requested service, urgency and missing information.", "2. Lead classification:"),
        li(" Prepare a grounded first response and assign the opportunity.", "3. First-response drafting:"),
        li(" Create reminders, stop sequences when a person replies and preserve context.", "4. Follow-up coordination:"),
      ),
      h("Customer service", 3),
      ul(
        li(" Retrieve approved answers and cite the maintained source.", "5. Routine question support:"),
        li(" Detect complaints, payments, cancellations and sensitive cases for human handling.", "6. Support triage:"),
        li(" Turn calls or chats into a short record with the next action.", "7. Conversation summaries:"),
      ),
      h("Documents and administration", 3),
      ul(
        li(" Extract fields and flag missing or uncertain information.", "8. Document intake:"),
        li(" Compare submitted information with defined business rules.", "9. Validation queues:"),
        li(" Prepare standard proposals from approved service and pricing information.", "10. Proposal drafting:"),
        li(" Create checklists, collect documents and notify the responsible owner.", "11. Customer onboarding:"),
      ),
      h("Finance and operations", 3),
      ul(
        li(" Prepare reminders from approved invoice and payment status data.", "12. Invoice follow-up:"),
        li(" Combine permitted data into a weekly operating summary.", "13. Recurring reporting:"),
        li(" Detect a defined condition and route it to an owner with context.", "14. Operational alerts:"),
        li(" Search approved procedures with source references and role-based access.", "15. Internal knowledge search:"),
      ),
      h("A five-factor scorecard for the first workflow"),
      ol(
        li("Frequency: how often does the work happen?"),
        li("Value: what time, delay, error or missed opportunity could improve?"),
        li("Readiness: are the inputs, systems and permissions dependable?"),
        li("Risk: what happens if the output or action is wrong?"),
        li("Measurement: can the team compare results within 30–90 days?"),
      ),
      p(text("Prefer a high-frequency, measurable workflow with manageable consequences. Keep uncertain cases and important commitments with people.")),
      h("What not to automate first"),
      ul(li("Rare processes with little measurable cost"), li("Unclear decisions nobody can explain consistently"), li("Sensitive actions without approval and audit records"), li("A company-wide assistant with no defined responsibility"), li("A broken process that needs simplification before software")),
      h("A simple 30-day pilot"),
      p(text("Week one maps the current flow and baseline. Week two defines rules, AI responsibilities and human checkpoints. Week three builds the smallest end-to-end path. Week four runs representative cases under supervision and compares the result with the baseline.")),
      h("Frequently asked questions"),
      h("Is AI automation affordable for a small business?", 3),
      p(text("It can be when the first scope is narrow and tied to a measurable workflow. Include implementation, software subscriptions, usage, review time, monitoring and support in the estimate.")),
      h("Does a small business need an AI agent?", 3),
      p(text("Not always. A fixed rule or ordinary integration is more reliable for predictable steps. Use AI when the input varies and the workflow genuinely needs classification, extraction, retrieval or drafting.")),
      h("What is the next step?"),
      p(text("Use the "), text("free AI workflow readiness assessment", true, "https://www.wetakefwd.online/tools/ai-workflow-readiness-assessment"), text(" or explore "), text("AI automation services for business", true, "https://www.wetakefwd.online/ai-automation-services-india"), text(" when one workflow is ready for a controlled pilot.")),
    ),
    sources: [
      { title: "OpenAI — Helping small businesses put AI to work", url: "https://openai.com/index/helping-small-businesses-put-ai-to-work/" },
      { title: "OpenAI — Identifying and scaling AI use cases", url: "https://openai.com/business/learn/identifying-and-scaling-ai-use-cases/" },
      { title: "Microsoft — A guide to getting started with AI automation", url: "https://www.microsoft.com/en-us/copilot/ai-knowledge/ai-automation" },
    ],
  },
  {
    slug: "ai-automation-examples-by-industry",
    title: "AI Automation Examples by Industry: 25 Practical Use Cases",
    subtitle: "Realistic workflow ideas for professional services, retail, hospitality, healthcare, education and field operations.",
    summary: "Compare 25 practical AI automation examples across six industries, including the workflow, human checkpoint and measure that should determine whether a pilot works.",
    seoTitle: "AI Automation Examples by Industry: 25 Use Cases",
    seoDescription: "Explore 25 AI automation examples for services, retail, hospitality, healthcare, education and field operations, with risks and success measures.",
    coverImageUrl: "/images/ai-automation-business-diagram-v3.png",
    coverImageAlt: "Business industry cards connected to a controlled AI automation workflow",
    tags: ["AI use cases", "AI automation", "Industry automation", "Business AI"],
    body: doc(
      p(text("Useful AI automation examples begin with a real workflow: an event happens, information arrives, a decision or draft is prepared, and a person remains responsible for exceptions. The same technology can support different industries, but the data, risk and measure of success change.")),
      h("Professional services"),
      ul(li("Classify enquiries and assign them to the right practice or consultant."), li("Search approved methods and prior work with source references."), li("Prepare proposal sections from approved service information."), li("Summarise meetings into decisions, owners and deadlines.")),
      h("Retail and ecommerce"),
      ul(li("Enrich product information from maintained catalogue data."), li("Route order and delivery questions using live status."), li("Summarise recurring reasons for returns and complaints."), li("Prepare weekly inventory or sales exceptions for review.")),
      h("Restaurants and hospitality"),
      ul(li("Answer routine venue, menu and booking questions from approved information."), li("Confirm, remind and reschedule reservations."), li("Group customer feedback into themes without inventing sentiment."), li("Prepare shift or outlet summaries from operational records.")),
      h("Healthcare administration"),
      ul(li("Triage appointment and report-collection enquiries without giving clinical advice."), li("Send consented reminders and route rescheduling requests."), li("Extract administrative fields while uncertain records wait for staff."), li("Search maintained non-clinical procedures with role-based access.")),
      h("Schools and education"),
      ul(li("Route admission enquiries and request missing documents."), li("Prepare notices from approved information for staff review."), li("Answer routine policy and timetable questions with citations."), li("Summarise administrative data without making decisions about students.")),
      h("Field and local services"),
      ul(li("Turn customer requests into structured job records."), li("Assign work using service area, availability and required skill."), li("Prepare visit summaries and follow-up reminders."), li("Alert an owner when a job is delayed or required information is missing."), li("Combine completed work into a weekly operating report.")),
      h("How to turn an example into a safe pilot"),
      ol(li("Define the user and business outcome."), li("Record the current baseline."), li("Identify authoritative information and required systems."), li("Set the AI responsibility and human decision boundary."), li("Test normal, ambiguous and failure cases."), li("Operate with limited volume and a named owner.")),
      h("Choose the metric before the technology"),
      p(text("Examples create ideas; metrics create decisions. Depending on the workflow, measure response time, handling time, correction rate, completion, escalation, customer outcome or operating cost. Do not claim success because the system produced more messages.")),
      h("Where should a business begin?"),
      p(text("Compare these examples using the "), text("AI business strategy template", true, "https://www.wetakefwd.online/guides/ai-strategy-roadmap-for-business"), text(" and the "), text("automation ROI calculator", true, "https://www.wetakefwd.online/tools/automation-opportunity-calculator"), text(". When the workflow, owner and measure are clear, explore "), text("AI automation services", true, "https://www.wetakefwd.online/ai-automation-services-india"), text(".")),
    ),
    sources: [
      { title: "OpenAI — Identifying and scaling AI use cases", url: "https://openai.com/business/learn/identifying-and-scaling-ai-use-cases/" },
      { title: "OpenAI — AI is becoming a first hire for small businesses", url: "https://openai.com/index/ai-first-hire-small-business/" },
      { title: "Microsoft — Plan for AI adoption", url: "https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/scenarios/ai/plan" },
    ],
  },
  {
    slug: "ai-automation-implementation-mistakes",
    title: "AI Automation Mistakes: 12 Reasons Business Projects Fail",
    subtitle: "A practical pre-launch review for avoiding weak use cases, unsafe permissions and pilots that cannot prove value.",
    summary: "Learn the 12 common AI automation mistakes that prevent business pilots from producing dependable results—and the control that addresses each one.",
    seoTitle: "12 AI Automation Mistakes Businesses Should Avoid",
    seoDescription: "Avoid 12 common AI automation mistakes involving use cases, data, permissions, human review, testing, ROI, adoption and ongoing ownership.",
    coverImageUrl: "/images/ai-agent-security-red-team-test.png",
    coverImageAlt: "AI automation workflow review showing checkpoints, warnings and human approval",
    tags: ["AI implementation", "AI automation", "AI risk", "Business strategy"],
    body: doc(
      p(text("AI automation projects rarely fail because a model cannot produce a convincing demonstration. They fail when the workflow, information, controls, ownership or measurement are too weak for real operations.")),
      h("12 common AI automation mistakes"),
      ol(
        li(" Starting with a product instead of a business outcome.", "1."),
        li(" Choosing a low-frequency workflow with little measurable value.", "2."),
        li(" Automating an unclear or broken process.", "3."),
        li(" Using conflicting, outdated or ownerless information.", "4."),
        li(" Giving broad access before the system proves it needs it.", "5."),
        li(" Treating human review as an inconvenience rather than a control.", "6."),
        li(" Testing only clean examples prepared for the demonstration.", "7."),
        li(" Measuring model activity instead of the business outcome.", "8."),
        li(" Ignoring API failures, retries, duplicate actions and rollback.", "9."),
        li(" Hiding recurring usage, review and maintenance costs.", "10."),
        li(" Launching without training the people who own exceptions.", "11."),
        li(" Leaving the live system without a business and technical owner.", "12."),
      ),
      h("The pre-launch control checklist"),
      ul(li("A named user, workflow, baseline and target outcome"), li("Approved information with an owner and update process"), li("Minimum necessary permissions and role-based access"), li("Representative normal, difficult, unsafe and failure cases"), li("Human approval for consequential actions"), li("Logs, alerts, retry limits and rollback"), li("A business owner, technical owner and review date"), li("A stop, improve or scale decision based on evidence")),
      h("When not to use AI"),
      p(text("Microsoft's agent guidance recommends ordinary code or non-generative methods for structured, predictable tasks. That is an important design rule: AI adds variability and should earn its place in the workflow.")),
      h("A stronger implementation sequence"),
      ol(li("Map and simplify the current process."), li("Record the baseline and choose one measure."), li("Use rules for predictable steps and AI only where inputs vary."), li("Begin with read or draft access before write access."), li("Test difficult cases before increasing volume."), li("Review real outcomes and expand responsibility gradually.")),
      h("Frequently asked questions"),
      h("What is the biggest AI automation mistake?", 3),
      p(text("Starting without a defined business outcome and baseline. Without them, the team cannot tell whether the system created value or simply created more output.")),
      h("How can a business reduce AI automation risk?", 3),
      p(text("Limit the job, use approved information, grant minimum permissions, test representative cases, keep people responsible for consequential decisions and monitor the complete workflow after launch.")),
      h("Review one workflow before building"),
      p(text("Use the "), text("AI workflow readiness assessment", true, "https://www.wetakefwd.online/tools/ai-workflow-readiness-assessment"), text(" and the "), text("90-day implementation plan", true, "https://www.wetakefwd.online/guides/ai-implementation-plan-90-days"), text(" before choosing a larger automation scope.")),
    ),
    sources: [
      { title: "NIST — Generative AI Profile", url: "https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf" },
      { title: "Microsoft — Business plan for AI agents", url: "https://learn.microsoft.com/en-us/azure/cloud-adoption-framework/ai-agents/business-strategy-plan" },
      { title: "Microsoft — AI implementation strategy", url: "https://www.microsoft.com/en-us/microsoft-365/business-insights-ideas/resources/ai-implementation" },
    ],
  },
];

async function publish() {
  const author = await db.author.findUnique({ where: { slug: "wetakefwd-editorial-team" } });
  const category = await db.category.findUnique({ where: { slug: "artificial-intelligence" } });
  if (!author || !category) throw new Error("Editorial author or Artificial Intelligence category is missing");
  const results = [];
  for (const article of articles) {
    const tags = await Promise.all(article.tags.map(async (name) => {
      const slug = name.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/(^-|-$)/g, "");
      return db.tag.upsert({ where: { slug }, create: { name, slug }, update: { name } });
    }));
    const existing = await db.article.findUnique({ where: { slug: article.slug } });
    const data = {
      title: article.title, subtitle: article.subtitle, summary: article.summary,
      body: article.body as Prisma.InputJsonValue,
      coverImageUrl: article.coverImageUrl, coverImageAlt: article.coverImageAlt,
      status: "PUBLISHED" as const, isFeatured: false,
      publishedAt: existing?.publishedAt || new Date(), scheduledFor: null,
      seoTitle: article.seoTitle, seoDescription: article.seoDescription,
      canonicalOverride: null, sources: article.sources as Prisma.InputJsonValue,
      authorId: author.id, categoryId: category.id,
    };
    const saved = existing
      ? await db.article.update({ where: { slug: article.slug }, data: { ...data, articleTags: { deleteMany: {}, create: tags.map(({ id }) => ({ tagId: id })) } } })
      : await db.article.create({ data: { slug: article.slug, ...data, articleTags: { create: tags.map(({ id }) => ({ tagId: id })) } } });
    results.push({ slug: saved.slug, status: saved.status, publishedAt: saved.publishedAt });
  }
  console.log(JSON.stringify(results));
}

try { await publish(); } finally { await db.$disconnect(); }
