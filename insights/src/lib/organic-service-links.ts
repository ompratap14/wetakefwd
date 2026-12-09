type ServiceLink = { path: string; label: string };

const whatsapp: ServiceLink = { path: "/services/whatsapp-crm-automation", label: "WhatsApp and CRM automation" };
const automation: ServiceLink = { path: "/ai-automation-services-india", label: "AI automation services in India" };
const audit: ServiceLink = { path: "/#contact", label: "Request a free workflow audit" };
const agents: ServiceLink = { path: "/ai-agent-development", label: "AI agent development" };
const gurgaon: ServiceLink = { path: "/ai-agency-gurgaon", label: "Scope an AI automation pilot for a Gurgaon team" };
const calculator: ServiceLink = { path: "/tools/automation-opportunity-calculator", label: "Calculate automation costs and savings" };
const education: ServiceLink = { path: "/school-website-development/etah", label: "See school website development in Etah" };

const linksBySlug = new Map<string, readonly ServiceLink[]>([
  ["building-ai-for-small-town-india", [whatsapp, education]],
  ["whatsapp-business-api-india-pricing-setup", [whatsapp]],
  ["whatsapp-automations-small-business-start-first", [whatsapp, audit]],
  ["ai-automation-for-business-where-to-start", [automation, audit]],
  ["30-minute-automation-audit-first-workflow", [audit, calculator]],
  ["ai-agents-for-small-business-india", [agents]],
  ["ai-automation-cost-india-2027-pricing-roi-guide", [calculator, automation, gurgaon]],
  ["ai-voice-agents-business-india-cost-guide", [agents]],
  ["ai-for-business-use-cases", [automation, calculator]],
  ["ai-automation-examples-by-industry", [automation]],
  ["ai-automation-small-business-workflows", [automation, whatsapp]],
  ["ai-automation-implementation-mistakes", [automation, audit]],
]);

export function organicServiceLinks(slug: string) {
  return (linksBySlug.get(slug) ?? []).map(({ path, label }) => ({
    href: `https://www.wetakefwd.online${path}`,
    label,
  }));
}
