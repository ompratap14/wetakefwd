import "dotenv/config";
import { PrismaPg } from "@prisma/adapter-pg";
import { PrismaClient, Prisma } from "../src/generated/prisma/client";

const databaseUrl = process.env.DIRECT_DATABASE_URL || process.env.DATABASE_URL;
if (!databaseUrl) throw new Error("Set DIRECT_DATABASE_URL or DATABASE_URL");

const db = new PrismaClient({ adapter: new PrismaPg({ connectionString: databaseUrl }) });
const text = (value: string, bold = false, href?: string) => ({
  type: "text",
  text: value,
  ...(bold || href ? { marks: [
    ...(bold ? [{ type: "bold" }] : []),
    ...(href ? [{ type: "link", attrs: { href, target: "_blank", rel: "noopener noreferrer" } }] : []),
  ] } : {}),
});
const paragraph = (...content: ReturnType<typeof text>[]) => ({ type: "paragraph", content });
const heading = (value: string, level = 2) => ({ type: "heading", attrs: { level }, content: [text(value)] });
const item = (...content: ReturnType<typeof text>[]) => ({ type: "listItem", content: [paragraph(...content)] });
const bullets = (...content: ReturnType<typeof item>[]) => ({ type: "bulletList", content });
const numbers = (...content: ReturnType<typeof item>[]) => ({ type: "orderedList", content });
const quote = (...content: ReturnType<typeof text>[]) => ({ type: "blockquote", content: [paragraph(...content)] });

