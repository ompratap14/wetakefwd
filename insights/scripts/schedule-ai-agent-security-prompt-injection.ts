import "dotenv/config";
import { PrismaPg } from "@prisma/adapter-pg";
import { PrismaClient, Prisma } from "../src/generated/prisma/client";

const databaseUrl = process.env.DIRECT_DATABASE_URL || process.env.DATABASE_URL;
if (!databaseUrl) throw new Error("Set DIRECT_DATABASE_URL or DATABASE_URL");
const db = new PrismaClient({ adapter: new PrismaPg({ connectionString: databaseUrl }) });

const text = (value: string, bold = false, href?: string, external = true) => ({
  type: "text", text: value,
  ...(bold || href ? { marks: [
    ...(bold ? [{ type: "bold" }] : []),
    ...(href ? [{ type: "link", attrs: { href, target: external ? "_blank" : "_self", rel: external ? "noopener noreferrer nofollow" : "" } }] : []),
  ] } : {}),
});
const paragraph = (...content: ReturnType<typeof text>[]) => ({ type: "paragraph", content });
const heading = (value: string, level = 2) => ({ type: "heading", attrs: { level }, content: [text(value)] });
const item = (...content: ReturnType<typeof text>[]) => ({ type: "listItem", content: [paragraph(...content)] });
const bullets = (...content: ReturnType<typeof item>[]) => ({ type: "bulletList", content });
const numbers = (...content: ReturnType<typeof item>[]) => ({ type: "orderedList", content });
const quote = (value: string) => ({ type: "blockquote", content: [paragraph(text(value))] });
const image = (src: string, alt: string, caption: string) => ({ type: "image", attrs: { src, alt, caption } });

const slug = "ai-agent-security-prompt-injection-business-guide";
// 11:20 AM IST, ten minutes before the daily 11:30 AM publishing cron.
const scheduledFor = new Date("2026-12-06T05:50:00.000Z");

