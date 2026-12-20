# Publication drafts — not posted

## GitHub short description

Food intelligence portfolio with Microsoft Foundry, Foundry IQ and MCP, evidence guardrails, FastAPI, Next.js and reproducible local evaluations. Synthetic data; public demo uses no paid inference.

## Repository pin review

Inspected the connected GitHub public repository list, current profile README, selected READMEs and recursive file trees on 2026-12-20. The current profile already distinguishes complete projects from work in progress and links substantive implementations. Preserve that honesty; replace broad “bulletproof” claims in older cached/profile copies with concrete controls. No professional history or certifications were inferred from repository names.

Six **existing** candidates, with evidence and limitations:

| Repository | Evidence inspected | Recommendation |
| --- | --- | --- |
| [Agentic_System_Design](https://github.com/Priya-raja/Agentic_System_Design) | `rag_airlines/README.md`, retrieval/answer paths in the current profile, test file tree including topic filtering, safety and semantic cache tests | Strong applied AI/RAG evidence; link directly to AeroNova and improve the root README |
| [digital-twin](https://github.com/Priya-raja/digital-twin) | Backend server, frontend, Terraform and workflow paths; current profile summary | Full-stack/cloud companion; add an original root README with deployment status and cost controls |
| [azure-msfoundryprojects](https://github.com/Priya-raja/azure-msfoundryprojects) | AI-103 coaching UI README/backend paths and agent-service project tree | Relevant Microsoft Foundry work; add root navigation and clear project maturity labels |
| [MLOps-Production](https://github.com/Priya-raja/MLOps-Production) | Root README and API/frontend/deployment workflow file tree | Useful deployment evidence, but one-line README and overlap with Digital Twin currently weaken presentation |
| [dev-blog](https://github.com/Priya-raja/dev-blog) | README and MDX post/source tree | Potential communication/product-design complement; confirm original posts and deployed status before promoting |
| [ai-evaluation](https://github.com/Priya-raja/ai-evaluation) | Evaluation SDK README and current profile's contribution links | Relevant evaluation code; verify fork/upstream attribution and the owner's exact contributions before pinning. Do not present the whole upstream SDK as original work |

This is a presentation/relevance review, not a runtime/security audit of those projects. The generic starter README in [next-js-projects](https://github.com/Priya-raja/next-js-projects) is a weaker showcase until it explains original behavior. Existing `FastAPIProject`/`fastapi_projects` names alone are insufficient evidence of polish.

FoodGuard has **no public repository in the inspected list**. Do not invent a live repository URL. Once publication is approved, make FoodGuard the first pin and replace the weakest overlapping candidate (currently MLOps-Production). The six candidates above are real repositories; FoodGuard is the planned flagship addition, not an already published seventh claim.

## Resume bullets

- Built FoodGuard, a synthetic food intelligence portfolio with a static Next.js/TypeScript interface, structured product evidence and a modular FastAPI backend for private Azure demonstrations.
- Added independent product and evidence guardrails around the existing Microsoft Foundry/Foundry IQ MCP integration, requiring exact cited evidence and deterministically preserving nutrition units and synthetic-data disclosure.
- Implemented reproducible local evaluation reports and automated unit/mock HTTP coverage for unknown products, allergen warnings, missing citations, prompt-injection examples and usage limits; kept live agent results explicitly unmeasured.
- Designed a credential-free public demo and a protected local live console with bearer authentication, bounded history, request/token reservations, sanitized telemetry and no automatic inference retries.

Use “implemented” rather than “deployed to production.” Add numerical test counts only from the final verified report, and update them when the suite changes.

## LinkedIn launch post

I've been building FoodGuard to explore a practical AI engineering problem: how do you keep a product assistant from answering beyond its evidence?

The private architecture connects FastAPI to Microsoft Foundry, MCP and a Foundry IQ knowledge base over Azure AI Search. Around that integration, I added application-level evidence validation, explicit fallbacks, separate declared-allergen and may-contain warnings, and deterministic synthetic-data disclosure.

The public portfolio experience uses a local six-product synthetic catalog, so it needs no paid model calls. It includes product evidence cards, architecture explanations and actual local evaluation results. The developer panel makes the difference between local execution and live SDK telemetry explicit.

One trade-off I chose: validated facts are rendered deterministically instead of passing through unrestricted model prose. It limits flexibility, but creates a much clearer boundary for this small demonstration.

The products are fictional. This is an engineering portfolio, not a food safety or medical service. Cloud agent behavior is not measured by the local test results.

I'll add the repository and demo links after publication and URL verification. I'd welcome technical feedback on the evidence boundary and evaluation approach.

#AIEngineering #MicrosoftFoundry #MCP #FastAPI #Nextjs

Before posting, replace the final links paragraph with verified links if approved publication has occurred. Do not announce a deployed URL that has not been checked.

## 90-second demo script

**0–12 seconds:** “This is FoodGuard, a food intelligence engineering demo. These six products are fictional, and the permanent disclaimer says they must not be used for food safety decisions.”

**12–30 seconds:** Search Creamy Chocolate Spread. “The evidence card separates declared allergens from may-contain warnings. Follow-ups retain the exact product.” Ask “What about sugar?” Point to 56 g per 100 g and its source.

**30–43 seconds:** Select Orange Fruit Drink and ask for nutrition. “Liquid nutrition stays per 100 ml. The application never silently compares that with per 100 g.”

**43–57 seconds:** Ask about an unknown product, then try the injection scenario. “The application falls back. Simple scope filters aren't a complete security solution; matching evidence and deterministic rendering form the stronger boundary.”

**57–70 seconds:** Open developer insights. “This is a local deterministic demo, so no model or MCP execution is shown. A private console displays actual available SDK fields when approved live calls are enabled.”

**70–82 seconds:** Open Architecture. “The private path is FastAPI → Foundry Agent → MCP → Foundry IQ → Azure AI Search, reusing existing resources with managed identity and minimal extractive retrieval.”

**82–90 seconds:** Open Evaluation. “These are generated local assertion results, not a cloud accuracy benchmark. Live v1/v2 comparisons remain unmeasured until a small approved smoke test.”

## Interview talking points

- **Why search first?** Exact identity and source inspection matter more than free-form plausibility for product-specific facts.
- **Why MCP?** The existing integration supplies a scoped retrieval tool boundary and identity-based access without embedding Search credentials in the model definition. MCP is not itself a factuality or security guarantee.
- **What is agentic here?** The private Foundry agent selects retrieval queries/tools and uses context; the public demo is a deterministic simulator, not an agent run.
- **Why no vector database?** Six records, existing Free-tier Search and a USD 5 exploration budget favor BM25, metadata filters and semantic reranking. No embedding deployment is justified for this scope.
- **Why deterministic output?** Exact canonical evidence validation plus template rendering excludes unsupported model prose from product claims. This sacrifices expressive answers and rejects changing evidence until reviewed.
- **What do the evaluations prove?** The local assertions check specific application invariants. They do not establish cloud reliability, broad groundedness, complete prompt-injection resistance or medical safety.
- **Why two UI paths?** A static public Next.js export is independent of Azure availability and cost. A separate local protected console exercises the live API; a unified authenticated Next.js interface is future work.
- **Why application-managed history in the API?** It bounds context, supports session isolation and avoids exposing remote IDs; the preserved legacy CLI still demonstrates managed Foundry conversations.
- **What is production work still missing?** Verified live SDK schema/behavior, durable tenant identity and quotas, independent accessibility/security reviews and actual deployment verification.
- **How would tracing evolve?** Instrument provider and guardrail spans with allowlisted attributes before adding a reviewed cloud exporter. Never attach raw prompts, tokens or tool payloads by default.