const slug = "ai-for-business-use-cases";
const body = {
  type: "doc",
  content: [
    paragraph(text("Most businesses do not need a dramatic AI transformation. They need fewer missed enquiries, faster document work, clearer handoffs and less time spent repeating the same task.")),
    paragraph(text("That is why the best AI use cases are rarely isolated prompts. They are "), text("small, controlled workflows", true), text(" that receive information, assist with a decision or draft, and send the result to the right person for review.")),
    quote(text("The practical rule: ", true), text("start with one expensive repetition, keep a person responsible for the outcome, and measure what improves.")),

    heading("AI for business: the quick answer"),
    paragraph(text("Businesses can use AI to classify enquiries, draft replies, extract information from documents, search internal knowledge, summarize meetings, prepare reports and identify exceptions. The strongest first project has a clear owner, repeatable inputs, a measurable baseline and a safe human review point.")),
    bullets(
      item(text("Good first workflow: ", true), text("frequent, time-consuming, rules-supported and easy to check.")),
      item(text("Poor first workflow: ", true), text("rare, ambiguous, high-risk or dependent on missing and unreliable data.")),
      item(text("Success measure: ", true), text("time saved, response speed, error rate, conversion rate or work completed—not the number of AI messages generated.")),
      item(text("Mandatory control: ", true), text("a named owner who can review, correct, pause and improve the workflow.")),
    ),

    heading("Best AI use cases by business goal"),
    paragraph(text("If you are shortlisting ideas, start with the outcome rather than the tool. These are the strongest practical matches for common business goals:")),
    bullets(
      item(text("Get more leads: ", true), text("classify enquiries, enrich lead records, draft contextual follow-ups and remind the owner when a next step is overdue.")),
      item(text("Respond to customers faster: ", true), text("retrieve approved answers, prepare first replies and escalate complaints or unusual requests to a person.")),
      item(text("Reduce administration: ", true), text("extract data from documents, summarize meetings, update systems and flag incomplete records.")),
      item(text("Improve sales consistency: ", true), text("prepare call briefs, proposal drafts and pipeline-risk summaries from approved CRM information.")),
      item(text("Make knowledge easier to find: ", true), text("answer internal questions from current policies, product information and standard operating procedures with source citations.")),
      item(text("Support better decisions: ", true), text("summarize trusted data, identify exceptions and prepare questions while leaving the final judgment with an accountable person.")),
    ),

    heading("AI use cases by department"),
    paragraph(text("Different teams benefit from different starting points. The useful question is not whether a department can use AI, but whether it has repeatable work with clear information, an owner and a measurable result.")),
    bullets(
      item(text("Sales: ", true), text("lead qualification, account research, follow-up drafting, call summaries and pipeline-risk alerts.")),
      item(text("Marketing: ", true), text("research synthesis, campaign variations, content repurposing and performance summaries with editorial review.")),
      item(text("Customer service: ", true), text("ticket classification, approved-answer retrieval, reply drafting and human escalation.")),
      item(text("Operations: ", true), text("document processing, order exceptions, supplier communication and recurring status reports.")),
      item(text("Finance: ", true), text("invoice extraction, collections reminders, variance commentary and anomaly flags for review.")),
      item(text("HR and internal teams: ", true), text("policy search, onboarding checklists, meeting actions and first-draft internal communications.")),
    ),
    paragraph(text("For a larger department-by-department library, see "), text("30 practical AI use cases across eight teams", false, "https://www.wetakefwd.online/guides/ai-use-cases-by-department"), text(".")),

    heading("12 practical AI use cases for business"),
    heading("1. Enquiry classification and routing", 3),
    paragraph(text("AI can read a website form, email or WhatsApp message, identify the request, capture key details and route it to sales, support, accounts or operations. Urgent or unclear messages can go directly to a person.")),
    paragraph(text("Measure: ", true), text("first-response time, routing accuracy and the percentage of enquiries that receive a useful next step.")),

    heading("2. Sales lead qualification", 3),
    paragraph(text("A controlled workflow can collect budget, need, location, urgency and decision timeline, then prepare a short brief for a salesperson. It should not silently reject people; uncertain leads should remain visible for review.")),
    paragraph(text("Measure: ", true), text("qualified meetings booked, time spent on manual screening and leads lost before follow-up.")),

    heading("3. Follow-up drafting and reminders", 3),
    paragraph(text("After a call or enquiry, AI can draft a contextual follow-up using approved services, the conversation and the agreed next step. Automation can schedule reminders while a person remains responsible for important commitments.")),
    paragraph(text("Measure: ", true), text("follow-up speed, reply rate and overdue next actions.")),

    heading("4. Customer-support triage", 3),
    paragraph(text("AI can identify common questions, retrieve an approved answer and prepare a response. Billing disputes, complaints, cancellations and sensitive cases should trigger a clear human handoff rather than a confident guess.")),
    paragraph(text("Measure: ", true), text("time to resolution, escalation rate, answer accuracy and customer satisfaction.")),

    heading("5. Internal knowledge assistant", 3),
    paragraph(text("A grounded assistant can answer staff questions using current policies, product information, standard operating procedures and training material. Good systems cite the source and admit when the information is missing.")),
    paragraph(text("Measure: ", true), text("search time, repeat questions, answer acceptance and outdated-source incidents.")),

    heading("6. Document data extraction", 3),
    paragraph(text("AI can pull fields from invoices, applications, purchase orders, receipts and forms, then place structured data into a spreadsheet, CRM or review queue. Validation rules should catch missing totals, dates and unusual values.")),
    paragraph(text("Measure: ", true), text("processing time per document, correction rate and backlog size.")),

    heading("7. Meeting notes and action tracking", 3),
    paragraph(text("With appropriate consent, AI can turn a meeting transcript into decisions, actions, owners and dates. The output becomes useful when tasks flow into the team’s existing system instead of becoming another forgotten summary.")),
    paragraph(text("Measure: ", true), text("minutes spent writing notes and the percentage of actions completed on time.")),

    heading("8. Proposal and scope preparation", 3),
    paragraph(text("AI can transform discovery notes into a first-draft proposal using an approved service library, pricing rules and case-study evidence. A commercial owner must verify scope, price, timeline and every claim before sending.")),
    paragraph(text("Measure: ", true), text("drafting time, revision cycles and proposal-to-close rate.")),

    heading("9. Finance and collections assistance", 3),
    paragraph(text("A workflow can flag overdue invoices, summarize account history and draft an appropriate reminder. Payment changes, disputes and hardship conversations should move to an authorized person.")),
    paragraph(text("Measure: ", true), text("days sales outstanding, reminder time and dispute resolution speed.")),

    heading("10. Operational exception detection", 3),
    paragraph(text("Instead of automating every decision, AI can watch for missing information, unusual orders, stalled work or service-level risks and bring exceptions to the team’s attention.")),
    paragraph(text("Measure: ", true), text("exceptions found early, avoidable delays and false alarms.")),

    heading("11. Marketing content operations", 3),
    paragraph(text("AI can turn approved expertise into first drafts for FAQs, emails, social posts and campaign variations. Original insight, factual review and editorial judgment remain human responsibilities.")),
    paragraph(text("Measure: ", true), text("production time, qualified traffic, conversions and corrections—not raw publishing volume.")),

    heading("12. Management reporting", 3),
    paragraph(text("AI can summarize weekly numbers, explain changes and draft questions for managers. The source data and calculations should remain visible so the narrative can be checked against reality.")),
    paragraph(text("Measure: ", true), text("report preparation time, data errors and how quickly important issues receive action.")),

    quote(text("The pattern behind all 12 examples: ", true), text("AI prepares, classifies, retrieves or flags. A responsible person approves the consequential decision.")),

    heading("Practical AI examples for small businesses"),
    paragraph(text("Small businesses usually get value from narrow workflows connected to tools they already use—not from building a large AI platform first.")),
    bullets(
      item(text("Local service business: ", true), text("capture a website or WhatsApp enquiry, ask the missing qualification questions and prepare a booking-ready summary.")),
      item(text("Retail or ecommerce business: ", true), text("classify support questions, draft product descriptions from verified data and flag unusual orders for review.")),
      item(text("School or training provider: ", true), text("route admission enquiries, answer approved policy questions and prepare reminders while keeping staff responsible for sensitive communication.")),
      item(text("Clinic or professional practice: ", true), text("organize appointment enquiries, summarize administrative documents and retrieve approved information without making medical or professional decisions.")),
      item(text("Restaurant or hospitality business: ", true), text("triage event enquiries, prepare review responses and summarize recurring guest feedback for a manager.")),
    ),
    paragraph(text("The best small-business pilot often takes one repeated task from intake to a reviewable result. Use the "), text("30-minute automation audit", false, "https://insights.wetakefwd.online/article/30-minute-automation-audit-first-workflow"), text(" to find that task before selecting software.")),

    heading("How to choose the right first workflow"),
    paragraph(text("Score each candidate from one to five on the following factors. A strong pilot scores highly on frequency, friction and measurability, but low on risk and implementation complexity.")),
    bullets(
      item(text("Frequency: ", true), text("How often does the work occur?")),
      item(text("Friction: ", true), text("How much time, delay or frustration does it create?")),
      item(text("Consistency: ", true), text("Are the inputs and desired outputs reasonably repeatable?")),
      item(text("Data readiness: ", true), text("Is the required information accessible, accurate and permitted for this use?")),
      item(text("Measurability: ", true), text("Can the team compare before and after?")),
      item(text("Risk: ", true), text("What happens when the system is wrong?")),
    ),
    paragraph(text("Best starting point: ", true), text("a high-frequency task with a clear correct answer, low consequence of a draft error and an obvious review step.")),

    heading("What businesses should not automate first"),
    bullets(
      item(text("final hiring, lending, medical, legal or safety decisions;")),
      item(text("customer complaints where empathy and authority are required;")),
      item(text("promises about price, delivery or policy that the system cannot verify;")),
      item(text("workflows built on incomplete, conflicting or unauthorized data;")),
      item(text("a broken process whose steps and owner are still unclear.")),
    ),
    quote(text("Important: ", true), text("automating a weak process usually makes the weakness move faster.")),

    heading("A 30-day AI pilot plan"),
    numbers(
      item(text("Week 1 — map the work. ", true), text("Choose one workflow, record its current volume, time, error rate and owner, and define what the AI may and may not do.")),
      item(text("Week 2 — build the smallest useful version. ", true), text("Use approved inputs, limit permissions and send every output to a review queue.")),
      item(text("Week 3 — test difficult cases. ", true), text("Include missing data, contradictory instructions, unusual requests and deliberate attempts to make the system overstep.")),
      item(text("Week 4 — compare and decide. ", true), text("Measure the new workflow against the baseline. Expand only if quality and business value improve without unacceptable risk.")),
    ),
    paragraph(text("For a deeper planning framework, use the "), text("WeTakeFwd AI Strategy Roadmap", false, "https://www.wetakefwd.online/guides/ai-strategy-roadmap-for-business"), text(". If you need more examples organised around real teams, explore "), text("30 AI use cases by department", false, "https://www.wetakefwd.online/guides/ai-use-cases-by-department"), text(". Before committing to a pilot, use the "), text("AI workflow readiness assessment", false, "https://www.wetakefwd.online/tools/ai-workflow-readiness-assessment"), text(" and the "), text("automation opportunity calculator", false, "https://www.wetakefwd.online/tools/automation-opportunity-calculator"), text(".")),

    heading("Frequently asked questions"),
    heading("What is the best AI use case for a small business?", 3),
    paragraph(text("Usually, it is a repetitive administrative or customer-response workflow with clear inputs and a simple human review: enquiry routing, follow-up drafting, document extraction or internal knowledge search.")),
    heading("How much does business AI automation cost?", 3),
    paragraph(text("Cost depends on workflow complexity, integrations, message or model usage, data preparation, security and ongoing support. A narrow pilot should establish value before a larger platform investment. For cost categories, example budgets and ROI calculations, read the "), text("AI automation cost guide for India", false, "https://insights.wetakefwd.online/article/ai-automation-cost-india-2027-pricing-roi-guide"), text(".")),
    heading("Can AI run a business process without people?", 3),
    paragraph(text("Some low-risk steps can run automatically, but consequential processes still need ownership, monitoring, escalation and periodic review. Full autonomy is not the goal when the cost of a wrong action is high.")),
    heading("How do we measure AI return on investment?", 3),
    paragraph(text("Measure a business baseline first. Compare time per task, volume completed, error rate, response speed, conversion, cost and quality. Include implementation and operating costs rather than counting only labour hours.")),
    heading("Do we need perfect data before starting?", 3),
    paragraph(text("No, but the information used by the workflow must be accurate enough for its risk level. A pilot can expose data gaps; it should not hide them behind fluent answers.")),
    heading("How is AI used in business today?", 3),
    paragraph(text("Businesses use AI to assist with reading, writing, classification, retrieval, extraction, summarization, forecasting and exception detection. The most dependable implementations connect one of those capabilities to a defined workflow, approved data and a human owner.")),
    heading("Which business departments benefit most from AI?", 3),
    paragraph(text("Sales, marketing, customer service, operations and finance often provide strong starting points because they contain frequent information-heavy tasks. The best department is the one with a measurable bottleneck, usable data and someone accountable for the result.")),
    heading("How long does an AI workflow take to implement?", 3),
    paragraph(text("A narrow pilot may take a few weeks when the workflow and information are already clear. Connected or higher-risk systems take longer because permissions, integrations, evaluation, security and change management must be designed and tested.")),

    heading("The bottom line"),
    paragraph(text("AI creates value when it improves a real workflow. Start with work your team already repeats, make the system’s limits visible, keep a person accountable and expand only after the result is measured.")),
    paragraph(text("If you are deciding where AI belongs in your operations, explore the "), text("AI for Business knowledge hub", false, "https://www.wetakefwd.online/ai-for-business"), text(" or "), text("discuss a focused pilot with WeTakeFwd", false, "https://www.wetakefwd.online/#contact"), text(".")),

    heading("Sources and further reading"),
    bullets(
      item(text("AWS — Practical AI for business operations with tangible ROI", false, "https://aws.amazon.com/smart-business/resources-for-smb/ai-for-business/")),
      item(text("Microsoft — AI for business growth: real-world use cases and potential ROI", false, "https://www.microsoft.com/en-us/windows/business/knowledge-center/ai-roi-business-growth-use-cases")),
      item(text("NIST — Artificial Intelligence Risk Management Framework", false, "https://www.nist.gov/itl/ai-risk-management-framework")),
      item(text("OpenAI — Small Business AI Jam report", false, "https://cdn.openai.com/pdf/small-business-jam-report-dec-2025.pdf")),
      item(text("Goldman Sachs 10,000 Small Businesses — The AI Economy Is a Small Business Economy", false, "https://www.goldmansachs.com/pdfs/community-transformation/small-business-ai-institute/ai-impact-report.pdf")),
    ),
  ],
};

