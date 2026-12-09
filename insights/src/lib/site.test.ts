import { describe, expect, it } from "vitest";
import { absoluteMediaUrl, absoluteUrl, categoryDefinitions, coverImageSource, safeExternalUrl, slugify } from "./site";
describe("publication URLs", () => {
  it("creates stable article slugs", () => expect(slugify("AI & the Future: What's Next? ")).toBe("ai-the-future-what-s-next"));
  it("keeps eight distinct editorial categories", () => expect(new Set(categoryDefinitions.map((item) => item.slug)).size).toBe(8));
  it("rejects unsafe external schemes", () => { expect(safeExternalUrl("javascript:alert(1)")).toBeNull(); expect(safeExternalUrl("https://example.com")).toBe("https://example.com/"); });
  it("builds canonical URLs", () => expect(absoluteUrl("/technology")).toMatch(/^https:\/\/[^/]+\/technology$/));
  it("loads static covers locally without changing other image hosts", () => {
    expect(coverImageSource(absoluteUrl("/images/dec-2026-guides/cover.webp"))).toBe("/images/dec-2026-guides/cover.webp");
    expect(coverImageSource("/images/cover.webp")).toBe("/images/cover.webp");
    expect(coverImageSource("https://cdn.example.com/images/cover.webp")).toBe("https://cdn.example.com/images/cover.webp");
    expect(coverImageSource(absoluteUrl("/article/example"))).toBe(absoluteUrl("/article/example"));
  });
  it("makes local article images absolute", () => expect(absoluteMediaUrl("/images/cover.png")).toMatch(/^https:\/\/[^/]+\/images\/cover\.png$/));
});
