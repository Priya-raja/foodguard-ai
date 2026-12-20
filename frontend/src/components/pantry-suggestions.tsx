import { products } from "@/lib/demo";
import { pantryOrder } from "@/lib/search";

export const pantryCollectionMessage = "Our demo currently covers six curated food products. Choose a food from our pantry to explore its ingredients, allergens and nutrition.";

export function PantrySuggestions() {
  return <nav className="pantry-suggestions" aria-label="Pantry product suggestions">
    <span className="eyebrow">EXPLORE OUR PANTRY</span>
    <div>{pantryOrder.map(id => {
      const product = products.find(p => p.id === id)!;
      return <a key={id} href={`/products/${id}/`}>{product.product_name}</a>;
    })}</div>
  </nav>;
}
