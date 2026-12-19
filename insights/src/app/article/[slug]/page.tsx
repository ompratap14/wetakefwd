import type { Metadata } from "next";
import Image from "next/image";
import Link from "next/link";
import { notFound } from "next/navigation";
import { ArticleCard } from "@/components/article-card";
import { FieldNote } from "@/components/field-note";
import { CategoryTag } from "@/components/category-tag";
import { CoverImage } from "@/components/cover-image";
import { NewsletterSection } from "@/components/newsletter-section";
import { ReadingProgress } from "@/components/reading-progress";
import { ArticleContent, plainText } from "@/lib/article-content";
import { articleBySlug, latestArticles } from "@/lib/queries";
import { organicServiceLinks } from "@/lib/organic-service-links";
import { absoluteMediaUrl, absoluteUrl, formatDate, safeExternalUrl } from "@/lib/site";

export const dynamic = "force-dynamic";
type Props = { params: Promise<{ slug: string }> };

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const article = await articleBySlug((await params).slug);
  if (!article) return {};
  const title = article.seoTitle || article.title;
  const description = article.seoDescription || article.summary;
  const canonical = safeExternalUrl(article.canonicalOverride) || absoluteUrl(`/article/${article.slug}`);
  const image = absoluteMediaUrl(article.coverImageUrl);
  const keywords = article.articleTags.map(({ tag }) => tag.name);
  return { title, description, keywords, authors: [{ name: article.author.name, url: absoluteUrl(`/author/${article.author.slug}`) }], alternates: { canonical }, robots: { index: true, follow: true, googleBot: { index: true, follow: true, "max-image-preview": "large", "max-snippet": -1, "max-video-preview": -1 } }, openGraph: { type: "article", title, description, url: canonical, siteName: "Insights by WeTakeFwd", publishedTime: article.publishedAt?.toISOString(), modifiedTime: article.updatedAt.toISOString(), section: article.category.name, tags: keywords, authors: [article.author.name], images: image ? [{ url: image, alt: article.coverImageAlt || title }] : [] }, twitter: { card: "summary_large_image", title, description, images: image ? [image] : [] } };
}

