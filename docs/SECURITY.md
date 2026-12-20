# Security boundary

This is a synthetic-data portfolio. It is not a certified food safety service.

## Public demo

Static export only; local JSON plus deterministic TypeScript. No Azure SDK, server route, inference URL or credential is bundled. Vercel headers restrict `connect-src 'none'` to prevent browser fetch/XHR/WebSocket calls in the public deployment. Next.js inline hydration currently requires `script-src 'unsafe-inline'`; no HTML insertion or model HTML rendering is used. The production domain has been verified anonymously with these headers; its public /api/chat path returns 404.

## Private local API

Bind `127.0.0.1`, one worker, no public tunnels. A bearer token of at least 32 characters and explicit paid-call approval flag are mandatory in live mode. The private console holds the token in memory only; closing the page discards it. The app checks loopback clients, restricts CORS to a local frontend origin, validates question/body limits, uses opaque session IDs and returns generic errors. Conversations are scoped to the single private owner. It is not suitable for multiple independent live users sharing one token.

CORS is not authentication. Per-process budgets/rate limits reset on restart and cannot act as Azure hard spending limits. Bearer authentication should be replaced with Entra login and server-side sessions for a future authenticated production product; multi-worker deployment needs durable quotas and shared session storage. No public live deployment is approved.

Only allowlisted request/SDK metadata is logged. No questions, credentials, raw exceptions, tool payloads, subscription IDs or remote conversation IDs are intentionally emitted by the API. Do not enable SDK HTTP debug logs. Configure `--no-access-log` when launching Uvicorn. Legacy diagnostics now omit raw references/arguments and require explicit live or resource-mutation opt-ins.

## Evidence and prompt injection

Scope checks are not a comprehensive injection defense. Model output text never becomes product facts in the API: full canonical content, matching local ID and a fresh source reference are required. Instructions embedded in changed evidence fail the exact-content validator. Agent arguments cannot be treated as retrieved data. Ambiguous/unknown references clear prior context; missing evidence/citations fail closed. These controls reduce a narrow class of unsupported outputs, not all possible attacks.

## Secret audit and supply chain

The private root `.env` remains ignored and is never copied into the public frontend. The publication scanner checks known private endpoint/resource values and token/key patterns without printing values. Gitleaks 8.30.1 scans the staged publication files, static export and actual repository history with redacted output. Two historical nutrition field-name false positives were confirmed; `.gitleaks.toml` allowlists only those exact schema-key values while retaining all default rules. No files or whole credential rules are excluded by that exception.

The initial JavaScript audit found nine affected build/lint dependency entries. Patched npm overrides and the lockfile resolve them; the final npm audit reports zero known vulnerabilities. pip-audit 2.10.1 also reports zero known Python vulnerabilities with no skipped packages. GitHub Actions repeats dependency audits. A further redacted Gitleaks scan of 21 actual production HTML/JavaScript/CSS files found no secrets. Results are time-bound and not proof that every vulnerability or secret type is absent. See [release verification](TEST_RESULTS.md).

The release gate in scripts/check_public_demo.py rejects frontend API routes, source-level network/environment/server dependencies, non-static/private artifacts, backend rewrites, inference/service URLs and missing public CSP isolation. Browser tests prove the catalog, demo questions and follow-ups work offline. Production response headers have been verified after owner approval. The project uses Other/static with an out/ artifact and zero environment variables; no public inference route exists.

## Reporting

Report suspected issues privately to the repository owner through an approved channel. Do not publish tokens, customer food information, raw model traces or private Azure resource identifiers in GitHub issues.
