# Production launch procedure

## Prepared release

The owner approved the current design and functionality. Release work must not add features, expand the six-product catalog or provision Azure resources. Source publication to Priya-raja/foodguard-ai is authorized. Its current visibility is public; no visibility change is authorized without another approval.

Vercel read-only checks confirmed account `priya-raja`, scope `priyarajas-projects`, active Hobby plan and no existing FoodGuard project. The owner explicitly requires approval before public demo deployment. No Vercel project or deployment has been created by this release preparation.

## Hosting target

- New project name: `foodguard-ai`, subject to availability.
- Owner's existing Hobby account; personal/non-commercial demo only.
- Root: `frontend`; Node.js 24; install `npm ci`; build `npm run build`; static output `out`.
- No environment variables, paid add-ons, hosted FastAPI, server functions, image optimization service, new domain or Azure resources.
- Security headers: `frontend/vercel.json`, including `connect-src 'none'`.
- `.vercelignore` additionally excludes environment files, keys and local caches/build/test output from a source upload.

The public website uses only local static product data and browser-side deterministic answers. `scripts/check_public_demo.py` rejects a non-static configuration, frontend network invocations, environment/server dependencies, API routes, backend rewrites, private artifacts or inference/service URLs. The publication scanner separately compares source/build files with known private root configuration values.

## Approval boundary

After all checks pass and the source commit/CI are reviewable, ask the owner to approve creating and publishing this exact Hobby static project. Do not deploy a temporary/anonymous site, run `vercel link`, create a project or invoke `vercel --prod` before approval. Do not accept a Pro trial or billable integration. Account-plan changes, repository visibility changes or billable services require separate explicit approval.

## Deployment after approval

From `frontend/`, with the existing login:

```bash
vercel whoami
vercel --prod --scope priyarajas-projects
```

Review prompts: project `foodguard-ai`, correct account, no environment values and static output only. The first deployment may be production even without `--prod`, so no preview should be created before approval either. Do not upload the repository root, which contains the ignored private `.env` and Python integration.

Do not assume the final domain from the project name. Capture the actual returned URL and inspect that specific deployment.

## Required live verification

1. Confirm the deployment completes and the HTTPS home URL returns 200 without authentication for public visitors.
2. Verify `/architecture/`, `/evaluation/` and all six `/products/food-00N/` deep links, including direct reloads.
3. Check the actual response CSP, `X-Content-Type-Options`, frame restrictions, referrer policy and permissions policy.
4. Run browser checks at 1440px, 768px and 390px: home, images/fonts, menu/keyboard navigation, search, unknown products, suggested links, contextual questions and follow-ups. Check horizontal overflow and accessibility.
5. Verify public requests do not contact an inference endpoint; confirm search/questions still work with the browser offline after initial page load.
6. Confirm no deployed server functions or Python/API deployment, and no Azure environment variables in the public project.
7. Only then add the verified URL, deployment identifier and results to README and release notes, commit that documentation and verify CI for the documentation commit.

## Private demonstrations

Keep the FastAPI/Microsoft Foundry path local and separate. Bind to 127.0.0.1, one worker, private bearer token, explicit existing agent version and separately approved paid-call opt-in. The root `.env` stays ignored and is never copied to Vercel. Public static hosting does not enable the private inference integration.

## Rollback

Retain the verified static export and source commit. If a deployed check fails, report it and use the account's previous known-good deployment only with appropriate authorization; for an initial release there may be no earlier deployment. Do not delete unrelated projects, mutate Azure resources, change billing or rewrite Git history.
