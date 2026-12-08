import { describe, expect, it } from "vitest";
import { organicServiceLinks } from "./organic-service-links";

describe("organic service links", () => {
  it("connects the small-town story to the relevant school and WhatsApp pages", () => {
    expect(organicServiceLinks("building-ai-for-small-town-india").map((link) => link.href)).toEqual([
      "https://www.wetakefwd.online/services/whatsapp-crm-automation",
      "https://www.wetakefwd.online/school-website-development/etah",
    ]);
  });
  it("does not display unrelated service links on unmapped articles", () => {
    expect(organicServiceLinks("unmapped")).toEqual([]);
    expect(organicServiceLinks("constructor")).toEqual([]);
  });
});