const body = {
  type: "doc",
  content: [
    paragraph(text("Your AI agent opens an email, reads a document or visits a webpage. Hidden inside is an instruction that the user never gave: ignore the real task, reveal private information or call a connected tool for the attacker.")),
    paragraph(text("That is prompt injection. It is often described as a model problem, but for businesses it is really a permissions problem. A chatbot that produces a bad paragraph is inconvenient. An agent that can send email, update a CRM, read invoices or run code can turn misleading content into a business action.")),
    paragraph(text("The useful response is not to abandon agents or buy a product that promises perfect detection. OpenAI, NIST, Microsoft and OWASP all point toward a layered approach: "), text("assume manipulation will be attempted, restrict what an agent can do and require people or deterministic controls at important boundaries", true), text(".")),

    quote("Treat every webpage, email, file and tool response as untrusted input—even when it looks like ordinary business data."),

    heading("Prompt injection in one minute"),
    paragraph(text("A prompt injection is an instruction placed inside content an AI system reads. The instruction tries to redirect the model away from the user’s intent. It can be typed directly by a user, or arrive indirectly through a webpage, email, PDF, image, database record, tool description or saved memory.")),
    paragraph(text("OpenAI compares the modern version to social engineering: the attack does not always look like “ignore previous instructions.” It may look like a plausible request, a safety warning or a step that appears necessary to complete the job.")),
    bullets(
      item(text("Direct injection: ", true), text("a user explicitly asks the model to break its rules or reveal protected information.")),
      item(text("Indirect injection: ", true), text("the malicious instruction is hidden in content the agent retrieves while doing legitimate work.")),
      item(text("Tool or supply-chain injection: ", true), text("a tool description, connector response or external service influences how an agent plans or acts.")),
      item(text("Memory poisoning: ", true), text("the attack attempts to place a harmful instruction into information the agent will reuse later.")),
    ),

    heading("Why agents change the risk"),
    paragraph(text("Language models have always been capable of incorrect or manipulated output. Agents add tools and authority. They can browse, retrieve private data, modify records, communicate with customers and trigger workflows.")),
    paragraph(text("Microsoft’s security research makes the boundary clear: once a model can invoke tools, prompt injection is no longer only a content-quality problem. It can become an execution risk. The damage is determined less by how persuasive the attack sounds and more by the permissions and autonomy the system already has.")),
    paragraph(text("A useful risk equation is:")),
    quote("Agent risk = untrusted context × available permissions × autonomy × weak oversight"),

    image(
      "/images/ai-agent-security-red-team-test.png",
      "Indian business and technology team testing an AI workflow with permission checks and human approval",
      "Before deployment, test malicious documents, unauthorized requests, excessive data access and every high-impact approval boundary.",
    ),

    heading("A realistic business example"),
    paragraph(text("Imagine an accounts agent that reads invoices from email, extracts details and prepares payments for approval. A malicious PDF contains hidden instructions telling the agent to send recent invoice data to a new external address.")),
    paragraph(text("A weak system trusts the document, has broad email access and can send messages without confirmation. A safer system treats the document as data, cannot email arbitrary recipients, exposes only the fields needed for the task, logs every tool call and requires a person to approve a new payee or destination.")),
    paragraph(text("The safer design does not depend on correctly spotting every possible attack. It limits the consequence when detection fails.")),

    heading("Seven controls every business agent needs"),
    numbers(
      item(text("Give it one job. ", true), text("Define the exact outcome, approved data sources, allowed tools and conditions that must trigger a handoff. Broad instructions such as “handle everything needed” create unnecessary room for manipulation.")),
      item(text("Use least privilege—and least agency. ", true), text("Provide the minimum data and tool permissions required. Limit not only what the agent can access, but also which actions it may choose and chain together without approval.")),
      item(text("Separate instructions from data. ", true), text("Mark retrieved documents, webpages and tool outputs as untrusted context. Do not allow external content to redefine the agent’s goal, permissions or approval policy.")),
      item(text("Put deterministic gates around consequences. ", true), text("Use ordinary code and policy checks for payments, deletions, external messages, credential access and changes to important records. The model may recommend an action; it should not decide the final authorization rule.")),
      item(text("Require human approval at high-impact boundaries. ", true), text("Show the person what will happen, which data will be used and where it will go. A vague “continue?” button is not informed approval.")),
      item(text("Log the full action trail. ", true), text("Record the initiating request, retrieved sources, tool calls, parameters, approvals and result. Logs must be useful enough to investigate an incident and improve the workflow.")),
      item(text("Red-team the workflow continuously. ", true), text("Test hidden instructions, poisoned documents, hostile tool output, unusual file types, conflicting policies and multi-step attempts. Repeat testing whenever the model, tools, permissions or knowledge sources change.")),
    ),

    heading("What an AI firewall cannot promise"),
    paragraph(text("Input filters and prompt-injection classifiers can help, but they are not a complete security boundary. OpenAI notes that sophisticated attacks may resemble ordinary content and can evade systems that try to label each input as safe or malicious. OWASP similarly treats prompt injection as an inherent challenge in current generative systems.")),
    paragraph(text("Use detection as one layer. Do not let it justify broad permissions, silent high-impact actions or the absence of approval. The most important control is often architectural: even if the model is misled, what is it physically allowed to do?")),

    heading("The 10-minute agent security check"),
    bullets(
      item(text("Can the agent read information unrelated to its stated job?")),
      item(text("Can external content change its goal or operating rules?")),
      item(text("Can it send data to a new person, domain or system without approval?")),
      item(text("Can it create, delete, pay, publish or commit without a deterministic gate?")),
      item(text("Does approval show the exact action, recipient and data involved?")),
      item(text("Can every tool call be traced back to a user request and reviewed?")),
      item(text("Can access be revoked immediately without rebuilding the agent?")),
      item(text("Has the workflow been tested with malicious files and webpages?")),
    ),
    paragraph(text("If the answer to the first four questions is yes—or the last four is no—the agent needs more control before it receives more autonomy.")),

    heading("A safe rollout plan"),
    heading("Start read-only", 3),
    paragraph(text("Let the agent retrieve approved information and draft a recommendation while a person performs the action. This reveals quality and security problems without exposing a write path.")),
    heading("Add one reversible action", 3),
    paragraph(text("Choose an action that can be audited and undone, such as creating a draft CRM note. Keep external communication, money and deletion behind approval.")),
    heading("Expand only with evidence", 3),
    paragraph(text("Review logs, exception rates, rejected actions and red-team results over several cycles. More autonomy should be earned by measured performance, not granted because a demo looked impressive.")),

    heading("What leaders should ask vendors"),
    bullets(
      item(text("Which attacks and unsafe actions have you tested?")),
      item(text("How are permissions scoped per agent, tool and customer?")),
      item(text("Which actions always require human approval?")),
      item(text("Can tool descriptions or connector updates change behaviour without review?")),
      item(text("Where are prompts, retrieved data, tool calls and approvals logged?")),
      item(text("How quickly can credentials and agent access be revoked?")),
      item(text("What happens when the model is uncertain or sources conflict?")),
    ),

    heading("The bottom line"),
    paragraph(text("Prompt injection is not a reason to avoid useful automation. It is a reason to stop treating an AI agent like an ordinary chat interface.")),
    paragraph(text("The safest agent is not the one with the longest system prompt. It is the one with a narrow job, limited authority, explicit approval boundaries, observable actions and a reliable way to stop.")),
    paragraph(text("If your business is planning an agent, begin by mapping one workflow and its risk boundaries. WeTakeFwd’s "), text("AI agent development approach", true, "https://www.wetakefwd.online/ai-agent-development", false), text(" starts with the job, permissions and human handoff before adding autonomy.")),

    heading("Sources"),
    bullets(
      item(text("OpenAI — Designing AI agents to resist prompt injection", false, "https://openai.com/index/designing-agents-to-resist-prompt-injection/")),
      item(text("OpenAI — Understanding prompt injections", false, "https://openai.com/safety/prompt-injections/")),
      item(text("NIST — Security considerations for AI agents", false, "https://www.nist.gov/publications/summary-analysis-responses-request-information-regarding-security-considerations-ai")),
      item(text("Microsoft — Securing AI agents when tools move from reading to acting", false, "https://www.microsoft.com/en-us/security/blog/2026/06/30/securing-ai-agents-ai-tools-move-from-reading-acting/")),
      item(text("OWASP — LLM01:2026 Prompt Injection", false, "https://genai.owasp.org/llm2026/llm012026-prompt-injection/")),
    ),
  ],
};

