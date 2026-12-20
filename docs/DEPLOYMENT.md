# Production deployment

## Verified live demo

**https://foodguard-ai-delta.vercel.app**

Verified anonymously on 2026-12-20 after explicit owner approval. Production deployment `dpl_5ivdDa6mAxKf6FA8jTsPBZFVVaMi` is READY on the owner's existing active Hobby plan. The build machine used the basic plan default. No paid service, Azure resource, custom domain purchase or public Python backend was added.

The approved source release and career-folder cleanup both passed GitHub Actions. The final release-record/static-configuration commit is checked separately before handover. Career drafts are absent from the current repository; normal historical commits were retained.

## Static hosting settings

- Project: `foodguard-ai`; scope: `priyarajas-projects`.
- Source root: `frontend`; Node.js: 24.x; install: `npm ci`; build: `npm run build`; output: `out`.
- Hosting preset: **Other/static**, represented by `framework: null` in frontend/vercel.json.
- No project environment variables, databases, paid add-ons, image-optimization service or hosted FastAPI.
- Public CSP and other security headers are in frontend/vercel.json and have been checked on the actual HTTPS domain.
- Git auto-deployment is not connected. GitHub pushes do not silently publish the website.

The first attempt used the Next.js hosting preset with outputDirectory out; Vercel then expected a server routes manifest in the static directory and rejected the build. Changing only the hosting preset to Other/static fixed the mismatch. The current official CLI 69.6.0 was used; Node.js 24 is confirmed by deployment metadata. No approved page design, typography, colour, image or feature was changed.

Vercel documents framework:null as the [Other preset](https://vercel.com/docs/project-configuration/vercel-json#framework). The application remains Next.js; only the host serves its completed static export instead of expecting a server build.

## Reproduce an approved deployment

Use a currently approved source commit. Do not upload the repository root, which contains the ignored private configuration and Python integration.

```bash
cd frontend
npm ci
npm run lint
npm run typecheck
npm test
npm run build
python3 ../scripts/check_public_demo.py
# Link only when this local directory is not already linked:
npx --yes vercel@69.6.0 link --yes --project foodguard-ai --scope priyarajas-projects
# Only after approval for the production update:
npx --yes vercel@69.6.0 deploy --prod --yes --scope priyarajas-projects
```

No environment variables are required. `.vercelignore` excludes environment files, keys, build/test output and caches from source upload. Root/frontend .gitignore rules exclude local .vercel identifiers. Do not add Azure secrets to Vercel, connect a paid integration, accept a Pro trial or change billing/visibility without owner approval.

## Verified production checks

- Public access without a Vercel login or bypass token.
- HTTP 200 for home, architecture, evaluation and all six product deep links.
- Actual CSP: connect-src 'none', frame-ancestors 'none', form-action 'self', local images/fonts/scripts only; nosniff, DENY, referrer and permissions headers present.
- Public `/api/chat` returns 404; the private API is not deployed.
- 18 Playwright checks passed at 1440px, 768px and 390px against the production URL. Menu/keyboard navigation, existing typography/photography, product facts, search/clearing, questions, follow-ups, unknown-product suggestions and overflow checked.
- Automated axe scans passed for tested pages/states. This is not a complete manual accessibility certification.
- After loading the public page, keyword search, questions and follow-ups passed with the browser offline.
- Live screenshots are stored under docs/screenshots/public-*.png; structured HTTP/test evidence is in docs/release/VERIFICATION.json.

Repeat the same browser checks against a future approved domain:

```bash
FOODGUARD_PUBLIC_URL=https://foodguard-ai-delta.vercel.app npm run test:e2e
```

## Private demonstrations

The existing Microsoft Foundry/FastAPI path is preserved locally, separately authenticated and not linked from the public demo. Bind 127.0.0.1, one worker, private bearer token, an existing verified agent version and a separately approved paid-call opt-in. Root .env stays ignored. The paid live test was intentionally skipped during launch; no new cloud-agent correctness claim is made.

## Rollback and limits

Retain the current known-good deployment identifier and verified source. A future rollback should target a verified working deployment, not the failed first attempt. Do not delete unrelated projects or mutate Azure resources. Hobby is for personal/non-commercial use with included-usage limits; see the current [Hobby plan](https://vercel.com/docs/plans/hobby).