async function publish() {
  const author = await db.author.findUnique({ where: { slug: "wetakefwd-editorial-team" } });
  const category = await db.category.findUnique({ where: { slug: "artificial-intelligence" } });
  if (!author || !category) throw new Error("Editorial author or Artificial Intelligence category is missing");

  const tagNames = ["AI for business", "AI use cases", "Business automation", "AI strategy", "Small business AI"];
  const tags = await Promise.all(tagNames.map((name) => db.tag.upsert({
    where: { slug: name.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/(^-|-$)/g, "") },
    create: { name, slug: name.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/(^-|-$)/g, "") },
    update: { name },
  })));
  const existing = await db.article.findUnique({ where: { slug } });
  await db.article.updateMany({ where: { isFeatured: true, slug: { not: slug } }, data: { isFeatured: false } });
  const data = {
    title: "AI Use Cases for Business: 12 Practical Workflows for 2027",
    subtitle: "Twelve proven starting points across enquiries, sales, service, documents, finance and reporting—plus a scorecard for choosing the first pilot.",
    summary: "Explore 12 practical AI use cases for business in 2027, including sales, customer service, documents and reporting, with a framework for choosing the right first workflow.",
    body: body as Prisma.InputJsonValue,
    coverImageUrl: "/images/ai-for-business-use-cases.svg",
    coverImageAlt: "Diagram showing business enquiries, documents and data flowing through an AI layer to faster responses, human approval and measured results",
    status: "PUBLISHED" as const,
    isFeatured: true,
    publishedAt: existing?.publishedAt || new Date(),
    scheduledFor: null,
    seoTitle: "AI Use Cases for Business: 12 Practical Workflows (2027)",
    seoDescription: "Explore 12 practical AI use cases for business in 2027 across sales, service, documents and reporting, plus a framework for choosing your first workflow.",
    canonicalOverride: null,
    sources: [
      { title: "AWS: Practical AI for business operations", url: "https://aws.amazon.com/smart-business/resources-for-smb/ai-for-business/" },
      { title: "Microsoft: AI business use cases and ROI", url: "https://www.microsoft.com/en-us/windows/business/knowledge-center/ai-roi-business-growth-use-cases" },
      { title: "NIST AI Risk Management Framework", url: "https://www.nist.gov/itl/ai-risk-management-framework" },
      { title: "OpenAI Small Business AI Jam report", url: "https://cdn.openai.com/pdf/small-business-jam-report-dec-2025.pdf" },
      { title: "Goldman Sachs: The AI Economy Is a Small Business Economy", url: "https://www.goldmansachs.com/pdfs/community-transformation/small-business-ai-institute/ai-impact-report.pdf" },
    ] as Prisma.InputJsonValue,
    authorId: author.id,
    categoryId: category.id,
  };
  const article = existing
    ? await db.article.update({ where: { slug }, data: { ...data, articleTags: { deleteMany: {}, create: tags.map(({ id }) => ({ tagId: id })) } } })
    : await db.article.create({ data: { slug, ...data, articleTags: { create: tags.map(({ id }) => ({ tagId: id })) } } });
  console.log(JSON.stringify({ id: article.id, slug: article.slug, status: article.status, featured: article.isFeatured }));
}

try { await publish(); } finally { await db.$disconnect(); }
