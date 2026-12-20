"use client";
import { useMemo, useSyncExternalStore } from "react";

type Insights = { latencyMs: number; status: string; documentIds: string[] };
function subscribe(callback: () => void) {
  window.addEventListener("storage", callback);
  return () => window.removeEventListener("storage", callback);
}
function readSnapshot() {
  try { return sessionStorage.getItem("foodguard-demo-insights"); }
  catch { return null; }
}
export function DemoInsights() {
  const raw = useSyncExternalStore(subscribe, readSnapshot, () => null);
  const insights = useMemo<Insights | null>(() => {
    try {
      const stored = JSON.parse(raw ?? "null");
      if (stored && typeof stored.latencyMs === "number" && Number.isFinite(stored.latencyMs) && typeof stored.status === "string" && Array.isArray(stored.documentIds) && stored.documentIds.every((id: unknown) => typeof id === "string")) return stored;
    } catch { /* Storage is optional and never needed for product browsing. */ }
    return null;
  }, [raw]);
  return <section className="demo-insights" aria-label="Developer insights">
    <span className="eyebrow">ACTUAL AVAILABLE TELEMETRY</span>
    <h2>Behind your latest answer.</h2>
    <p>{insights ? "Metadata from the latest deterministic answer in this browser tab. No question text is stored." : "Ask a question in Explore food to see its local execution metadata here."}</p>
    <dl>
      <div><dt>Execution</dt><dd>Local synthetic catalog · deterministic demo</dd></div>
      <div><dt>Measured local latency</dt><dd>{insights ? `${insights.latencyMs.toFixed(2)} ms` : "No answer measured yet"}</dd></div>
      <div><dt>Guardrail decision</dt><dd>{insights?.status ?? "Not run"}</dd></div>
      <div><dt>Matched documents</dt><dd>{insights?.documentIds.join(", ") || "None"}</dd></div>
      <div><dt>MCP tool calls</dt><dd>None · no network calls in the public demo</dd></div>
      <div><dt>Azure model, tokens and semantic ranking</dt><dd>Not invoked · telemetry unavailable</dd></div>
    </dl>
    <a className="text-link" href="/evaluation/">Inspect the agent evaluation methodology →</a>
  </section>;
}
