# Security boundary

This is a synthetic-data portfolio. It is not a certified food safety service.

## Public demo

Static export only; local JSON plus deterministic TypeScript. No Azure SDK, server route, inference URL or credential is bundled. Vercel headers restrict `connect-src 'none'` to prevent browser fetch/XHR/WebSocket calls in the public deployment. Next.js inline hydration currently requires `script-src 'unsafe-inline'`; no HTML insertion or model HTML rendering is used. Restrictive headers are configuration, not verified deployed headers.

## Private local API

Bind `127.0.0.1`, one worker, no public tunnels. A bearer token of at least 32 characters and explicit paid-call approval flag are mandatory in live mode. The private console holds the token in memory only; closing the page discards it. The app checks loopback clients, restricts CORS to a local frontend origin, validates question/body limits, uses opaque session IDs and returns generic errors. Conversations are scoped to the single private owner. It is not suitable for multiple independent live users sharing one token.

CORS is not authentication. Per-process budgets/rate limits reset on restart and cannot act as Azure hard spending limits. Bearer authentication should be replaced with Entra login and server-side sessions for a future authenticated production product; multi-worker deployment needs durable quotas and shared session storage. No public live deployment is approved.

Only allowlisted request/SDK metadata is logged. No questions, credentials, raw exceptions, tool payloads, subscription IDs or remote conversation IDs are intentionally emitted by the API. Do not enable SDK HTTP debug logs. Configure `--no-access-log` when launching Uvicorn. Legacy diagnostics now omit raw references/arguments and require explicit live or resource-mutation opt-ins.

## Evidence and prompt injection

Scope checks are not a comprehensive injection defense. Model output text never becomes product facts in the API: full canonical content, matching local ID and a fresh source reference are required. Instructions embedded in changed evidence fail the exact-content validator. Agent arguments cannot be treated as retrieved data. Ambiguous/unknown references clear prior context; missing evidence/citations fail closed. These controls reduce a narrow class of unsupported outputs, not all possible attacks.

## Secret audit and supply chain

The initial folder contained no `.git`, so no local history could be reviewed. `.env` remains untouched and ignored. A publication scan passes over source/build files without printing secret values. It checks known private endpoint/resource values, common GitHub token patterns, private key markers and UUID identifiers. This is limited pattern matching; it does not establish that every secret type is absent. Run a full approved secret scanner on actual Git history before publication, and rotate any discovered credentials. Do not rewrite history without approval.

Azure SDK versions were not upgraded. Added runtime and development packages are locked. A fresh online `npm audit`/Python vulnerability audit was not possible with restricted network access. Offline npm reported deprecated ESLint 9.39.5 and glob 10.5.0 in development tooling. Review advisories and compatible upgrades before public launch; no clean vulnerability audit is claimed. These packages are not a Python inference endpoint and the published artifact is static, but CI/build supply-chain risk still matters.

## Reporting

Report suspected issues privately to the repository owner through an approved channel. Do not publish tokens, customer food information, raw model traces or private Azure resource identifiers in GitHub issues.
