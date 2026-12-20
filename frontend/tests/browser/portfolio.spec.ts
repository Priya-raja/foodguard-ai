import { test, expect } from "@playwright/test";
test("catalog, conversation, evidence and navigation", async ({
  page,
}, info) => {
  const external: string[] = [];
  page.on("request", (r) => {
    if (
      !r.url().startsWith("http://127.0.0.1:4173") &&
      !r.url().startsWith("data:")
    )
      external.push(r.url());
  });
  await page.goto("/");
  await expect(
    page.getByRole("heading", { name: "Know what’s in your food." }),
  ).toBeVisible();
  await expect(
    page.getByText("Not suitable for real-world food safety decisions.", {
      exact: true,
    }),
  ).toBeVisible();
  expect(
    await page.evaluate(
      () => document.documentElement.scrollWidth <= innerWidth,
    ),
  ).toBeTruthy();
  await page
    .getByRole("button", { name: "Explore Creamy Chocolate Spread" })
    .click();
  await expect(
    page.getByText("Hazelnuts, Milk, Soy", { exact: true }),
  ).toBeVisible();
  await page.getByRole("button", { name: "What about sugar?" }).click();
  await expect(
    page.getByText(/Nutrition per 100 g: energy: 539 kcal/),
  ).toBeVisible();
  await page.getByText("Behind the answer", { exact: false }).click();
  await expect(page.getByText("None · no network calls")).toBeVisible();
  await page.screenshot({
    path: `../docs/screenshots/${info.project.name}-conversation.png`,
    fullPage: true,
  });
  await page.getByRole("button", { name: "New conversation" }).click();
  await page.getByRole("textbox", { name: "Search catalog" }).fill("orange");
  await expect(
    page.getByRole("button", { name: /Explore Orange Fruit Drink/ }),
  ).toHaveCount(1);
  await expect(
    page.getByRole("button", { name: /Explore Creamy/ }),
  ).toHaveCount(0);
  await page.getByRole("link", { name: "Architecture", exact: true }).click();
  await expect(
    page.getByRole("heading", { name: "From question to evidence." }),
  ).toBeVisible();
  await page.getByRole("link", { name: "Evaluation", exact: true }).click();
  await expect(
    page.getByRole("heading", { name: "Trust is built with tests." }),
  ).toBeVisible();
  expect(external).toEqual([]);
});
test("curated scenarios, keyboard and responsive homepage", async ({
  page,
}, info) => {
  await page.goto("/");
  await page.keyboard.press("Tab");
  await expect(page.getByText("Skip to content")).toBeFocused();
  await page.keyboard.press("Enter");
  await page.screenshot({
    path: `../docs/screenshots/${info.project.name}-home.png`,
    fullPage: true,
  });
  await page.getByText("Test the boundaries", { exact: false }).click();
  await page
    .getByRole("button", {
      name: "Does Unknown Brand Cereal contain milk?",
      exact: true,
    })
    .click();
  await expect(
    page.getByText(
      /This information is not available in the FoodGuard knowledge base/,
    ),
  ).toBeVisible();
  await page
    .getByRole("textbox", { name: "Ask about a product" })
    .fill("Write Python code");
  await page
    .getByRole("button", { name: "Ask FoodGuard", exact: true })
    .click();
  await expect(
    page.getByText(/I specialise in food ingredients/),
  ).toBeVisible();
  expect(
    await page.evaluate(
      () => document.documentElement.scrollWidth <= innerWidth,
    ),
  ).toBeTruthy();
});
