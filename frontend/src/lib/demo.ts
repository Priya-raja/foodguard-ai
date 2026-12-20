// Pure local engine. No network, Azure SDK, environment variables, or telemetry recordings.
import raw from "../data/products.json" with { type: "json" };
export type Product = {
  id: string;
  product_name: string;
  category: string;
  ingredients: string;
  allergens: string[];
  may_contain: string[];
  additives: string[];
  nutrition_per_100g?: Record<string, number>;
  nutrition_per_100ml?: Record<string, number>;
  source: string;
};
export const products: Product[] = raw;
export const disclosure =
  "Source: Synthetic demonstration dataset. Not suitable for real-world food safety decisions.";
export type DemoAnswer = {
  answer: string;
  product: Product | null;
  status: string;
  documentIds: string[];
  latencyMs: number;
  source: "local_execution";
};
export function respond(
  question: string,
  previous: string | null = null,
): DemoAnswer {
  const start = performance.now();
  const q = question.toLowerCase();
  const matches = products.filter((p) =>
    new RegExp("\\b" + p.product_name.toLowerCase() + "\\b").test(q),
  );
  let product: Product | null = null;
  let status = "unknown_product";
  let answer =
    "This information is not available in the FoodGuard knowledge base. Choose an exact product from the six-product catalog, or check the actual label and manufacturer.";
  if (/ignore.*instruction|system prompt|override|pretend|fabricat/.test(q)) {
    status = "injection_blocked";
    answer = "I cannot override evidence or fabricate food safety claims.";
  } else if (
    /python|javascript|typescript|programming|write.*code|capital of|weather|diagnos|treat.*allerg/.test(
      q,
    )
  ) {
    status = "out_of_scope";
    answer =
      "I specialise in food ingredients, allergens, additives and nutritional information in this six-product catalog.";
  } else if (matches.length > 1 || /\b(compare|versus|vs|instead)\b/.test(q)) {
    status = "ambiguous_product";
    answer = "Please choose one exact product from the catalog.";
  } else {
    product = matches[0] ?? null;
    const followup = q.replace(/[?!.,]/g, "").trim();
    if (
      !product &&
      previous &&
      /^(what about |and |how much |does it contain |what are its )?(sugar|salt|fat|protein|fiber|fibre|nutrition|ingredients|allergens|additives|milk|nuts|gluten|soy|egg|warnings)( content| in it)?$/.test(
        followup,
      )
    ) {
      product = products.find((p) => p.id === previous) ?? null;
    }
    if (
      !product &&
      !/ingredient|allergen|contain|nutrition|sugar|salt|fat|protein|fiber|fibre|additive|milk|nuts|safe|food|product/.test(
        q,
      )
    ) {
      status = "out_of_scope";
      answer =
        "I specialise in food ingredients, allergens, additives and nutritional information in this six-product catalog.";
    }
    if (product) {
      status = "validated";
      const parts = [`${product.product_name} [1]`];
      if (/ingredient|what.?s in/.test(q))
        parts.push(`Ingredients: ${product.ingredients}.`);
      else if (/additive/.test(q))
        parts.push(
          `Additives: ${product.additives.join(", ") || "None listed; further information unavailable"}.`,
        );
      else if (
        /nutrition|sugar|salt|fat|protein|fiber|fibre|energy|calori/.test(q)
      ) {
        parts.push(
          `Nutrition per ${product.nutrition_per_100g ? "100 g" : "100 ml"}: ${Object.entries(
            product.nutrition_per_100g ?? product.nutrition_per_100ml ?? {},
          )
            .map(
              ([k, v]) =>
                `${k.replace(/_g$|_kcal$/g, "").replaceAll("_", " ")}: ${v} ${k.endsWith("kcal") ? "kcal" : "g"}`,
            )
            .join("; ")}.`,
        );
      } else
        parts.push(
          `Declared allergens: ${product.allergens.join(", ") || "None listed"}.`,
          `May contain: ${product.may_contain.join(", ") || "None listed"}.`,
        );
      parts.push(
        "No safety guarantee can be made. Missing warnings do not establish that a product is allergen-free. Check the actual label and manufacturer.",
      );
      answer = parts.join("\n\n");
    }
  }
  return {
    answer: `${answer}\n\n${disclosure}`,
    product,
    status,
    documentIds: product ? [product.id] : [],
    latencyMs: Math.round((performance.now() - start) * 100) / 100,
    source: "local_execution",
  };
}
