# FoodGuard implementation report

This records implementation verification before source publication. The owner subsequently created the GitHub destination and authorized source upload; see the publication entry in PROGRESS.md. Website deployment remains unverified.

## 1. Completed functionality

The project now contains a static food intelligence portfolio, structured product cards, local conversations/follow-ups, evidence/source views, developer insights, architecture and actual local evaluation pages. A FastAPI API and private local live console provide the protected Azure integration path. Independent guardrails validate complete exact product evidence and citations before rendering facts, preserve nutrition units and deterministically disclose synthetic data.

Existing Azure setup modules and installed SDK versions are retained. Candidate v2 prompt instructions are saved; cloud v1 and deployed v2 state are not inferred. No resources were recreated or cloud versions changed. README, CI, environment template, lockfiles, security/architecture/deployment docs and career/profile drafts are ready for review.

## 2. Architecture and decisions

Public: Next.js static export → local deterministic engine → six synthetic products. No Azure credentials, live inference calls or hosted Python dependency.

Private: local console → bearer-protected FastAPI → exact product gate → Foundry Agent → MCP → Foundry IQ → Azure AI Search → strict canonical evidence validation → deterministic rendering. Existing minimal/extractive retrieval, BM25 and semantic configuration are preserved. The live adapter pins an explicitly requested version, uses bounded application history and exposes only allowlisted telemetry. Confirmed SDK fields stay null when unavailable; requested configuration is labeled separately.

The strong evidence boundary intentionally trades expressive model prose for constrained facts. Input keyword checks are incomplete, citations do not prove correctness and the corpus is not real food safety evidence. Process-local budgets are not subscription spending caps.

## 3. Actual test results

| Check | Observed result |
| --- | --- |
| Python unit/mock integration/SDK tests | 37 passed |
| Optional paid Azure pytest | 1 skipped |
| Deterministic application scenarios | 10/10 passed; zero Azure calls |
| Frontend demo-engine tests | 6 passed |
| Python lint/format and uv lock consistency | Passed |
| Frontend lint and TypeScript | Passed |
| Production static export | Passed |
| Clean offline npm ci from lockfile | Passed |
| Publication source/build secret-pattern scan | Passed, limited scope |
| Browser/mobile/accessibility runtime checks | Blocked, not passed |
| GitHub-hosted CI | Prepared, not run |
| Cloud agent v1/v2 comparison | Unmeasured |

See `evaluations/report.json`, `evaluations/REPORT.md` and `docs/EVALUATION.md`. No accuracy percentage or model groundedness score is asserted from local mocks.

## 4. Git commits

None. This folder initially had no Git repository. Workspace policy denies `.git` writes; `git init` failed with Operation not permitted. No history was rewritten. A suggested logical commit sequence is documented in `docs/DEPLOYMENT.md`. This is not a list of fabricated commits.

## 5. Deployment URL

None verified. Static output is in `frontend/out`. Vercel CLI is present, but account authentication was not verified and no external deployment/project was created. Vercel settings, approval gates and exact post-deployment smoke steps are in `docs/DEPLOYMENT.md`.

## 6. Limitations and unresolved issues

Browser execution is blocked by this workspace: TCP listening returns EPERM, Chromium launch failed and the browser access host is unavailable. No screenshots or full accessibility results were generated. Fresh dependency advisory and history secret audits remain release gates. Offline npm warned about deprecated development tooling; no clean vulnerability audit is claimed.

The remote agent version, deployed prompt, current MCP schema and Search tier state have not been independently queried. Azure compatibility is checked at import/mock level, not by actual inference. Unknown retrieval schemas intentionally fail closed. Private quotas/history are single-worker process-local, and the public UI and private console are separate. A production multi-tenant service or unified live Next.js UI is not claimed.

## 7. Actual and estimated costs

Actual incremental Azure inference/resource-operation cost attributable to this work: **USD 0; zero Azure requests**. No paid deployments, models, embeddings, vector databases or cloud monitoring were added. Existing account charges were not inspected.

Public static demo inference cost: **USD 0**. Hosting charges are account/plan dependent and unverified. No hosting deployment was performed.

Live test estimate: not yet priced for the user's deployment. Before approval, verify region/deployment input/output rates and retrieval/tool charges, then price a specific 1–3-attempt smoke plan. `docs/COSTS.md` gives the formula and explicit token assumptions. No live test was executed without that estimate. Azure budget alerts are not hard spending limits.

## 8. Remaining actions requiring approval

After browser/security release checks in an unrestricted development environment:

- Approve public repository publication and Vercel project/deployment, with account plan reviewed. Never deploy the private API or Azure secrets.
- Approve a current-price, tightly capped Azure smoke test to verify the existing version/schema; separately approve creating a new immutable agent version if required.
- Approve any GitHub profile/pin changes and LinkedIn publication after reviewing `docs/career` drafts.

Normal local Git initialization/commits also require an environment that permits `.git` writes. No destructive action, history rewrite or visibility change is proposed without explicit approval.

## Authorized source publication addendum

The owner supplied the newly created public repository and approved upload. After the owner restored connector access, GitHub API commits successfully published the guarded backend and frontend to `master`: `81fe2d596db2e8030c4092ab7b855d9fd8f4fa75` and `e8bce4f9da3882f56ffcfd2ce9b83fd375d31da5`, following initial exclusions commit `13111fc1a10aea6b84bac975acc0a7ad15f40447`. Documentation and CI are included in the subsequent publication commit. No force push or visibility change was used. The historical implementation report above predates these remote commits. No website deployment or Azure call was performed.
