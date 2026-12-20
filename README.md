# FoodGuard

**Know what's in your food.** A food intelligence portfolio demonstrating Microsoft Foundry, Foundry IQ, MCP retrieval, independent evidence guardrails and a full-stack product experience.

> **Synthetic demonstration data. Not suitable for real-world food safety decisions.** All six products are fictional. FoodGuard is an engineering demonstration, not a medical application or certified allergen safety service.

Families need to distinguish ingredients, declared allergens and cross-contamination warnings. FoodGuard makes those distinctions inspectable and keeps nutritional units attached to their source. The portfolio explores a practical engineering question: how can an application refuse unsupported product claims even when an agent returns them?

The public experience is a credential-free, static Next.js demo. The private local path connects to the existing Azure agent through a protected FastAPI API. No new Azure resources or model deployments are required.

**Publication status:** source repository: [Priya-raja/foodguard-ai](https://github.com/Priya-raja/foodguard-ai). No verified public deployment URL. Screenshots and browser verification are pending an environment that permits browser automation. Browser tests generate desktop/mobile screenshots into `docs/screenshots/`; none are represented as already captured.

## What to explore

- Search-first product catalog, editorial food packaging illustrations, responsive layouts, conversation follow-ups and structured ingredient/allergen/nutrition evidence cards.
- Expandable developer insights that clearly label local execution. No invented MCP traces, query variants or token usage.
- Architecture page tracing the private Foundry flow and its trust boundaries.
- Evaluation page reading an actual generated local report; cloud baseline comparison explicitly unmeasured.
- FastAPI private console at `/private` in live mode, with bearer authentication and bounded usage.

## Stack

Python 3.13+, uv, FastAPI, Pydantic, pytest, Ruff; Next.js 16.4.6, React, TypeScript, Tailwind CSS, shadcn/ui Button pattern, Radix Slot and Lucide. The Azure integrations retain **azure-ai-projects 2.2.0**, **openai 2.9.0**, **azure-search-documents 12.1.0** and **azure-identity 1.27.1** in `uv.lock`. SDK imports and model construction are checked without cloud requests. Preview service behavior still requires an approved live smoke test.

## Architecture

```mermaid
flowchart LR
  U[User] --> N[Next.js]
  N -->|Public static demo| D[Local synthetic catalog]
  U -->|Private local console| F[FastAPI]
  N -. Private integration architecture .-> F
  F --> G[Product and scope gate]
  G --> A[Foundry Agent / explicit version]
  A --> M[MCP retrieve tool]
  M --> K[Foundry IQ / minimal + extractive]
  K --> S[Azure AI Search Free / BM25 + semantic ranking]
  S --> E[Exact evidence and citation validation]
  E --> O[Deterministic facts + disclosure]
  O --> F
```

The public Next.js build has no API routes, Azure clients, live toggle or inference fetch calls. It remains usable if Azure is offline. The separate private console uses same-origin authenticated requests to the local API. See [architecture](docs/ARCHITECTURE.md) for the distinction between the implemented UI paths and the desired unified production architecture.

## Foundry IQ and MCP

The original setup modules are preserved: Search index, ingestion, semantic configuration, knowledge source, knowledge base, MCP connection and agent creation. Existing resource names remain unchanged. Knowledge base reasoning is minimal and output extractive; no embeddings or vector store were added.

The project-managed identity authenticates the MCP connection to Azure AI Search. The local operator authenticates to Foundry through `DefaultAzureCredential`. The allowed tool is `knowledge_base_retrieve`. Context-aware query rewriting and managed conversation history were previously demonstrated according to the project owner; they have not been independently rerun here. The private API supplies bounded application history for isolation rather than persisting remote conversation IDs in the UI.

Never run provisioning modules simply to start the app. Updating existing resources now requires the explicit `FOODGUARD_ALLOW_MUTATION=I_APPROVE_EXISTING_RESOURCE_UPDATE` opt-in after approval.

## Agent versions and guardrails

The audited local prompt already contained v2-style restrictions. It is preserved as `foodguard/prompts/audited-local.txt`; the strengthened candidate is `v2.txt`. The original cloud v1 instructions, deployed version numbers and v2 deployment are **unverified**. No version was overwritten, deleted or created in Azure. `create_version` retains immutable cloud versioning when explicitly approved and invoked. The API requires an explicit existing `FOODGUARD_AGENT_VERSION`.

Independent controls:

1. Conservative scope and exact product resolution; ambiguous references require clarification.
2. Fresh evidence must match the exact catalog ID, complete canonical content and a retrieval citation reference.
3. Agent prose and agent-controlled tool arguments cannot supply evidence. Unknown schemas fail closed.
4. Product facts are rendered deterministically after validation, preserving units, declared/may-contain distinctions and missing-information labels.
5. Every answer includes the synthetic disclosure; no allergen safety guarantee is made.
6. Observed query variants above two cause the application to reject the result. This does not prevent or refund agent-side overgeneration.

Keyword checks are incomplete prompt-injection defenses. Citation presence alone does not establish factual accuracy. The strict validator intentionally refuses changed or unrecognized evidence rather than guessing. This is a constrained six-product demonstrator, not a general-purpose food assistant.

## Local development — no Azure needed

```bash
uv sync --locked
uv run pytest -q
uv run python -m evaluations.run
uv run uvicorn foodguard.api:app --host 127.0.0.1 --port 8000 --no-access-log
```

In another terminal:

```bash
cd frontend
npm ci
npm run dev
```

Open `http://localhost:3000`. The frontend runs locally without the Python server; the demo API is independently available at `http://127.0.0.1:8000/docs`. Demo mode never imports the Azure configuration module. Do not put Azure environment values in `frontend/` or `NEXT_PUBLIC_*` variables.

When editing the catalog, run `uv run python scripts/sync_demo.py` and regenerate evaluation reports before building.

## Private live demonstration

Read [security](docs/SECURITY.md) and [cost controls](docs/COSTS.md) first. Reuse your existing root `.env`; [.env.example](.env.example) lists the variable names without real identifiers. Review pricing and approve the capped experiment before enabling paid calls.

```bash
# Only after cost approval; choose an existing, verified agent version.
export FOODGUARD_MODE=live
export FOODGUARD_AGENT_VERSION=2
export FOODGUARD_ALLOW_LIVE=I_APPROVE_LOCAL_PAID_CALLS
# Set FOODGUARD_ACCESS_TOKEN privately to a random value of at least 32 characters.
uv run uvicorn foodguard.api:app --host 127.0.0.1 --port 8000 --workers 1 --no-access-log
```

Open `http://127.0.0.1:8000/private` and enter your private token. The token is held in page memory, never persisted in browser storage. Version `2` above is an example, not a verified cloud version. The console shows actual available SDK metadata and guardrail decisions. Unrecognized evidence produces a fallback.

Live mode requires the opt-in, bearer token and explicit version. Requests are serialized, SDK timeouts configured and inference retries disabled. Default limits: 3 live attempts per process, 600 output tokens per response, conservative 12,000-token application reservation, 10 writes/minute, 100 sessions, 30-minute session TTL and 1,000 characters/question. These process controls are **not hard Azure spending limits**. Run one private local worker; do not publicly host the live API or expose it through a tunnel.

## API

| Endpoint | Purpose |
| --- | --- |
| `GET /health` | Local liveness and mode; does not query Azure |
| `GET /api/products?q=` | Synthetic catalog search |
| `GET /api/products/{id}` | Structured product data |
| `POST /api/conversations` | Opaque local conversation |
| `POST /api/chat` | Validated answer, evidence, telemetry and guardrail result |
| `GET /api/demo/scenarios` | Curated local examples |
| `GET /private` | Private live console; absent in demo mode |

Chat accepts `question`, optional `conversation_id` and optional `product_id`. Responses include structured product facts, sources, MCP statuses, redacted query variants, matched document IDs, actual token counts when supplied by the SDK, measured request latency, mode and synthetic indicator. Requested agent version/configured deployment are separate from SDK-confirmed agent/model fields, which remain null when unavailable. Missing metadata remains empty or null. API errors have `{error: {code, request_id}}`. No SDK exceptions or request text are returned in error responses.

## Evaluation and tests

```bash
uv run ruff check foodguard tests evaluations scripts
uv run ruff format --check foodguard tests evaluations scripts
uv run pytest -q
uv run python -m evaluations.run
cd frontend
npm run lint
npm run typecheck
npm test
npm run build
npx playwright install chromium
npm run test:e2e
```

See [evaluation methodology](docs/EVALUATION.md), [local JSON report](evaluations/report.json) and [readable report](evaluations/REPORT.md). Currently **37 backend tests pass, 1 paid Azure test is skipped**, **6 frontend engine tests pass**, and **10/10 local application scenarios pass**. These are deterministic application results, not cloud agent accuracy metrics. Browser tests are authored but blocked locally by the sandbox; CI is prepared but has not run on GitHub.

Optional paid checks are separate and never part of ordinary CI:

```bash
# After approval and private environment configuration:
uv run python -m evaluations.live --enable-live --versions 1 2 --limit 2
# Or exactly one separately opted-in paid SDK smoke test:
FOODGUARD_RUN_LIVE_TESTS=1 uv run pytest tests/live -q
```

The live runner caps total attempts across versions at 1–3 and writes JSON/Markdown only from actual responses. It never fabricates a missing baseline or provisions a version. Costs from separate runs add up.

## Observability and security

Structured allowlisted logs record request IDs, duration, mode, agent version, token counts when available, MCP status, retrieval outcome and guardrail decision. Questions, bearer tokens, raw SDK payloads, remote conversation IDs and internal resource identifiers are omitted. No cloud monitoring is configured. [Architecture documentation](docs/ARCHITECTURE.md) explains a future Application Insights/OpenTelemetry integration.

Run `uv run python scripts/scan_secrets.py` before publication. This scans publishable files and any static build against known private endpoint/resource values and token/private-key patterns without printing matches. It is not a complete secret scanner. The initial folder had no Git repository/history, so historical secret exposure cannot be assessed here. Do not rewrite history or change visibility as part of setup.

## Cost-conscious deployment

Incremental Azure calls during implementation: **0**. Static public demo inference cost: **USD 0**. Local execution costs no Azure inference. Vercel account eligibility and hosting charges must be checked separately; no deployment or hosting charge has been incurred by this work.

The public artifact is `frontend/out` (static HTML, JS and CSS). [Deployment instructions](docs/DEPLOYMENT.md) include Vercel settings, security headers, release checks and URL verification. Do not deploy the root Python folder or add Azure secrets to Vercel. Publication requires your approval. No live demo link is included until verified.

## Limitations and next steps

- Live agent version, MCP response schema and cloud behavior need a small approved smoke test. Parser fixtures are mocked, not recorded Azure traces.
- No real-world food verification, medical guidance, safety certification or exhaustive injection protection.
- Strict evidence matching intentionally rejects partial or changed cloud documents; catalog updates require review.
- The TypeScript demo and Python policy are independent implementations; parity tests and catalog synchronization reduce drift, but are not a formal equivalence proof.
- The Next.js demo and private local console are separate interfaces. A unified authenticated live Next.js experience is a future enhancement, not part of the public bundle.
- In-memory sessions and budgets reset on process restart. Production multi-tenant identity, durable quotas and distributed rate limiting are future work.
- Browser/mobile/accessibility checks, screenshots and GitHub-hosted CI remain unverified in this workspace. Source commits were published through the GitHub API; local Git metadata remains blocked.
- A fresh network dependency vulnerability audit remains necessary before publication. Offline installation reported deprecated development tooling; successful lint/build does not establish dependency security.

Future work: approved recorded traces, deeper retrieval evaluation, better product-reference resolution, user authentication, reviewed deployment-specific observability and a larger audited dataset. No paid infrastructure is required for the portfolio demo.

## Repository guide

`foodguard/` — preserved Azure setup plus API, providers, policies and private console. `frontend/` — static portfolio. `tests/unit`, `tests/integration`, `tests/live` — separate test layers. `evaluations/` — deterministic runner and opt-in live smoke runner. `docs/` — architecture, security, deployment, career and release evidence. `PLAN.md` / `PROGRESS.md` — audit and implementation record.

Career materials are drafts in [docs/career](docs/career/LAUNCH.md), including a [profile README](docs/career/PROFILE_README.md). No profile changes or social posts have been published. Source publication to this repository was explicitly requested by the owner.
