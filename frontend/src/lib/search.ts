import { products, respond, type Product } from "./demo.ts";

export const pantryOrder = ["food-001", "food-004", "food-005", "food-003", "food-006", "food-002"];
export const categoryLabels: Record<string, string> = {
  "Breakfast Cereal": "Breakfast cereal", Snack: "Snacks", "Instant Food": "Instant meals",
  Beverage: "Beverages", Biscuits: "Biscuits", Spread: "Spreads",
};

const normalize = (value: string) => value.toLowerCase().replace(/[?!.,]/g, "").replace(/\s+/g, " ").trim();
export function isFoodQuestion(value: string) {
  return /[?]|^(?:what|what's|does|do|is|are|show|how|can|could|would|will|should|tell|give|which|why)\b|\b(?:contain|contains|have|has)\b/i.test(value.trim());
}

export function findProducts(value: string): Product[] {
  const words = normalize(value).split(" ").filter(Boolean);
  return pantryOrder.map(id => products.find(p => p.id === id)!).filter(p => {
    const text = normalize(`${p.product_name} ${p.category} ${categoryLabels[p.category]} ${p.ingredients}`);
    return words.every(word => word === "chocolate"
      ? ["chocolate", "choco", "cocoa"].some(term => text.includes(term))
      : text.includes(word));
  });
}

// Resolve only explicit product-name phrases; ingredient matches cannot become product evidence.
// Unknown qualifiers (e.g. "Unknown Brand Chips") must not silently map to a known product.
export function questionProducts(value: string): { matches: Product[]; reference: string | null } {
  const exact = products.filter(p => normalize(value).includes(normalize(p.product_name)));
  if (exact.length) return { matches: exact, reference: null };
  const patterns = [
    /^(?:does|do)\s+(.+?)\s+(?:contain|have|include)\b/i,
    /^(?:is|are)\s+(.+?)\s+(?:safe|free|suitable)\b/i,
    /\b(?:in|for|about)\s+(.+?)[?.!]*$/i,
    /^(?:show|give me)\s+(.+?)\s+(?:ingredients|allergens|nutrition|additives)[?.!]*$/i,
  ];
  const captured = patterns.map(pattern => value.trim().match(pattern)?.[1]).find(Boolean);
  const reference = captured ? normalize(captured).replace(/^(?:the|these|those)\s+/, "") : null;
  if (!reference || /^(?:it|its|this|that|sugar|salt)$/.test(reference)) return { matches: [], reference: null };
  const words = reference.split(" ");
  const matches = products.filter(p => {
    const name = normalize(p.product_name);
    return words.every(word => word === "chocolate"
      ? name.split(" ").some(term => term.startsWith("choco"))
      : name.split(" ").includes(word));
  });
  return { matches, reference: captured ?? null };
}

export function answerFoodQuestion(value: string, previous: string | null) {
  const { matches, reference } = questionProducts(value);
  const canonicalQuestion = matches.length > 1
    ? `${value}\n${matches.map(p => p.product_name).join(" / ")}`
    : matches.length === 1 && reference ? value.replace(reference, matches[0].product_name) : value;
  const result = respond(canonicalQuestion, previous);
  return {
    result,
    matches: result.product ? [result.product] : result.status === "ambiguous_product" ? matches : [],
  };
}
