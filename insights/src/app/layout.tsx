import type { Metadata } from "next";
import { Inter, JetBrains_Mono, Newsreader } from "next/font/google";
import { SiteHeader } from "@/components/site-header";
import { SiteFooter } from "@/components/site-footer";
import { PUBLICATION_NAME, SITE_URL, TAGLINE } from "@/lib/site";
import { getSiteSettings } from "@/lib/settings";
import "./globals.css";

const inter = Inter({ subsets: ["latin"], weight: ["400", "500", "600"], variable: "--font-inter", display: "swap" });
const newsreader = Newsreader({ subsets: ["latin"], weight: ["400", "500"], style: ["normal", "italic"], variable: "--font-newsreader", display: "swap" });
const jetbrainsMono = JetBrains_Mono({ subsets: ["latin"], weight: ["400"], variable: "--font-mono", display: "swap" });
const themeScript = "try{var t=localStorage.getItem('insights-theme');document.documentElement.dataset.theme=t==='dark'?'dark':'light'}catch(e){document.documentElement.dataset.theme='light'}";

const baseMetadata: Metadata = {
  metadataBase: new URL(SITE_URL),
  title: { default: "Insights by WeTakeFwd | Technology & Innovation", template: "%s | Insights by WeTakeFwd" },
  description: "Explore technology, artificial intelligence, innovation and the ideas shaping the digital future.",
  applicationName: PUBLICATION_NAME,
  openGraph: { type: "website", siteName: PUBLICATION_NAME, title: PUBLICATION_NAME, description: TAGLINE, url: SITE_URL },
  twitter: { card: "summary_large_image", title: PUBLICATION_NAME, description: TAGLINE },
  icons: {
    icon: [
      { url: "/favicon.ico", type: "image/x-icon", sizes: "48x48" },
      { url: "/favicon-48x48.png", type: "image/png", sizes: "48x48" },
      { url: "/favicon-96x96.png", type: "image/png", sizes: "96x96" },
    ],
    shortcut: [{ url: "/favicon.ico", type: "image/x-icon" }],
    apple: [{ url: "/apple-touch-icon.png", type: "image/png", sizes: "180x180" }],
  },
  robots: { index: true, follow: true },
};

export async function generateMetadata(): Promise<Metadata> {
  const settings = await getSiteSettings();
  return { ...baseMetadata, title: { default: settings?.seoDefaultTitle || "Insights by WeTakeFwd | Technology & Innovation", template: `%s | ${settings?.publicationName || PUBLICATION_NAME}` }, description: settings?.seoDefaultDescription || baseMetadata.description, openGraph: { type: "website", siteName: settings?.publicationName || PUBLICATION_NAME, title: settings?.seoDefaultTitle || PUBLICATION_NAME, description: settings?.seoDefaultDescription || TAGLINE, url: SITE_URL } };
}

export default async function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  const settings = await getSiteSettings();
  const sameAs = [settings?.linkedinUrl, settings?.instagramUrl, settings?.xUrl].filter((value): value is string => Boolean(value));
  const organization = { "@context": "https://schema.org", "@type": "Organization", "@id": `${SITE_URL}/#publisher`, name: PUBLICATION_NAME, alternateName: "WeTakeFWD Insights", url: SITE_URL, logo: { "@type": "ImageObject", url: `${SITE_URL}/images/wetakefwd-mark.png` }, ...(sameAs.length ? { sameAs } : {}), parentOrganization: { "@type": "Organization", "@id": "https://www.wetakefwd.online/#organization", name: "WeTakeFWD", url: "https://www.wetakefwd.online" } };
  const website = { "@context": "https://schema.org", "@type": "WebSite", "@id": `${SITE_URL}/#website`, name: PUBLICATION_NAME, alternateName: "WeTakeFWD Insights", url: SITE_URL, description: settings?.seoDefaultDescription || TAGLINE, inLanguage: "en-IN", publisher: { "@id": `${SITE_URL}/#publisher` }, potentialAction: { "@type": "ReadAction", target: `${SITE_URL}/article/{article_slug}` } };
  return <html lang="en-IN" data-theme="light" suppressHydrationWarning><head><script dangerouslySetInnerHTML={{ __html: themeScript }} /></head><body className={`${inter.variable} ${newsreader.variable} ${jetbrainsMono.variable}`}><a className="skip-link" href="#main-content">Skip to content</a><SiteHeader logoUrl={settings?.logoUrl} /><main id="main-content">{children}</main><SiteFooter logoUrl={settings?.logoUrl} /><script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify([organization, website]).replace(/</g, "\\u003c") }} /></body></html>;
}
