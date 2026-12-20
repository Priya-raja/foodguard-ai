# FoodGuard implementation plan

## Audit — 2026-12-20
- No `.git` directory or ancestor repository: no history or deployed baseline recoverable here. Do not invent version 1 instructions or results.
- All 13 original Python modules and six synthetic products inspected. No tests or documentation existed.
- Installed: azure-ai-projects 2.2.0, openai 2.9.0, azure-search-documents 12.1.0, azure-identity 1.27.1, requests 2.34.2. Preserve versions and existing resources.
- Local agent prompt contains proposed v2 restrictions; deployed version unverified. Imports construct clients and require all environment variables. CLI prints conversation/resource IDs and raw tool outputs. API code must not expose these.
- Existing minimal/extractive KB setup, BM25, semantic configuration, Entra credential and MCP connection code preserved. Prior successful cloud operation is user-reported, not independently retested.
- No unused existing dependency: requests is used for ARM connection setup. No embeddings needed.

## Milestones and acceptance
1. Preserve initial source snapshot; keep Azure provisioning commands manual only.
2. Implement independent product resolution, strict evidence validation, structured rendering, disclosure and safety restrictions; deterministic adversarial tests pass.
3. FastAPI with typed schemas, bounded private sessions, access control, limits, safe errors and dependency injection; mocked integration tests pass.
4. Static Next.js portfolio using local data only; product search, conversation, architecture and actual evaluation pages; lint/types/build pass; mobile/keyboard smoke tests.
5. Reusable JSON/Markdown evaluation reports; demo/mock and live results clearly separated; live disabled unless explicitly opted in with a capped request count.
6. Security, architecture, setup, career materials, CI and deployment instructions; scan publication files for secrets.
7. Public deployment and profile publication require user approval after review. No external resources created automatically.

## Risks
- Preview Foundry IQ APIs and MCP output schema may change; pin installed SDKs and fail closed for unrecognized evidence.
- No baseline artifact or cloud version confirmation; record comparison as unverified rather than fabricate.
- Local access controls and in-memory limits are for a single private local worker, not a multi-tenant production service.
- Synthetic information must never imply real food safety. Citation presence does not establish correctness; local evidence must match all product fields.
- Package network access may be restricted; use existing local caches when possible and report verification gaps.

## Costs
Local development, mocked tests, static demo inference: USD 0 incremental Azure spend. No Azure calls authorized or made.
Potential live smoke test: request budget 1–3, input/output caps and tool calls still incur deployment-specific charges. Before execution, verify current Azure pricing and calculate input tokens × input rate + output tokens × output rate + retrieval/tool charges. USD 5 is a planning budget, not a hard cap; budget alerts do not stop charges. Cloud deployment/version creation requires approval.

## Consumer pantry redesign — 2026-12-20

Use the supplied pantry reference for cream/butter/sage styling, editorial hierarchy and food photography. Replace the chat-first landing page with pantry browsing and statically generated product pages for all six canonical products. Keep FastAPI, private Azure access, evaluation and architecture intact. Add contextual local questions, original locally stored photography, exact nutrition units, separate allergen warnings and source disclosures. Verify production export, pure engine tests and desktop/mobile browser journeys. Preview locally; do not deploy, push or invoke Azure inference.
