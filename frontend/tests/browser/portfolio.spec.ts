import { createRequire } from "node:module";
import { test, expect } from "@playwright/test";
import products from "../../src/data/products.json" with { type: "json" };

const collectionMessage = "Our demo currently covers six curated food products. Choose a food from our pantry to explore its ingredients, allergens and nutrition.";
const pantryNames = ["Choco Crunch Cereal", "Classic Potato Chips", "Instant Chicken Noodles", "Orange Fruit Drink", "Oat and Honey Biscuits", "Creamy Chocolate Spread"];
async function prepareScreenshot(page: import("@playwright/test").Page) {
  await page.evaluate(() => document.fonts.ready);
  await page.locator("img").evaluateAll(images => Promise.all(images.map(image => (image as HTMLImageElement).decode())));
  expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBeTruthy();
}

async function checkAccessibility(page: import("@playwright/test").Page) {
  const require = createRequire(import.meta.url);
  await page.addScriptTag({ path: require.resolve("axe-core/axe.min.js") });
  const violations = await page.evaluate(async () => {
    const axe = (window as unknown as { axe: { run: () => Promise<{ violations: { id: string; impact: string; nodes: { target: string[]; failureSummary: string }[] }[] }> } }).axe;
    return (await axe.run()).violations.map(violation => ({ id: violation.id, impact: violation.impact, nodes: violation.nodes.map(node => ({ target: node.target, failure: node.failureSummary })) }));
  });
  expect(violations).toEqual([]);
}

test("exact home composition, fonts, photography, navigation and accessibility", async ({ page, baseURL }, info) => {
  const external: string[] = [];
  page.on("request", request => {
    if (!request.url().startsWith(new URL(baseURL!).origin) && !request.url().startsWith("data:")) external.push(request.url());
  });
  await page.goto("/");
  await expect(page.getByRole("heading", { level: 1 })).toHaveText("Good food starts with knowing what's inside.");
  await expect(page.locator(".editorial-hero .eyebrow")).toHaveText("YOUR EVERYDAY FOOD COMPANION");
  await expect(page.locator(".brand span")).toHaveText("foodguard.");
  await expect(page.locator(".editorial-hero > p")).toHaveText("Explore the ingredients, allergens and nutritional information of foods in our curated pantry.");
  await expect(page.getByRole("textbox", { name: "Search a food or ask a question", exact: true })).toHaveAttribute("placeholder", "Ask about a food from our pantry...");
  await expect(page.locator(".pantry-guidance > p")).toHaveText("Choose any of the six foods in our pantry or ask a question about its ingredients, allergens or nutrition.");
  await expect(page.locator(".brand-symbol")).toHaveAttribute("src", "/logo.svg");
  const logo = await (await page.request.get("/logo.svg")).text();
  const faviconPath = await page.locator('link[rel="icon"]').first().getAttribute("href");
  expect(await (await page.request.get(faviconPath!)).text()).toBe(logo);
  expect(logo).toContain('stroke="#58774A"');
  expect(logo).not.toContain("<rect");
  await expect(page.locator("main > section")).toHaveClass(["editorial-hero wrap", "wrap home-search", "wrap spotlight-section", "wrap pantry-section"]);
  await expect(page.locator(".topic-chips button")).toHaveText(["Allergens", "Ingredients", "Sugar & salt", "Additives"]);
  await expect(page.locator(".pantry-grid h3")).toHaveText(pantryNames);
  await expect(page.locator(".pantry-grid .product-category")).toHaveText(["Breakfast cereal", "Snacks", "Instant meals", "Beverages", "Biscuits", "Spreads"]);
  await expect(page.locator(".spotlight")).toContainText("Contains hazelnuts, milk and soy");
  await expect(page.locator(".spotlight-nutrition strong")).toHaveText("56 g");
  await expect(page.locator(".demo-notice")).toBeVisible();
  await page.keyboard.press("Tab");
  await expect(page.getByText("Skip to content")).toBeFocused();
  await page.keyboard.press("Enter");
  await page.getByRole("heading", { level: 1 }).click();
  await page.getByRole("button", { name: "Open menu" }).click();
  await expect(page.getByRole("navigation", { name: "More navigation" })).toBeVisible();
  await page.keyboard.press("Escape");
  await expect(page.getByRole("button", { name: "Open menu" })).toBeFocused();
  await page.getByRole("heading", { level: 1 }).click();
  await prepareScreenshot(page);
  expect(await page.evaluate(() => getComputedStyle(document.body).backgroundColor)).toBe("rgb(250, 248, 241)");
  expect(await page.evaluate(() => getComputedStyle(document.body).fontFamily)).toContain("DM Sans");
  expect(await page.locator("h1").evaluate(element => getComputedStyle(element).fontFamily)).toContain("Playfair Display");
  expect(await page.evaluate(() => document.fonts.check('400 16px "Playfair Display"') && document.fonts.check('400 16px "DM Sans"'))).toBeTruthy();
  for (const photo of await page.locator(".pantry-product-photo").all()) {
    const bounds = await photo.boundingBox();
    expect(Math.abs(bounds!.width - bounds!.height)).toBeLessThan(1);
  }
  await page.screenshot({ path: `../docs/screenshots/${process.env.FOODGUARD_PUBLIC_URL ? "public-" : ""}${info.project.name}-home.png`, fullPage: true });
  await checkAccessibility(page);
  await page.locator(".spotlight").click();
  await expect(page.getByRole("heading", { level: 1 })).toHaveText("Creamy Chocolate Spread");
  await page.goto("/");
  await page.locator(".footer").getByRole("link", { name: "Behind the AI" }).click();
  await expect(page.getByRole("heading", { name: "From question to evidence." })).toBeVisible();
  await page.getByRole("link", { name: "Inspect the evaluation methodology" }).click();
  await expect(page.getByRole("heading", { name: "Trust is built with tests." })).toBeVisible();
  expect(external).toEqual([]);
});

