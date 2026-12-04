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
    ...(href ? [{ type: "link", attrs: { href, target: "_blank", rel: "noopener noreferrer nofollow" } }] : []),
  ] } : {}),
});
const paragraph = (...content: ReturnType<typeof text>[]) => ({ type: "paragraph", content });
const heading = (value: string, level = 2) => ({ type: "heading", attrs: { level }, content: [text(value)] });
const item = (...content: ReturnType<typeof text>[]) => ({ type: "listItem", content: [paragraph(...content)] });
const bullets = (...content: ReturnType<typeof item>[]) => ({ type: "bulletList", content });
const numbers = (...content: ReturnType<typeof item>[]) => ({ type: "orderedList", content });
const quote = (value: string) => ({ type: "blockquote", content: [paragraph(text(value))] });
const image = (src: string, alt: string, caption: string) => ({ type: "image", attrs: { src, alt, caption } });

const slug = "google-ai-search-business-visibility-2027";
const body = {
  type: "doc",
  content: [
    paragraph(text("Google Search did not quietly add another dashboard. It changed what businesses can measure—and gave owners a clearer view of whether their work appears inside AI-powered search experiences.")),
    paragraph(text("On 1 December 2026, Google announced new reporting for clicks from AI features, grouped conversational queries and AI impression share. The update matters because people are no longer searching only with short keywords. They are asking longer, more specific questions and expecting a useful answer, evidence and a next step in one experience.")),
    paragraph(text("The opportunity is real. So is the risk of overreacting. "), text("There is no secret GEO switch, special AI schema or guaranteed shortcut", true), text(". Google’s own guidance says the foundations of helpful content, crawlability and trust still apply. What changes is how businesses turn those foundations into a clear, quotable point of view.")),

    heading("What changed this week"),
    bullets(
      item(text("AI-feature performance: ", true), text("Google says Search Console is beginning to show clicks and click-through rates from AI Overviews and AI Mode alongside impressions.")),
      item(text("Query groups: ", true), text("long, conversational searches can be organized into themes so publishers can understand the questions behind their visibility.")),
      item(text("AI impression share: ", true), text("sites will be able to see how frequently they appear for those grouped topics and where the conversation has room for growth.")),
      item(text("Audience signals: ", true), text("Google is combining Preferred Sources and Discover follows into Favorites, which can help a user see more from a source they deliberately chooses to follow.")),
      item(text("A wider discovery surface: ", true), text("Google is also bringing websites, social posts and video performance into a more connected measurement view.")),
    ),
    paragraph(text("These features are rolling out, so every account may not show every report immediately. But the direction is clear: visibility is becoming more conversational, multi-format and measurable.")),

    quote("The new search advantage is not publishing the most content. It is becoming the clearest, most credible source for a decision people are already trying to make."),

    heading("Why old keyword thinking is not enough"),
    paragraph(text("A traditional search might be “CRM software.” An AI-style search can be: “What is the best way for a 15-person clinic to automate appointment reminders without losing human control?” That question contains an industry, team size, workflow, risk and desired outcome.")),
    paragraph(text("Google says the average AI Mode query is much longer than a traditional search. Its systems may also fan one question out into related subqueries before constructing a response. A thin page repeating “best CRM software” cannot satisfy that journey. A useful page explains the decision, shows constraints, gives examples and helps the reader take the next step.")),

    image(
      "/images/google-ai-search-content-evidence.png",
      "An Indian business team turning customer questions and evidence into a useful content plan",
      "AI-search visibility starts with real customer questions, first-hand evidence and clear answers—not a new label for keyword stuffing.",
    ),

    heading("Seven moves businesses should make now"),
    numbers(
      item(text("Build around complete customer questions. ", true), text("Collect the questions heard in sales calls, WhatsApp conversations, support tickets and proposals. Publish answers that address context, trade-offs, price drivers, risks and the next step—not just a definition.")),
      item(text("Add first-hand proof. ", true), text("Show what was implemented, what changed, what did not work and what a buyer should expect. Original photographs, screenshots, named methods and verifiable case studies give an answer something worth citing.")),
      item(text("Make the business entity consistent. ", true), text("Keep the name, services, locations, contact details and responsible people aligned across the website, Business Profile, social pages and trusted directories. Contradictions weaken both customer confidence and machine understanding.")),
      item(text("Give every important page one clear job. ", true), text("Use a descriptive title, one focused heading, readable text, helpful images, relevant internal links and a genuine conversion path. Structured data should match what visitors can actually see.")),
      item(text("Publish in more than one useful format. ", true), text("A strong article can become a short video, a visual checklist and a concise social post. The goal is not duplication; it is making the same expertise understandable where different audiences discover it.")),
      item(text("Earn preference instead of chasing mentions. ", true), text("Invite readers to subscribe, follow or favorite only after delivering value. Repeat visitors and branded searches are stronger long-term assets than a temporary spike from an empty headline.")),
      item(text("Measure qualified outcomes. ", true), text("Watch AI-feature visibility when the reports reach your account, but connect it to engaged visits, enquiries, booked calls and revenue. An impression is useful evidence; it is not the business result.")),
    ),

    heading("What Google says you do not need"),
    paragraph(text("Google’s Search Central documentation is unusually direct: there are no extra technical requirements to appear as a supporting link in AI Overviews or AI Mode beyond being eligible for Google Search and snippets. It also says businesses do not need a special AI text file or a new form of schema markup.")),
    paragraph(text("That does not make technical SEO irrelevant. Pages still need to be crawlable, indexed, internally linked, fast enough to use and available as real text. High-quality images and videos can support the content, and structured data should accurately describe the visible page. The difference is that technical work creates eligibility; useful, trustworthy information earns attention.")),

    heading("The content that is most likely to travel"),
    bullets(
      item(text("A surprising, defensible insight based on real work—not an invented statistic.")),
      item(text("A practical framework a reader can apply or share with a colleague.")),
      item(text("A clear position on a current change, supported by primary sources.")),
      item(text("Evidence that only the author could provide: examples, screenshots, experiments or lessons.")),
      item(text("A headline that creates curiosity without making a promise the article cannot keep.")),
    ),
    paragraph(text("No publisher can promise virality. Distribution depends on timing, audience, platform behaviour and whether people genuinely find the work worth passing on. But this combination gives a piece a fair chance to earn search impressions, citations and shares without sacrificing credibility.")),

    heading("A 30-day AI-search plan"),
    heading("Week 1: listen", 3),
    paragraph(text("Export Search Console queries, review enquiry messages and ask sales or support staff for the questions that repeatedly slow a decision. Group them by the job the customer is trying to complete.")),
    heading("Week 2: prove", 3),
    paragraph(text("Choose one high-value question and gather first-hand evidence: a real example, process, comparison, photograph, result or failure. Confirm every claim before writing.")),
    heading("Week 3: publish", 3),
    paragraph(text("Create one definitive page with a direct answer, useful subheadings, original visuals, relevant internal links, responsible authorship and an honest next step. Do not split one good answer into ten weak city pages.")),
    heading("Week 4: distribute and learn", 3),
    paragraph(text("Share the strongest insight natively on the channels where customers already spend time. Watch impressions, query themes, engaged sessions and enquiries. Update the page when the evidence changes—not merely to refresh the date.")),

    heading("For small businesses, this is good news"),
    paragraph(text("Conversational search can reward specificity. A small business may never be the broadest authority on “automation,” but it can become an unusually useful source on automating fee reminders for a school, WhatsApp bookings for a clinic or order updates for a local restaurant.")),
    paragraph(text("That is the durable strategy: own a real problem, publish the clearest evidence and make the next step easy. A smaller organization can compete with a larger one when its experience is more relevant and its explanation is more helpful.")),

    heading("The bottom line"),
    paragraph(text("AI Search is not the end of SEO. It is a stronger test of whether a business has something clear, original and trustworthy to contribute.")),
    paragraph(text("Start with the questions customers actually ask. Answer them with proof. Keep the business consistent across the web. Measure real outcomes. "), text("The businesses that become part of the AI-search conversation will be the ones that deserve to be quoted", true), text("—not the ones that use the newest acronym most often.")),

    heading("Sources"),
    bullets(
      item(text("Google Search Central — How to be heard within the AI search conversation", false, "https://developers.google.com/search/blog/2026/12/the-ai-search-conversation")),
      item(text("Google — Build your audience and measure performance with new Search updates", false, "https://blog.google/products-and-platforms/products/search/discovery-updates-insights/")),
      item(text("Google Search Central — AI features and your website", false, "https://developers.google.com/search/docs/appearance/ai-features")),
      item(text("OpenAI — Introducing Businesses in ChatGPT", false, "https://openai.com/index/introducing-businesses-chatgpt/")),
    ),
  ],
};

