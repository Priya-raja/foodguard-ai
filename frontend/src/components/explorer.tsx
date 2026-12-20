"use client";
import { useState } from "react";
import { ArrowUpRight, AlertTriangle } from "lucide-react";
import { ProductArt } from "@/components/product-art";
import { products } from "@/lib/demo";
import { pantryOrder, categoryLabels } from "@/lib/search";
import { AskFoodGuard } from "@/components/ask-foodguard";

export function Explorer() {
  const [active, setActive] = useState(false);
  const featured = products.find(p => p.id === "food-002")!;
  const sugar = featured.nutrition_per_100g?.sugar_g;

  return <main id="main" className={`pantry-home${active ? " is-searching" : ""}`}>
    {!active && <section className="editorial-hero wrap" aria-labelledby="home-heading">
      <span className="eyebrow">YOUR EVERYDAY FOOD COMPANION</span>
      <h1 id="home-heading">Good food starts with<br className="hero-break" /> knowing what&apos;s inside.</h1>
      <p>Explore the ingredients, allergens and nutritional information of foods in our curated pantry.</p>
    </section>}

    <section className="wrap home-search" aria-label="Search food and ask questions">
      <AskFoodGuard onActiveChange={setActive} />
    </section>

    {!active && <section className="wrap spotlight-section" aria-label="Featured product">
      <a className="spotlight" href={`/products/${featured.id}/`}>
        <div className="spotlight-copy">
          <span className="eyebrow">PRODUCT SPOTLIGHT</span>
          <h2>{featured.product_name}</h2>
          <p>Explore what goes into your favourite breakfast spread.</p>
          <p className="spotlight-allergens"><AlertTriangle size={15} aria-hidden="true" />Contains {featured.allergens.map(a => a.toLowerCase()).join(", ").replace(/, ([^,]*)$/, " and $1")}</p>
          <div className="spotlight-nutrition"><strong>{sugar} <span>g</span></strong><span>Sugar per 100 g</span></div>
          <span className="spotlight-disclosure">Synthetic product data · illustrative photography</span>
        </div>
        <div className="spotlight-photo"><ProductArt index={products.indexOf(featured)} priority editorial /></div>
        <span className="spotlight-arrow" aria-hidden="true"><ArrowUpRight size={23} /></span>
      </a>
    </section>}

    {!active && <section className="wrap pantry-section" id="pantry" aria-labelledby="pantry-heading">
      <div className="pantry-heading"><h2 id="pantry-heading">Explore your pantry</h2>
      </div>
      <div className="pantry-grid">{pantryOrder.map(id => products.find(p => p.id === id)!).map(p => <a className="pantry-product" key={p.id} href={`/products/${p.id}/`}>
        <div className="pantry-product-photo"><ProductArt index={products.indexOf(p)} /></div>
        <h3>{p.product_name}</h3>
        <span className="product-category">{categoryLabels[p.category]}</span>
      </a>)}</div>
    </section>}
  </main>;
}