test("all six product pages preserve dataset facts and source references", async ({ page }, info) => {
  for (const p of products) {
    await page.goto("/");
    await page.locator(".pantry-grid a").filter({ has: page.getByRole("heading", { name: p.product_name, exact: true }) }).click();
    await expect(page.getByRole("heading", { level: 1 })).toHaveText(p.product_name);
    await expect(page.locator(".nutrition-rail")).toContainText(p.nutrition_per_100ml ? "100 ml" : "100 g");
    const facts = p.nutrition_per_100g ?? p.nutrition_per_100ml!;
    await expect(page.locator(".nutrition-rail dd")).toHaveText(Object.entries(facts).map(([key, value]) => `${value} ${key.endsWith("kcal") ? "kcal" : "g"}`));
    await expect(page.locator(".declared")).toHaveText(p.allergens.join(", ") || "None listed");
    await expect(page.locator(".allergen-columns > div").last()).toContainText(p.may_contain.join(", ") || "No may-contain warnings listed");
    await expect(page.locator(".ingredient-list li")).toHaveCount(p.ingredients.split(", ").length);
    await expect(page.locator("#sources")).toContainText(p.id);
    await expect(page.locator(".product-stage .demo-notice")).toContainText("Synthetic product data");
    await prepareScreenshot(page);
  }
  await page.goto("/products/food-002/");
  await prepareScreenshot(page);
  await page.screenshot({ path: `../docs/screenshots/${process.env.FOODGUARD_PUBLIC_URL ? "public-" : ""}${info.project.name}-product.png`, fullPage: true });
  await checkAccessibility(page);
});