export default async function ArticlePage({ params }: Props) {
  const article = await articleBySlug((await params).slug);
  if (!article) notFound();
  const related = (await latestArticles(4, 0, article.categoryId)).filter((item) => item.id !== article.id).slice(0, 3);
  const canonical = safeExternalUrl(article.canonicalOverride) || absoluteUrl(`/article/${article.slug}`);
  const serviceLinks = organicServiceLinks(article.slug);
  const readingTime = Math.max(1, Math.ceil(plainText(article.body).split(/\s+/).length / 220));
  const wordCount = plainText(article.body).trim().split(/\s+/).filter(Boolean).length;
  const isEditorialTeam = article.author.slug === "wetakefwd-editorial-team";
  const sourceCitations = Array.isArray(article.sources) ? article.sources.flatMap((source) => typeof source === "object" && source !== null && "url" in source && typeof source.url === "string" && safeExternalUrl(source.url) ? [safeExternalUrl(source.url)!] : []) : [];
  const schema = { "@context": "https://schema.org", "@type": "BlogPosting", "@id": `${canonical}#article`, headline: article.title, description: article.summary, datePublished: article.publishedAt?.toISOString(), dateModified: article.updatedAt.toISOString(), inLanguage: "en-IN", articleSection: article.category.name, keywords: article.articleTags.map(({ tag }) => tag.name), about: article.articleTags.map(({ tag }) => ({ "@type": "Thing", name: tag.name })), wordCount, timeRequired: `PT${readingTime}M`, isAccessibleForFree: true, author: { "@type": isEditorialTeam ? "Organization" : "Person", "@id": `${absoluteUrl(`/author/${article.author.slug}`)}#author`, name: article.author.name, url: absoluteUrl(`/author/${article.author.slug}`) }, publisher: { "@id": `${absoluteUrl("")}#publisher` }, isPartOf: { "@id": `${absoluteUrl("")}#website` }, mainEntityOfPage: { "@type": "WebPage", "@id": canonical }, ...(sourceCitations.length ? { citation: sourceCitations } : {}), image: absoluteMediaUrl(article.coverImageUrl) ? { "@type": "ImageObject", url: absoluteMediaUrl(article.coverImageUrl), caption: article.coverImageAlt || article.title } : undefined };
  const breadcrumbSchema = { "@context": "https://schema.org", "@type": "BreadcrumbList", itemListElement: [{ "@type": "ListItem", position: 1, name: "Home", item: absoluteUrl("") }, { "@type": "ListItem", position: 2, name: article.category.name, item: absoluteUrl(`/${article.category.slug}`) }, { "@type": "ListItem", position: 3, name: article.title, item: canonical }] };

  return <>
    <ReadingProgress />
    <article>
      <header className="article-head"><div className="article-head-inner">
        <CategoryTag name={article.category.name} slug={article.category.slug} />
        <h1>{article.title}</h1>
        <p className="article-dek">{article.subtitle || article.summary}</p>
        <div className="article-byline"><span className={`author-avatar${isEditorialTeam ? " brand-author-avatar" : ""}`}>{isEditorialTeam ? <Image src="/images/wetakefwd-mark.png" width={44} height={44} alt="WeTakeFwd" /> : article.author.photoUrl ? <Image src={article.author.photoUrl} width={44} height={44} alt="" /> : article.author.name.slice(0, 1).toUpperCase()}</span><div><Link href={`/author/${article.author.slug}`}>{article.author.name}</Link><span>{formatDate(article.publishedAt)} · {readingTime} min read</span></div></div>
      </div></header>

      <figure className="article-cover"><CoverImage article={article} priority linked={false} sizes="(max-width: 1100px) 100vw, 1100px" />{article.coverImageAlt && <figcaption>{article.coverImageAlt}</figcaption>}</figure>

      <div className="article-body-shell"><div className="key-takeaways"><strong>KEY TAKEAWAYS</strong><p>{article.summary}</p></div>
        <FieldNote slug={article.slug} />
        <ArticleContent body={article.body} />
        {article.slug === "ai-automation-cost-india-2027-pricing-roi-guide" && <aside className="article-end" aria-labelledby="customer-communication-budget">
          <h2 id="customer-communication-budget">What does customer communication automation cost?</h2>
          <p>Compare quote line items before comparing totals. For a first pilot, you might connect a website form and one shared inbox to the CRM, with a person reviewing unusual requests. Ask for separate prices for adding WhatsApp or voice, using AI to interpret messages, and providing support after launch.</p>
          <p>Illustrative budget, not a quote: ₹1,20,000 for setup plus ₹15,000 a month for support and software is ₹3,00,000 in year one, before taxes and any messaging charges billed separately. At 500 enquiries a month and six minutes saved on each, that frees 50 hours per month before review time. If review takes 10 hours a month and staff time costs ₹500 per hour, the remaining 40 hours are worth about ₹2,40,000 a year in staff capacity. On those assumptions, time savings alone don’t cover the first year; narrow the pilot or test whether faster replies produce measurable additional sales.</p>
          <p><a href="https://www.wetakefwd.online/tools/automation-pilot-worksheet">Use the free automation pilot worksheet</a> to record your own volume, review time and success criteria before getting quotes.</p>
        </aside>}
        {Array.isArray(article.sources) && article.sources.length > 0 && <div className="article-end"><h3>Sources &amp; further reading</h3><ol>{article.sources.filter((source): source is { title: string; url: string } => typeof source === "object" && source !== null && "title" in source && "url" in source).map((source) => <li key={source.url}><a href={safeExternalUrl(source.url) || "#"} target="_blank" rel="noopener noreferrer">{source.title}</a></li>)}</ol></div>}
        <div className="author-bio"><span className={`author-avatar${isEditorialTeam ? " brand-author-avatar" : ""}`}>{isEditorialTeam ? <Image src="/images/wetakefwd-mark.png" width={44} height={44} alt="WeTakeFwd" /> : article.author.photoUrl ? <Image src={article.author.photoUrl} width={44} height={44} alt="" /> : article.author.name.slice(0, 1).toUpperCase()}</span><div><h3>About {article.author.name}</h3><p>{article.author.bio}</p><Link href={`/author/${article.author.slug}`}>More from this author →</Link></div></div>
        {serviceLinks.length > 0 && <aside className="article-end" aria-label="Practical next steps from WeTakeFWD"><h3>Put this into practice</h3><ul>{serviceLinks.map(({ href, label }) => <li key={href}><a href={href}>{label}</a></li>)}</ul></aside>}
        <NewsletterSection compact />
      </div>
    </article>

    {related.length > 0 && <section className="publication-section related-section"><div className="page-width"><div className="editorial-heading"><h2>Keep reading</h2><Link href={`/${article.category.slug}`}>More in {article.category.name} →</Link></div><div className="article-grid">{related.map((item) => <ArticleCard article={item} key={item.id} />)}</div></div></section>}
    <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify([schema, breadcrumbSchema]).replace(/</g, "\\u003c") }} />
  </>;
}
