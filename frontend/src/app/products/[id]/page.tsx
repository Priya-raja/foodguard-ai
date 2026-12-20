/* eslint-disable @next/next/no-html-link-for-pages -- Full-document navigation preserves the static demo CSP. */
import { notFound } from "next/navigation";
import { ArrowLeft, ArrowUpRight, AlertTriangle, Leaf } from "lucide-react";
import { products, disclosure } from "@/lib/demo";
import { ProductArt } from "@/components/product-art";
import { AskFoodGuard } from "@/components/ask-foodguard";

export function generateStaticParams() {
  return products.map(p => ({ id: p.id }));
}

export default async function ProductPage({ params }: { params: Promise<{ id: string }> }) {
  const { id } = await params;
  const p = products.find(p => p.id === id);
  if (!p) notFound();
  const nutrition = p.nutrition_per_100g ?? p.nutrition_per_100ml ?? {};
  const basis = p.nutrition_per_100g ? "100 g" : "100 ml";

  return <main id="main" className="wrap product-page">
    <a className="back-pantry" href="/"><ArrowLeft size={16} aria-hidden="true" />Back to your pantry</a>
    <section className="product-stage" aria-label="Product and nutrition">
      <aside className="nutrition-rail" aria-label={`Nutrition per ${basis}`}>
        <Leaf size={24} strokeWidth={1.4} aria-hidden="true" />
        <h2>The label,<br />at a glance.</h2>
        <span>Per {basis}</span>
        <dl>{Object.entries(nutrition).map(([key, value]) => <div key={key}>
          <dt>{key.replace(/_g$|_kcal$/g, "").replaceAll("_", " ")}</dt>
          <dd>{value}<small> {key.endsWith("kcal") ? "kcal" : "g"}</small></dd>
        </div>)}</dl>
        <p>Original dataset values.<br />No health or safety score.</p>
      </aside>
      <div className="product-stage-main">
        <div className="product-stage-title">
          <span className="eyebrow">{p.category} / THE DEMO COLLECTION</span>
          <h1>{p.product_name}</h1>
          <p>A closer look at the ingredients, allergens and nutrition behind this everyday favourite.</p>
          <p className="demo-notice">Synthetic product data. Not suitable for real-world food safety decisions.</p>
        </div>
        <div className="product-hero-photo">
          <ProductArt index={products.indexOf(p)} priority editorial />
          <span className="photo-note">Illustrative food photography · fictional product</span>
        </div>
      </div>
    </section>

    <div className="product-information">
      <section className="allergen-section">
        <span className="eyebrow">FIRST, THE IMPORTANT PART</span>
        <h2>Allergens & warnings</h2>
        <div className="allergen-columns">
          <div><h3><AlertTriangle size={16} aria-hidden="true" />Declared allergens</h3><p className="declared">{p.allergens.join(", ") || "None listed"}</p></div>
          <div><h3>May contain</h3><p>{p.may_contain.join(", ") || "No may-contain warnings listed"}</p></div>
        </div>
        <p className="safety-note">Missing warnings do not establish that a product is allergen-free. No safety guarantee can be made. Check the actual label and manufacturer.</p>
      </section>
      <section className="ingredient-section">
        <span className="eyebrow">WHAT’S INSIDE</span>
        <h2>A simple look at the ingredients.</h2>
        <p>Listed in dataset order. Quantities and percentages are not provided.</p>
        <ol className="ingredient-list">{p.ingredients.split(", ").map((item, i) => <li key={item}><span aria-hidden="true">{String(i + 1).padStart(2, "0")}</span>{item}</li>)}</ol>
        <div className="additive-note"><h3>Food additives</h3><p>{p.additives.join(", ") || "None listed in the dataset."}</p><p>Functions and quantities are not supplied in this source.</p></div>
      </section>
    </div>

    <AskFoodGuard product={p} />
    <section id="sources" className="product-sources">
      <h2>Always close to the source.</h2>
      <p>[1] {p.source} · food_products.json · {p.id}</p>
      <p>{disclosure}</p>
      <p>Photography is illustrative and does not verify ingredients or represent commercial packaging.</p>
    </section>
    <section className="related-section">
      <div className="pantry-heading"><h2>Also in the pantry</h2><a href="/">See all products<ArrowUpRight size={16} aria-hidden="true" /></a></div>
      <div className="pantry-grid">{products.filter(other => other.id !== p.id).slice(0, 3).map(other => <a className="pantry-product" href={`/products/${other.id}/`} key={other.id}>
        <div className="pantry-product-photo"><ProductArt index={products.indexOf(other)} /></div>
        <h3>{other.product_name}</h3>
        <span className="product-category">{other.category}</span>
      </a>)}</div>
    </section>
  </main>;
}