test("keyword results are immediate, above the fold and clear back to the homepage", async ({ page }, info) => {
  await page.goto("/");
  const search = page.getByRole("textbox", { name: "Search a food or ask a question", exact: true });
  await search.fill("chips");
  await expect(page.locator(".editorial-hero")).toHaveCount(0);
  await expect(page.locator(".spotlight-section")).toHaveCount(0);
  await expect(page.getByRole("heading", { level: 1 })).toHaveText('Results for “chips”');
  await expect(page.getByRole("status")).toHaveText("1 matching product");
  await expect(page.locator(".search-product-body h2")).toHaveText("Classic Potato Chips");
  await expect(page.locator(".search-ingredients")).toContainText("Potatoes, sunflower oil, salt");
  await expect(page.locator(".search-allergens")).toContainText("Declared allergensNone listed");
  await expect(page.locator(".search-allergens")).toContainText("May containMilk");
  await expect(page.locator(".search-nutrition")).toContainText("Sugar per 100 g0.5 g");
  await expect(page.locator(".search-nutrition")).toContainText("Salt per 100 g1.5 g");
  const firstTitle = await page.locator(".search-product-body h2").boundingBox();
  expect(firstTitle!.y + firstTitle!.height).toBeLessThan(page.viewportSize()!.height);
  expect(await page.evaluate(() => scrollY)).toBe(0);
  expect(new URL(page.url()).hash).toBe("");
  await prepareScreenshot(page);
  await page.screenshot({ path: `../docs/screenshots/${process.env.FOODGUARD_PUBLIC_URL ? "public-" : ""}${info.project.name}-search-chips.png`, fullPage: true });
  await checkAccessibility(page);

  await search.fill("chocolate");
  await expect(page.getByRole("status")).toHaveText("2 matching products");
  await expect(page.locator(".search-product-grid h2")).toHaveText(["Choco Crunch Cereal", "Creamy Chocolate Spread"]);
  await prepareScreenshot(page);
  await page.screenshot({ path: `../docs/screenshots/${process.env.FOODGUARD_PUBLIC_URL ? "public-" : ""}${info.project.name}-search-chocolate.png`, fullPage: true });

  await search.fill("unknown product");
  await expect(page.getByRole("status")).toHaveText("0 matching products");
  await expect(page.getByRole("heading", { name: "No products found." })).toBeVisible();
  await expect(page.locator(".spotlight")).toHaveCount(0);
  await expect(page.locator(".search-empty")).toContainText(collectionMessage);
  await expect(page.getByRole("navigation", { name: "Pantry product suggestions" }).getByRole("link")).toHaveCount(6);
  await page.getByRole("button", { name: "Explore the pantry", exact: true }).click();
  await expect(search).toHaveValue("");
  await expect(page.locator(".editorial-hero")).toBeVisible();
  await expect(page.locator(".spotlight")).toBeVisible();
  await expect(page.locator("#pantry .pantry-product")).toHaveCount(6);
  await search.fill("chips");
  await page.getByRole("button", { name: "Clear search", exact: true }).click();
  await expect(page.locator(".editorial-hero")).toBeVisible();
  await expect(search).toBeFocused();
  await search.fill("chips");
  await search.fill("");
  await expect(page.locator(".spotlight")).toBeVisible();
});