async function publish() {
  const author = await db.author.findUnique({ where: { slug: "wetakefwd-editorial-team" } });
  const category = await db.category.findUnique({ where: { slug: "artificial-intelligence" } });
  if (!author || !category) throw new Error("Editorial author or Artificial Intelligence category is missing");

  const tagNames = ["AI search", "Google AI Mode", "SEO", "AEO", "Business visibility", "Content strategy"];
  const tags = await Promise.all(tagNames.map((name) => db.tag.upsert({
    where: { slug: name.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/(^-|-$)/g, "") },
    create: { name, slug: name.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/(^-|-$)/g, "") },
    update: { name },
  })));
  const existing = await db.article.findUnique({ where: { slug } });
  await db.article.updateMany({ where: { isFeatured: true, slug: { not: slug } }, data: { isFeatured: false } });
  const data = {
    title: "Google AI Search Changed: 7 Moves Businesses Should Make Now",
    subtitle: "New AI-search reporting makes visibility more measurable. Here is the practical playbook for earning citations, impressions and qualified attention.",
    summary: "Google has introduced new AI Search reporting for clicks, query groups and impression share. Learn the seven practical moves businesses should make now.",
    body: body as Prisma.InputJsonValue,
    coverImageUrl: "/images/google-ai-search-business-2027-cover.png",
    coverImageAlt: "Indian business owners studying an AI-powered search journey across a laptop and smartphone",
    status: "PUBLISHED" as const,
    isFeatured: true,
    publishedAt: existing?.publishedAt || new Date(),
    scheduledFor: null,
    seoTitle: "Google AI Search: 7 Moves Businesses Should Make Now",
    seoDescription: "Google's new AI Search reporting reveals clicks, query groups and impression share. Use this seven-step plan to improve business visibility in 2027.",
    canonicalOverride: null,
    sources: [
      { title: "How to be heard within the AI search conversation", url: "https://developers.google.com/search/blog/2026/12/the-ai-search-conversation" },
      { title: "Build your audience and measure performance with new Search updates", url: "https://blog.google/products-and-platforms/products/search/discovery-updates-insights/" },
      { title: "AI features and your website", url: "https://developers.google.com/search/docs/appearance/ai-features" },
      { title: "Introducing Businesses in ChatGPT", url: "https://openai.com/index/introducing-businesses-chatgpt/" },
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
