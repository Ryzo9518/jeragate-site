const { test, expect } = require("@playwright/test");

const WIDTHS = [360, 390, 768, 1024, 1366, 1920];
const PAGES = ["/", "/checklist/"];

async function overflow(page) {
  return page.evaluate(() => {
    const doc = document.documentElement;
    return {
      scrollWidth: Math.max(doc.scrollWidth, document.body.scrollWidth),
      clientWidth: doc.clientWidth,
    };
  });
}

test.describe("layout", () => {
  for (const path of PAGES) {
    for (const width of WIDTHS) {
      test(`${path} has no horizontal overflow at ${width}px`, async ({ page }) => {
        await page.setViewportSize({ width, height: 900 });
        await page.goto(path, { waitUntil: "networkidle" });
        const { scrollWidth, clientWidth } = await overflow(page);
        expect(scrollWidth, `${path} overflow at ${width}`).toBeLessThanOrEqual(clientWidth + 1);
      });
    }
  }
});

test.describe("tap targets and type", () => {
  test("interactive controls are at least 44px tall on a 390px screen", async ({ page }) => {
    await page.setViewportSize({ width: 390, height: 844 });
    await page.goto("/", { waitUntil: "networkidle" });
    const small = await page.evaluate(() => {
      const nodes = [...document.querySelectorAll("a, button, summary, label.tick, .opts span, .nav-toggle")];
      return nodes
        .filter((el) => {
          const s = getComputedStyle(el);
          if (s.display === "none" || s.visibility === "hidden") return false;
          const r = el.getBoundingClientRect();
          return r.width > 0 && r.height > 0 && r.height < 44;
        })
        .map((el) => `${el.tagName} ${el.textContent.trim().slice(0, 40)} h=${el.getBoundingClientRect().height}`);
    });
    expect(small, small.join("\n")).toEqual([]);
  });

  test("body type stays readable", async ({ page }) => {
    await page.setViewportSize({ width: 360, height: 800 });
    await page.goto("/", { waitUntil: "networkidle" });
    const size = await page.evaluate(() => parseFloat(getComputedStyle(document.body).fontSize));
    expect(size).toBeGreaterThanOrEqual(16);
  });
});

test.describe("links and buttons", () => {
  test("every internal link and CTA resolves", async ({ page, request }) => {
    const seen = new Set();
    for (const path of PAGES) {
      await page.goto(path, { waitUntil: "domcontentloaded" });
      const hrefs = await page.$$eval("a[href]", (as) => as.map((a) => a.getAttribute("href")));
      for (const href of hrefs) {
        if (!href || href.startsWith("mailto:") || href.startsWith("tel:")) continue;
        if (href.startsWith("http") && !href.startsWith("https://jeragate.co.za")) {
          const res = await request.get(href, { maxRedirects: 5, timeout: 15000 }).catch(() => null);
          expect(res, `external ${href}`).toBeTruthy();
          expect(res.status(), `external ${href}`).toBeLessThan(400);
          continue;
        }
        const url = new URL(href, "http://127.0.0.1:8080" + path);
        if (url.origin !== "http://127.0.0.1:8080") continue;
        const key = url.pathname + url.search;
        if (seen.has(key + url.hash)) continue;
        seen.add(key + url.hash);
        const res = await request.get(key);
        expect(res.status(), `${href} from ${path}`).toBeLessThan(400);
        if (url.hash) {
          await page.goto(key, { waitUntil: "domcontentloaded" });
          const id = url.hash.slice(1);
          const found = await page.locator(`[id="${id.replace(/"/g, "")}"]`).count();
          expect(found, `missing anchor ${url.hash} on ${key}`).toBeGreaterThan(0);
        }
      }
    }
  });

  test("header, quote, checklist and form controls work", async ({ page }) => {
    await page.setViewportSize({ width: 390, height: 844 });
    await page.goto("/", { waitUntil: "networkidle" });

    await page.getByRole("button", { name: "Menu" }).click();
    await expect(page.locator("#site-nav")).toHaveClass(/is-open/);
    await page.getByRole("link", { name: "Prices" }).click();
    await expect(page.locator("#price")).toBeVisible();

    await page.getByLabel("Sage Accounting").check();
    await expect(page.locator("[data-price]")).toHaveText("R45,000");
    await page.getByLabel("Yes").check();
    await expect(page.locator("[data-price]")).toHaveText("R125,000");
    await page.getByRole("link", { name: "Ask for this quote" }).click();
    await expect(page.locator("#contact")).toBeVisible();

    await page.getByRole("button", { name: "Send" }).click();
    await expect(page.locator("[data-summary]")).toBeVisible();

    await page.goto("/checklist/", { waitUntil: "networkidle" });
    await page.getByRole("button", { name: "Print or save as PDF" }).waitFor();
    await page.locator(".tick input").first().check();
    await expect(page.locator("#done")).toHaveText("1 of 29 done");
    await page.getByRole("link", { name: "See your price" }).click();
    await expect(page).toHaveURL(/#price/);
  });
});

test("SEO files and key facts are present", async ({ request, page }) => {
  for (const path of ["/robots.txt", "/sitemap.xml", "/llms.txt", "/assets/tokens.css"]) {
    const res = await request.get(path);
    expect(res.status(), path).toBe(200);
  }
  const robots = await (await request.get("/robots.txt")).text();
  for (const bot of ["GPTBot", "ClaudeBot", "PerplexityBot", "Google-Extended"]) {
    expect(robots).toContain(bot);
  }
  await page.goto("/");
  await expect(page.locator("h1")).toContainText("R0.00");
  await expect(page.locator("body")).toContainText("R45,000");
  await expect(page.locator("body")).toContainText("R95,000");
  await expect(page.locator("body")).toContainText("R125,000");
  await expect(page.locator("body")).toContainText("20,710");
  const ld = await page.$$eval('script[type="application/ld+json"]', (nodes) => nodes.map((n) => n.textContent).join("\n"));
  expect(ld).toContain("ProfessionalService");
  expect(ld).toContain("FAQPage");
  expect(ld).toContain("45000");
});