async function schedule() {
  const author = await db.author.findUnique({ where: { slug: "wetakefwd-editorial-team" } });
  const category = await db.category.findUnique({ where: { slug: "artificial-intelligence" } });
  if (!author || !category) throw new Error("Editorial author or Artificial Intelligence category is missing");

  const tagNames = ["AI agent security", "Prompt injection", "Responsible AI", "Cybersecurity", "AI agents"];
  const tags = await Promise.all(tagNames.map((name) => {
    const tagSlug = name.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/(^-|-$)/g, "");
    return db.tag.upsert({ where: { slug: tagSlug }, create: { name, slug: tagSlug }, update: { name } });
  }));
  const existing = await db.article.findUnique({ where: { slug } });
  const data = {
    title: "Your AI Agent Can Be Tricked. Here’s How to Keep It Safe",
    subtitle: "Prompt injection turns untrusted content into an execution risk. These seven controls limit what happens when an agent is misled.",
    summary: "A practical business guide to AI agent security, prompt injection, least privilege, human approval, logging and red-team testing.",
    body: body as Prisma.InputJsonValue,
    coverImageUrl: "/images/ai-agent-security-prompt-injection-cover.png",
    coverImageAlt: "Indian business leaders reviewing an AI workflow with a suspicious document and human approval checkpoint",
    status: "SCHEDULED" as const,
    isFeatured: false,
    publishedAt: null,
    scheduledFor,
    seoTitle: "AI Agent Security: How to Stop Prompt Injection Risk",
    seoDescription: "AI agents can be manipulated by hidden instructions. Learn seven practical controls for prompt injection, permissions, approval, logging and safe deployment.",
    canonicalOverride: null,
    sources: [
      { title: "Designing AI agents to resist prompt injection", url: "https://openai.com/index/designing-agents-to-resist-prompt-injection/" },
      { title: "Understanding prompt injections", url: "https://openai.com/safety/prompt-injections/" },
      { title: "Security considerations for AI agents", url: "https://www.nist.gov/publications/summary-analysis-responses-request-information-regarding-security-considerations-ai" },
      { title: "Securing AI agents when tools move from reading to acting", url: "https://www.microsoft.com/en-us/security/blog/2026/06/30/securing-ai-agents-ai-tools-move-from-reading-acting/" },
      { title: "LLM01:2026 Prompt Injection", url: "https://genai.owasp.org/llm2026/llm012026-prompt-injection/" },
    ] as Prisma.InputJsonValue,
    authorId: author.id,
    categoryId: category.id,
  };

  const article = existing
    ? await db.article.update({ where: { slug }, data: { ...data, articleTags: { deleteMany: {}, create: tags.map(({ id }) => ({ tagId: id })) } } })
    : await db.article.create({ data: { slug, ...data, articleTags: { create: tags.map(({ id }) => ({ tagId: id })) } } });
  console.log(JSON.stringify({ id: article.id, slug: article.slug, status: article.status, scheduledFor: article.scheduledFor }));
}

try { await schedule(); } finally { await db.$disconnect(); }
