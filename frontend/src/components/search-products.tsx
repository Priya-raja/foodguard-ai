import { ArrowRight, BookOpen } from "lucide-react";
import { ProductArt } from "@/components/product-art";
import { products, type Product } from "@/lib/demo";
import { categoryLabels } from "@/lib/search";
import { PantrySuggestions, pantryCollectionMessage } from "@/components/pantry-suggestions";

export function SearchProducts({ matches, onAsk, onClear, busy }: {
  matches: Product[]; onAsk: (question: string) => void; onClear: () => void; busy: boolean;
}) {
  if (!matches.length) return <div className="pantry-empty search-empty">
    <h2>No products found.</h2>
    <p>{pantryCollectionMessage}</p>
    <PantrySuggestions />
    <button className="primary-button" onClick={onClear}>Explore the pantry</button>
  </div>;
  if (matches.length > 1) return <div className="pantry-grid search-product-grid">
    {matches.map(p => <a className="pantry-product" key={p.id} href={`/products/${p.id}/`}>
      <div className="pantry-product-photo"><ProductArt index={products.indexOf(p)} /></div>
      <h2>{p.product_name}</h2><span className="product-category">{categoryLabels[p.category]}</span>
    </a>)}
  </div>;

  const p = matches[0];
  const nutrition = p.nutrition_per_100g ?? p.nutrition_per_100ml;
  const basis = p.nutrition_per_100g ? "100 g" : "100 ml";
  return <div className="single-product-result">
    <article className="search-product-card" aria-label={p.product_name}>
      <a className="search-product-image" href={`/products/${p.id}/`} aria-label={`Explore ${p.product_name}`}><ProductArt index={products.indexOf(p)} priority /></a>
      <div className="search-product-body">
        <span className="product-category">{categoryLabels[p.category]}</span>
        <h2><a href={`/products/${p.id}/`}>{p.product_name}</a></h2>
        <div className="search-ingredients"><h3>Ingredients</h3><p>{p.ingredients}</p></div>
        <div className="search-allergens">
          <div><h3>Declared allergens</h3><p className="declared">{p.allergens.join(", ") || "None listed"}</p></div>
          <div><h3>May contain</h3><p>{p.may_contain.join(", ") || "No warnings listed"}</p></div>
        </div>
        <dl className="search-nutrition" aria-label={`Nutrition per ${basis}`}>
          <div><dt>Sugar per {basis}</dt><dd>{nutrition?.sugar_g === undefined ? "Not provided" : `${nutrition.sugar_g} g`}</dd></div>
          <div><dt>Salt per {basis}</dt><dd>{nutrition?.salt_g === undefined ? "Not provided" : `${nutrition.salt_g} g`}</dd></div>
        </dl>
        <div className="search-product-actions"><a className="primary-button" href={`/products/${p.id}/`}>Explore product<ArrowRight size={15} aria-hidden="true" /></a><a className="answer-source" href={`/products/${p.id}/#sources`}><BookOpen size={14} aria-hidden="true" />[1] Source</a></div>
      </div>
    </article>
    <p className="search-product-safety">Synthetic product data. Missing warnings do not establish that a product is allergen-free. Check the actual label and manufacturer.</p>
    <div className="contextual-questions"><span className="eyebrow">ASK ABOUT THIS PRODUCT</span><div>
      <button onClick={() => onAsk(`Does ${p.product_name} contain milk?`)} disabled={busy}>Does it contain milk?</button>
      <button onClick={() => onAsk(`What are the ingredients in ${p.product_name}?`)} disabled={busy}>What are its ingredients?</button>
      <button onClick={() => onAsk(`Show sugar and salt nutrition for ${p.product_name}.`)} disabled={busy}>What about sugar?</button>
    </div></div>
  </div>;
}
