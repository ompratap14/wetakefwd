import { describe, expect, it } from "vitest";
import { organicServiceLinks } from "./organic-service-links";

describe("organic service links", () => {
  it("connects the small-town story to the relevant school and WhatsApp pages", () => {
    expect(organicServiceLinks("building-ai-for-small-town-india").map((link) => link.href)).toEqual([
      "https://www.wetakefwd.online/services/whatsapp-crm-automation",
      "https://www.wetakefwd.online/school-website-development/etah",
    ]);
  });
  it("keeps pricing readers connected to the calculator and Gurgaon pilot page", () => {
    expect(organicServiceLinks("ai-automation-cost-india-2027-pricing-roi-guide").map(({ href }) => href)).toEqual([
      "https://www.wetakefwd.online/tools/automation-opportunity-calculator",
      "https://www.wetakefwd.online/ai-automation-services-india",
      "https://www.wetakefwd.online/ai-agency-gurgaon",
    ]);
  });
  it("does not display unrelated service links on unmapped articles", () => {
    expect(organicServiceLinks("unmapped")).toEqual([]);
    expect(organicServiceLinks("constructor")).toEqual([]);
  });
});
