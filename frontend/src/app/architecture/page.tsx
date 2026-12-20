import { DemoInsights } from "@/components/demo-insights";
import {
  ArrowDown,
  ArrowUpRight,
  ShieldCheck,
  Database,
  Layers,
  Network,
  Braces,
  Search,
  Monitor,
} from "lucide-react";
const steps = [
  {
    name: "You ask a food question",
    system: "USER",
    icon: Monitor,
    text: "An exact product question or a narrow conversational follow-up. Synthetic-data disclosure is always visible.",
  },
  {
    name: "A search-first interface",
    system: "NEXT.JS",
    icon: Search,
    text: "This public portfolio is a static export. Its local deterministic engine cannot call paid inference. The private API can be exercised locally through its authenticated HTTP endpoints.",
  },
  {
    name: "The policy boundary",
    system: "FASTAPI",
    icon: Braces,
    text: "Private bearer authentication, opaque conversations, bounded history, rate limits, request and token reservations. A threadpool keeps synchronous SDK operations off the async event loop.",
  },
  {
    name: "A versioned retrieval agent",
    system: "MICROSOFT FOUNDRY",
    icon: Layers,
    text: "The private adapter pins an explicit foodguard-agent version with gpt-4.1-mini. It supplies bounded application history. The original CLI also demonstrates Foundry-managed conversation history; the API uses local history for isolation.",
  },
  {
    name: "A narrow tool interface",
    system: "MCP",
    icon: Network,
    text: "The existing connection exposes knowledge_base_retrieve with project managed identity. The v2 prompt limits search variants. The application rejects observed variants above the policy; it cannot prevent internal agent overgeneration.",
  },
  {
    name: "Agentic retrieval, scoped to evidence",
    system: "FOUNDRY IQ",
    icon: Database,
    text: "The existing knowledge base uses minimal reasoning and extractive output. Context-aware query rewriting and retrieval activity belong to the private agent path, not to this local demo.",
  },
  {
    name: "Six products, one search index",
    system: "AZURE AI SEARCH · FREE TIER",
    icon: Search,
    text: "BM25 keyword retrieval, semantic reranking and structured metadata filters. No vector database or embedding deployment. Existing resource configuration is preserved, not re-provisioned.",
  },
  {
    name: "Validate, then render",
    system: "OUTPUT GUARDRAILS",
    icon: ShieldCheck,
    text: "Fresh MCP evidence must have an exact document ID, citation reference and complete canonical content. Unknown schemas, absent citations or mismatched products fail closed. Product facts are rendered deterministically from matching catalog data.",
  },
];
export default function Architecture() {
  return (
    <main className="wrap editorial" id="main">
      <div className="eyebrow">THE ENGINEERING BEHIND THE EXPERIENCE</div>
      <h1>
        From question
        <br />
        to <em>evidence.</em>
      </h1>
      <p className="page-intro">
        A deliberately small architecture with clear trust boundaries.
        <br />
        Explore the private live path, one layer at a time.
      </p>
      <div className="architecture-callout">
        <ShieldCheck size={22} />
        <div>
          <strong>Two paths. One transparent interface.</strong>
          <p>
            Public demo: browser → local synthetic catalog. Private live: the
            Foundry chain below. No Azure calls have been made during automated
            validation.
          </p>
        </div>
      </div>
      <DemoInsights />
      <div className="architecture-flow">
        {steps.map(({ name, system, icon: Icon, text }, i) => (
          <div key={name}>
            <details open={i === 0 || i === 7} className="architecture-step">
              <summary>
                <span className="step-no">0{i + 1}</span>
                <Icon size={23} />
                <span>
                  <small>{system}</small>
                  <strong>{name}</strong>
                </span>
                <span className="step-expand">+</span>
              </summary>
              <p>{text}</p>
            </details>
            {i < steps.length - 1 && (
              <ArrowDown className="flow-arrow" size={21} />
            )}
          </div>
        ))}
      </div>
      <section className="architecture-notes">
        <div>
          <h2>Identity stays on the server.</h2>
          <p>
            DefaultAzureCredential authenticates the local operator to Foundry.
            The project managed identity authenticates the MCP connection to
            Search. Credentials and subscription identifiers never enter the
            public bundle.
          </p>
        </div>
        <div>
          <h2>Observability without infrastructure.</h2>
          <p>
            Allowlisted structured Python logs capture duration, guardrail
            decisions, token usage and MCP status when available. Application
            Insights and cloud tracing are documented future integrations, not
            configured services.
          </p>
        </div>
      </section>
      <a className="text-link" href="/evaluation/">
        Inspect the evaluation methodology
        <ArrowUpRight size={16} />
      </a>
    </main>
  );
}
