# foodguard.

**Good food starts with knowing what's inside.**

Explore ingredients, declared allergens, may-contain warnings and nutritional information for six fictional foods in a curated pantry. Browse product pages, search by keyword or ask a focused question with source references.

> **Synthetic demonstration data and illustrative food photography. Not suitable for real-world food safety decisions.** Missing allergen warnings never guarantee safety. Always check the actual label and manufacturer.

[![FoodGuard checks](https://github.com/Priya-raja/foodguard-ai/actions/workflows/ci.yml/badge.svg)](https://github.com/Priya-raja/foodguard-ai/actions/workflows/ci.yml)

**Live demo:** [foodguard-ai-delta.vercel.app](https://foodguard-ai-delta.vercel.app) — verified publicly without login on 2026-12-20. [Release evidence](docs/TEST_RESULTS.md) · [Deployment procedure](docs/DEPLOYMENT.md)

## Application screenshots

Captured from the verified public production website using Chromium, not design mockups. Click to inspect the full image.

| Desktop homepage · 1440px | Mobile homepage · 390px |
| --- | --- |
| [![Desktop FoodGuard homepage](docs/screenshots/public-desktop-home.png)](docs/screenshots/public-desktop-home.png) | [![Mobile FoodGuard homepage](docs/screenshots/public-mobile-home.png)](docs/screenshots/public-mobile-home.png) |

[Chips search](docs/screenshots/public-desktop-search-chips.png) · [Mobile search](docs/screenshots/mobile-search-chips.png) · [Cited answer](docs/screenshots/public-mobile-search-answer.png) · [Product detail](docs/screenshots/public-desktop-product.png) · [Pantry suggestions](docs/screenshots/mobile-pantry-suggestions.png)

The approved experience includes a custom olive heart-and-heartbeat SVG, locally hosted Playfair Display/DM Sans fonts and original food photography. [Asset provenance and prompts](docs/design/PHOTOGRAPHY-V2.md) and [font licenses](frontend/public/fonts) are included.

## What the demo does

- Browses Choco Crunch Cereal, Classic Potato Chips, Instant Chicken Noodles, Orange Fruit Drink, Oat and Honey Biscuits and Creamy Chocolate Spread.
- Shows compact search results immediately, without the homepage hero or unrelated spotlight. Clearing restores the landing page.
- Distinguishes keyword discovery from questions, keeps follow-up context, and separates declared allergens from may-contain warnings.
- Preserves original nutrition units: per 100 g for solids and per 100 ml for the drink. No invented health ratings or safety scores.
- Offers a friendly collection explanation and clickable pantry suggestions for unknown products.
- Exposes architecture, actual available local metadata and evaluation methodology through **Behind the AI**.

## Architecture and cost boundary

```mermaid
flowchart TD
  Browser[Public browser] --> Static[Next.js static export on Vercel]
  Static --> Catalog[Six local synthetic products]
  Catalog --> Demo[Deterministic TypeScript answers and citations]
  Owner[Private demonstrator] --> API[Loopback FastAPI with bearer authentication]
  API --> Policy[Scope, evidence and budget guardrails]
  Policy --> Agent[Existing Microsoft Foundry agent]
  Agent --> MCP[Existing managed-identity MCP connection]
  MCP --> IQ[Foundry IQ knowledge base]
  IQ --> Search[Existing Azure AI Search index]
  Search --> Retrieval[BM25 and semantic ranking]
  Retrieval --> Evidence[Canonical evidence and citation validation]
  Evidence --> API
```

**The public website cannot call the private inference path.** It ships static HTML/CSS/JavaScript, local images/fonts and synthetic JSON. It has no API routes, Azure SDK, credentials, server actions, live toggle or inference endpoint. Vercel configuration applies `connect-src 'none'`; the release gate checks this configuration and the public artifact. Browser tests also demonstrate that search, questions and follow-ups work offline. The live production security headers and missing public chat endpoint have been verified; [deployment evidence](docs/release/VERIFICATION.json) records the results.

The existing private integration remains available locally: FastAPI → Microsoft Foundry → MCP `knowledge_base_retrieve` → Foundry IQ → Azure AI Search. Minimal reasoning/extractive retrieval, semantic ranking and existing resource names are preserved. No vector database, embedding deployment, additional Azure resource or hosted public Python backend is created.

[Detailed architecture](docs/ARCHITECTURE.md) · [Security boundary](docs/SECURITY.md) · [Cost controls](docs/COSTS.md)

## Local setup

Requirements: **Python 3.13**, **Node.js 24**, npm and [uv](https://docs.astral.sh/uv/). The public demo needs no Azure account, credentials or environment file.

```bash
git clone https://github.com/Priya-raja/foodguard-ai.git
cd foodguard-ai
uv sync --locked
uv run python -m evaluations.run
FOODGUARD_MODE=demo uv run uvicorn foodguard.api:app --host 127.0.0.1 --port 8000 --no-access-log
```

In another terminal:

```bash
cd foodguard-ai/frontend
npm ci
npm run dev
```

Open **http://127.0.0.1:3000**. Demo API documentation is at **http://127.0.0.1:8000/docs**. The public frontend is deliberately independent of the API and works without the Python server. Keep Azure configuration only in the ignored root `.env`; never create frontend environment files or `NEXT_PUBLIC_*` credentials.

For a local production preview:

```bash
cd frontend
npm run build
python3 -m http.server 4173 --bind 127.0.0.1 --directory out
```

Open **http://127.0.0.1:4173**. This simple preview does not apply Vercel's production response headers.

## Private FastAPI and Microsoft Foundry demonstration

The private path is preserved, separately authenticated and never deployed with the public website. Reuse the owner's existing resources and root configuration listed in [.env.example](.env.example). Do not run provisioning modules during release preparation.

**Live calls remain opt-in and incur deployment-specific Azure charges.** Review current pricing and approve a concrete capped experiment before enabling them. Launch preparation does not authorize paid smoke tests.

```bash
# Only after separate paid-call approval and confirming an existing agent version:
export FOODGUARD_MODE=live
export FOODGUARD_AGENT_VERSION='your-existing-verified-version'
export FOODGUARD_ALLOW_LIVE=I_APPROVE_LOCAL_PAID_CALLS
# Set FOODGUARD_ACCESS_TOKEN privately to a random value of at least 32 characters.
uv run uvicorn foodguard.api:app --host 127.0.0.1 --port 8000 --workers 1 --no-access-log
```

Open **http://127.0.0.1:8000/private** and enter the token; it stays in page memory. Do not expose the API through a public hostname or tunnel. Live mode requires the approval flag, token and explicit version; no deployed cloud version is asserted here.

Default application limits: three live attempts/process, 600 output tokens/answer, a conservative 12,000-token process reservation, ten writes/minute, 100 sessions, 30-minute session TTL and 1,000 characters/question. Requests are serialized; SDK timeouts and no automatic inference retry limit runaway work. These process-local controls reset on restart and **are not hard Azure spending caps**.

| API endpoint | Purpose |
| --- | --- |
| `GET /health` | Mode and liveness; does not query Azure |
| `GET /api/products?q=` | Synthetic catalog search |
| `GET /api/products/{id}` | Canonical product fields |
| `POST /api/conversations` | Opaque, locally scoped conversation |
| `POST /api/chat` | Guarded answer, sources and available telemetry |
| `GET /api/demo/scenarios` | Curated local scenarios |
| `GET /private` | Private live console; absent in demo mode |

## Verified evaluation and release checks

Verified locally on **2026-12-20**:

| Check | Actual result |
| --- | --- |
| Backend unit, integration and SDK compatibility tests | **37 passed; 1 paid live test skipped** |
| Frontend engine and search tests | **10 passed** |
| Browser checks at 1440px, 768px and 390px | **18 passed locally and 18 against production**, including offline public-demo checks |
| Deterministic application evaluation | **10/10 scenarios passed; 0 Azure calls** |
| Python lint/format, TypeScript, ESLint, production export | Passed |
| npm audit after dependency remediation | **0 known vulnerabilities** |
| pip-audit 2.10.1 | **0 known vulnerabilities; no skipped packages** |
| Publication-value scan and public static/inference boundary gate | Passed |
| Gitleaks historical scan | Six published commits scanned; two public nutrition field-name false positives reviewed and narrowly allowlisted; final scan clean |
| GitHub Actions | [Source release](https://github.com/Priya-raja/foodguard-ai/actions/runs/50662573113) and [career cleanup](https://github.com/Priya-raja/foodguard-ai/actions/runs/50662799965) passed |
| Public URL, product deep links and security headers | Verified; `/api/chat` returns 404 |
| Secret scan of 21 actual public HTML/JS/CSS files | Passed |

The evaluation measures deterministic application assertions using synthetic evidence. **It is not an LLM accuracy, groundedness or cloud reliability benchmark.** Microsoft Foundry agent v1/v2 comparison, current deployed version and current live MCP schema remain unmeasured. Actual cloud token usage is shown only when supplied by a live SDK response; public metadata never invents it.

Automated axe scans report no violations on the tested homepage, product, search and unknown-product states. This is not a full manual screen-reader/WCAG certification. [Evaluation methodology](docs/EVALUATION.md) · [JSON report](evaluations/report.json) · [Readable report](evaluations/REPORT.md) · [Release test record](docs/TEST_RESULTS.md)

Reproduce the checks:

```bash
uv run ruff check foodguard tests evaluations scripts
uv run ruff format --check foodguard tests evaluations scripts
FOODGUARD_MODE=demo FOODGUARD_RUN_LIVE_TESTS=0 uv run pytest -q
uv run python -m evaluations.run
uv run python scripts/scan_secrets.py
cd frontend
npm ci
npm run lint
npm run typecheck
npm test
npm audit --audit-level=low
npm run build
python3 ../scripts/check_public_demo.py
npx playwright install chromium
npm run test:e2e
```

GitHub Actions runs the same unprivileged demo checks and dependency audits; it has no Azure credentials or live inference approval. [Inspect the actual latest workflow run](https://github.com/Priya-raja/foodguard-ai/actions/workflows/ci.yml) rather than assuming a local result proves remote CI.

## Production deployment

The verified public demo runs on the owner's existing **Vercel Hobby** plan at [foodguard-ai-delta.vercel.app](https://foodguard-ai-delta.vercel.app). The owner explicitly approved project creation and deployment. It serves only `frontend/out` using Vercel's **Other/static** preset (`framework: null`), with Node.js 24, `npm ci` and no project environment variables. The initial Next.js-preset attempt failed because it expected a server manifest in the static directory; selecting the static preset fixed the deployment without changing the application.

No database, paid add-on, purchased domain, hosted Python service, Azure credential or new Azure resource was added. Hobby is for [personal/non-commercial use](https://vercel.com/docs/plans/hobby); included-usage limits still apply. Git auto-deployment is not connected: source pushes do not silently publish a new website. [Deployment and rollback procedure](docs/DEPLOYMENT.md) · [Verification evidence](docs/release/VERIFICATION.json)

## Known limitations

- All products, ingredients and nutrition are synthetic. Photos are illustrative and do not verify ingredient content or commercial packaging.
- Search and question resolution are intentionally scoped to six products. Unknown or ambiguous references must not become product evidence.
- Public TypeScript and private Python policies are independent implementations. Tests and catalog parity checks reduce drift but are not a formal equivalence proof.
- Scope keywords are not a complete prompt-injection defense. Private output additionally requires matching canonical fresh evidence and a citation; unrecognized schemas fail closed.
- Live cloud behavior is not independently retested in this release; the paid test is deliberately skipped. Existing private integration is retained, not newly provisioned or publicly hosted.
- Private sessions, limits and authentication serve one local demonstrator. They are not a multi-tenant production API.
- Vulnerability and secret scanners report known findings at scan time, not a guarantee that every flaw or credential type is absent. New advisories can appear after release.
- Inline Next.js hydration currently needs CSP `script-src 'unsafe-inline'`. Responses are rendered as text, with no model-provided HTML insertion.
- Public hosting is the static demonstration only. The existing live Microsoft Foundry path stays private and still requires separately approved paid testing.

## Repository guide

| Path | Contents |
| --- | --- |
| `frontend/` | Approved Next.js/TypeScript/Tailwind static demo, local assets and browser tests |
| `foodguard/` | Existing Azure setup/retrieval, guarded FastAPI service and private console |
| `data/` | Six canonical synthetic products |
| `tests/` | Python unit, mocked integration and separately opted-in live test |
| `evaluations/` | Reproducible deterministic reports and optional capped live runner |
| `scripts/` | Catalog sync, publication scan and public static/inference release gate |
| `docs/` | Actual screenshots, architecture, security, provenance, release and deployment notes |

Historical implementation notes remain in [PROGRESS.md](PROGRESS.md).
