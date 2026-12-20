# Release and deployment

## Current status

Static production export built locally. Vercel CLI is installed, but account authentication and network deployment access were not verified. A Vercel plugin was discoverable but not installed; no connector was installed or authorized. No Vercel project was created and no deployment URL exists to verify. The owner subsequently created the public GitHub repository and authorized source upload to https://github.com/Priya-raja/foodguard-ai; repository visibility was not changed.

The filesystem policy blocks `.git` writes. `git init` returned `Operation not permitted`; there was no existing Git repository. No local commit was possible and no history was rewritten. The subsequent authorized source upload uses the connected GitHub API to create remote commits. Suggested commit sequence once normal Git access is available:

1. `chore: preserve existing Foundry integration and audit`
2. `feat: add evidence guardrails and private API`
3. `test: add deterministic evaluations and mocked integration coverage`
4. `feat: add static food intelligence portfolio`
5. `docs: add security deployment and career materials`

Inspect and stage changes explicitly; never stage `.env`, `.venv`, `node_modules`, `.next` or private SDK logs. An incremental initial snapshot cannot be reconstructed as real prior commits from this folder. Do not fabricate Git dates or a nonexistent baseline commit.

## Before publication

Run local checks from README, a fresh network dependency audit, full Git-history secret scanning once history exists, browser/mobile/keyboard checks and an accessibility scan. Verify all four curated API scenarios and all frontend boundary scenarios. Browser tests are provided but were blocked here: local listening ports return `EPERM`, headless Chromium cannot launch and the connected browser host is unavailable. No screenshot or WCAG compliance result is claimed.

Review the default static demo: no `fetch` or live mode in `frontend/src`, no Azure SDK or environment values in the bundle, actual local report displayed. Run `uv run python scripts/scan_secrets.py` after `npm run build`. The private console's same-origin fetch is under `foodguard/web`, never copied to the public build.

Obtain the owner's approval for public publication and Vercel project creation after checks are complete. Verify account plan and any hosting charges. Do not upload root `.env` or deploy the Python API.

## Vercel settings after approval

- Root directory: `frontend`
- Framework: Next.js
- Node.js: 24
- Install: `npm ci`
- Build: `npm run build`
- Output: `out`
- Environment variables: none required; do not add Azure credentials
- Headers: `frontend/vercel.json`

From an authenticated terminal after approval:

```bash
cd frontend
vercel whoami
vercel
# Review the preview, headers, mobile layout and all interactions first.
vercel --prod
```

The first command is read-only. The latter commands may create external projects or publish and require approval. Do not run them blindly. A static export needs no hosted Python backend.

## Verify the actual URL

1. Open the returned HTTPS URL and `/architecture/` and `/evaluation/` directly, including refresh.
2. Verify HTTP success, CSP, `X-Content-Type-Options`, frame restrictions and no unexpected outbound requests.
3. Search/filter all six products; ask allergy, nutrition, ingredient and follow-up questions; test unknown product and injection examples.
4. Confirm disclosure stays visible while scrolling, keyboard navigation/focus, mobile overflow and screen-reader labels.
5. Inspect developer insights: local demo, no model invocation, empty MCP calls and no invented token counts.
6. Shut down/disconnect Azure and verify the public site still works.
7. Only then record the verified URL and real screenshots in README.

For rollback, retain the known static build and use the hosting account's approved deployment rollback. Do not delete cloud resources or change repo visibility without approval.
