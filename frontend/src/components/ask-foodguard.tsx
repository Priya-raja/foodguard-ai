"use client";
import { useRef, useState } from "react";
import { ArrowRight, Search, BookOpen, Info, X } from "lucide-react";
import { products, disclosure, type DemoAnswer, type Product } from "@/lib/demo";
import { answerFoodQuestion, findProducts, isFoodQuestion, questionProducts } from "@/lib/search";
import { SearchProducts } from "@/components/search-products";
import { PantrySuggestions, pantryCollectionMessage } from "@/components/pantry-suggestions";

type Topic = "Allergens" | "Ingredients" | "Sugar & salt" | "Additives";
const topics: Topic[] = ["Allergens", "Ingredients", "Sugar & salt", "Additives"];
const topicQuestion = (topic: Topic, name: string) => topic === "Sugar & salt"
  ? `Show sugar and salt nutrition for ${name}.`
  : `What are the ${topic.toLowerCase()} in ${name}?`;
type Exchange = { question: string; result: DemoAnswer; matches: Product[] };

export function AskFoodGuard({ product, onActiveChange }: { product?: Product; onActiveChange?: (active: boolean) => void }) {
  const [query, setQuery] = useState("");
  const [history, setHistory] = useState<Exchange[]>([]);
  const [context, setContext] = useState<string | null>(product?.id ?? null);
  const [topic, setTopic] = useState<Topic | null>(null);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState(false);
  const input = useRef<HTMLInputElement>(null);
  const generation = useRef(0);
  const home = !!onActiveChange;
  const value = query.trim();
  const active = home && !!value;
  const question = !home || isFoodQuestion(value);
  const latest = history.at(-1);
  const answer = latest?.question === value ? latest : null;
  const matches = question ? (answer?.matches ?? questionProducts(value).matches) : findProducts(value);

  function clear() {
    generation.current += 1;
    setQuery(""); setHistory([]); setContext(product?.id ?? null);
    setTopic(null); setBusy(false); setError(false);
    onActiveChange?.(false);
    input.current?.focus();
  }

  function changeQuery(next: string) {
    generation.current += 1;
    setQuery(next); setBusy(false); setError(false);
    onActiveChange?.(!!next.trim());
    if (!next.trim()) {
      setHistory([]); setContext(product?.id ?? null); setTopic(null);
    } else if (home && !isFoodQuestion(next)) {
      const found = findProducts(next);
      setHistory([]); setTopic(null); setContext(found.length === 1 ? found[0].id : null);
    }
  }

  async function ask(questionText: string, selectedTopic = topic) {
    const text = questionText.trim();
    if (!text || busy) return;
    setQuery(text);
    onActiveChange?.(true);
    if (home && !isFoodQuestion(text)) return;
    const version = ++generation.current;
    setBusy(true); setError(false); setTopic(selectedTopic);
    try {
      await new Promise(resolve => setTimeout(resolve, 150));
      const { result, matches } = answerFoodQuestion(text, context);
      if (generation.current !== version) return;
      setHistory(previous => [...previous, { question: text, result, matches }]);
      setContext(result.product?.id ?? null);
      // Follow-ups below a long result bring the compact search/answer area back into view.
      // This never changes the URL or jumps to the pantry, and does not reopen the mobile keyboard.
      requestAnimationFrame(() => {
        if (home && generation.current === version && input.current && input.current.getBoundingClientRect().bottom < 0) {
          input.current.scrollIntoView({ block: "center", behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" });
        }
      });
      try {
        sessionStorage.setItem("foodguard-demo-insights", JSON.stringify({
          latencyMs: result.latencyMs, status: result.status, documentIds: result.documentIds,
        }));
      } catch { /* Browsing still works when storage is unavailable. */ }
    } catch {
      if (generation.current === version) setError(true);
    } finally {
      if (generation.current === version) setBusy(false);
    }
  }

  function chooseTopic(next: Topic) {
    const matching = value && !question ? findProducts(value) : matches;
    const current = matching.length === 1 ? matching[0] : products.find(p => p.id === context) ?? product;
    // An ambiguous search stays ambiguous instead of choosing an unrelated spotlight product.
    const name = current?.product_name ?? (value && !question ? value : products[1].product_name);
    void ask(topicQuestion(next, name), next);
  }

  function renderAnswer(exchange: Exchange) {
    if (exchange.result.status === "unknown_product") return <>
      <p>{pantryCollectionMessage}</p>
      <PantrySuggestions />
      <p className="answer-disclaimer">{disclosure}</p>
    </>;
    return <>
      {exchange.result.answer.split("\n\n").map((paragraph, index) => <p key={index} className={paragraph.startsWith("Source:") ? "answer-disclaimer" : ""}>{paragraph}</p>)}
      {exchange.result.product && <a className="answer-source" href={`/products/${exchange.result.product.id}/#sources`}><BookOpen size={15} aria-hidden="true" />[1] {exchange.result.product.product_name} · source details<ArrowRight size={14} aria-hidden="true" /></a>}
    </>;
  }

  return <div className="ask-foodguard">
    {product && <div className="contextual-search-heading"><span className="eyebrow">ASK FOODGUARD</span><h2>A question about this product?</h2></div>}
    <form className="food-search" onSubmit={event => { event.preventDefault(); void ask(query); }}>
      <Search size={22} aria-hidden="true" />
      <label htmlFor={product ? "product-question" : "question"} className="sr-only">{product ? `Ask about ${product.product_name}` : "Search a food or ask a question"}</label>
      <input ref={input} id={product ? "product-question" : "question"} value={query} onChange={event => changeQuery(event.target.value)} placeholder="Ask about a food from our pantry..." maxLength={1000} required />
      {value && <button type="button" className="clear-search" aria-label="Clear search" onClick={clear}><X size={17} aria-hidden="true" /></button>}
      <button type="submit" aria-label="Ask FoodGuard" disabled={busy} className="search-submit"><ArrowRight size={22} aria-hidden="true" /></button>
    </form>
    <div className="topic-chips" role="group" aria-label="Explore food topics">
      {topics.map(next => <button key={next} type="button" aria-pressed={topic === next} onClick={() => chooseTopic(next)} disabled={busy}>{next}</button>)}
    </div>
    <div className="pantry-guidance"><Info size={16} aria-hidden="true" /><p>Choose any of the six foods in our pantry or ask a question about its ingredients, allergens or nutrition.</p></div>
    <p className="demo-notice">Demo collection · synthetic product data. Not suitable for real-world food safety decisions.</p>

    {active && <div className="search-results-heading">
      <h1>{question ? "Your food question" : <>Results for “{value}”</>}</h1>
      <p role="status">{matches.length} matching {matches.length === 1 ? "product" : "products"}</p>
    </div>}
    <div aria-live="polite" aria-busy={busy}>
      {busy && <p className="answer-state">Looking through the demonstration labels…</p>}
      {error && <p role="alert">We couldn’t read that label. Please try again.</p>}
      {active && question && !answer && !busy && !error && <p className="question-prompt">Select the arrow or press Enter to ask FoodGuard.</p>}
      {answer && <section className="food-results" aria-label="FoodGuard answers">
        <span className="eyebrow">FOODGUARD · DEMO ANSWER</span>
        <article className="food-answer"><h2>{answer.question}</h2>{renderAnswer(answer)}</article>
      </section>}
    </div>

    {active && answer?.result.status !== "unknown_product" && (!question || answer || (!busy && matches.length > 0)) && <SearchProducts matches={matches} onAsk={text => void ask(text)} onClear={clear} busy={busy} />}
    {answer && (!home || matches.length !== 1) && <div className="food-followups">
      <button onClick={() => void ask("What about sugar?")} disabled={busy}>What about sugar?</button>
      <button onClick={() => void ask("What are its ingredients?")} disabled={busy}>What are its ingredients?</button>
    </div>}
    {answer && history.length > 1 && <details className="search-history"><summary>Earlier questions ({history.length - 1})</summary>{history.slice(0, -1).map((exchange, index) => <article key={index}><h3>{exchange.question}</h3>{renderAnswer(exchange)}</article>)}</details>}
    {!home && history.length > 0 && <button className="text-button new-conversation" onClick={clear}>New conversation</button>}
  </div>;
}