test("natural questions and follow-ups stay in the compact results experience", async ({ page }, info) => {
  await page.goto("/");
  const search = page.getByRole("textbox", { name: "Search a food or ask a question", exact: true });
  await search.fill("Do chips contain milk?");
  await page.getByRole("button", { name: "Ask FoodGuard", exact: true }).click();
  await expect(page.locator(".food-answer")).toContainText("Declared allergens: None listed");
  await expect(page.locator(".food-answer")).toContainText("May contain: Milk");
  await expect(page.locator(".food-answer .answer-source")).toHaveAttribute("href", "/products/food-004/#sources");
  await expect(page.locator(".search-product-body h2")).toHaveText("Classic Potato Chips");
  await expect(page.locator(".editorial-hero")).toHaveCount(0);
  await expect(page.locator(".spotlight")).toHaveCount(0);
  const answerTitle = await page.locator(".food-answer h2").boundingBox();
  expect(answerTitle!.y + answerTitle!.height).toBeLessThan(page.viewportSize()!.height);
  await prepareScreenshot(page);
  await page.screenshot({ path: `../docs/screenshots/${process.env.FOODGUARD_PUBLIC_URL ? "public-" : ""}${info.project.name}-search-answer.png`, fullPage: true });
  await checkAccessibility(page);
  await page.getByRole("button", { name: "What about sugar?", exact: true }).click();
  await expect(page.locator(".food-answer")).toContainText("sugar: 0.5 g");
  await expect(page.locator(".food-answer")).toContainText("salt: 1.5 g");
  await expect.poll(async () => {
    const bounds = await page.locator(".food-answer h2").boundingBox();
    return !!bounds && bounds.y >= 0 && bounds.y + bounds.height < page.viewportSize()!.height;
  }).toBeTruthy();
  expect(new URL(page.url()).hash).toBe("");
  await expect(page.locator(".search-history summary")).toHaveText("Earlier questions (1)");
  await search.fill("Does Unknown Brand Chips contain milk?");
  await page.getByRole("button", { name: "Ask FoodGuard", exact: true }).click();
  await expect(page.locator(".food-answer")).toContainText(collectionMessage);
  const suggestions = page.locator(".food-answer").getByRole("navigation", { name: "Pantry product suggestions" });
  await expect(suggestions.getByRole("link")).toHaveCount(6);
  await prepareScreenshot(page);
  await page.screenshot({ path: `../docs/screenshots/${process.env.FOODGUARD_PUBLIC_URL ? "public-" : ""}${info.project.name}-pantry-suggestions.png`, fullPage: true });
  await checkAccessibility(page);
  await expect(page.locator(".search-product-card")).toHaveCount(0);
  await suggestions.getByRole("link", { name: "Classic Potato Chips", exact: true }).click();
  await expect(page.getByRole("heading", { level: 1 })).toHaveText("Classic Potato Chips");
  await page.goto("/");
  await search.fill("Do chips contain milk?");
  await page.getByRole("button", { name: "Ask FoodGuard", exact: true }).click();
  await page.getByRole("button", { name: "Clear search", exact: true }).click();
  await page.waitForTimeout(250); // A cleared pending answer must not restore the results state.
  await expect(page.locator(".editorial-hero")).toBeVisible();
  await expect(page.locator(".food-answer")).toHaveCount(0);
  expect(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth)).toBeTruthy();
});

test("topic chips, per-100-ml nutrition and separate developer insights still work", async ({ page }) => {
  await page.goto("/");
  await page.getByRole("button", { name: "Allergens", exact: true }).click();
  await expect(page.locator(".food-answer")).toContainText("Hazelnuts, Milk, Soy");
  await page.getByRole("button", { name: "Ingredients", exact: true }).click();
  await expect(page.locator(".food-answer")).toContainText("Ingredients: Sugar, palm oil, hazelnuts");
  await page.getByRole("button", { name: "Sugar & salt", exact: true }).click();
  await expect(page.locator(".food-answer")).toContainText("sugar: 56 g");
  await page.getByRole("button", { name: "Additives", exact: true }).click();
  await expect(page.locator(".food-answer")).toContainText("Additives: E322");
  await expect(page.locator("main")).not.toContainText("MCP");
  await page.locator(".footer").getByRole("link", { name: "Behind the AI" }).click();
  await expect(page.locator(".demo-insights")).toContainText("validated");
  await expect(page.locator(".demo-insights")).toContainText("food-002");
  await page.goto("/products/food-003/");
  await page.getByRole("button", { name: "Sugar & salt", exact: true }).click();
  await expect(page.locator(".food-answer")).toContainText("Nutrition per 100 ml");
  await page.goto("/");
  const search = page.getByRole("textbox", { name: "Search a food or ask a question", exact: true });
  await search.fill("orange");
  await expect(page.locator(".search-nutrition")).toContainText("Sugar per 100 ml11 g");
  await expect(page.locator(".search-nutrition")).toContainText("Salt per 100 ml0.02 g");
});

test("public demo works offline without an inference API", async ({ page, context }) => {
  await page.goto("/");
  await prepareScreenshot(page);
  await context.setOffline(true);
  const search = page.getByRole("textbox", { name: "Search a food or ask a question", exact: true });
  await search.fill("chips");
  await expect(page.locator(".search-product-body h2")).toHaveText("Classic Potato Chips");
  await search.fill("Do chips contain milk?");
  await page.getByRole("button", { name: "Ask FoodGuard", exact: true }).click();
  await expect(page.locator(".food-answer")).toContainText("May contain: Milk");
  await page.getByRole("button", { name: "What about sugar?", exact: true }).click();
  await expect(page.locator(".food-answer")).toContainText("sugar: 0.5 g");
  await context.setOffline(false);
});
