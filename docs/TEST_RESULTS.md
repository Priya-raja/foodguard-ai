# Release verification — 2026-12-20

All results below are observed local checks, not promises of cloud-agent quality.

| Check | Result |
| --- | --- |
| Python 3.13 backend suite (`FOODGUARD_MODE=demo`, paid test disabled) | 37 passed; 1 paid live test skipped |
| Ruff lint and format | Passed; 30 Python files formatted |
| uv lock consistency | Passed; 45 packages resolved |
| Frontend unit/search tests | 10 passed |
| ESLint and TypeScript | Passed |
| Next.js production static export | Passed; home, architecture, evaluation and six product pages generated |
| Playwright Chromium at 1440×1000, 768×1024 and 390×844 | 18 passed |
| Automated axe scans | No violations in tested home, product, active-search, answer and unknown-product states |
| Offline public-demo tests | Keyword search, milk question and nutritional follow-up passed with networking disabled |
| Deterministic Python evaluation | 10/10 scenarios; zero Azure calls |
| npm audit after remediation | Zero known vulnerabilities of every severity |
| pip-audit 2.10.1 | Zero known vulnerabilities; no skipped packages |
| Publication-value scan | Passed; no known private configuration value found in publishable source/build |
| Public static/inference boundary gate | Passed |
| Gitleaks 8.30.1 existing Git history | Four commits scanned; two canonical nutrition field-name false positives confirmed; exact secret-value allowlist; final scan clean |

## Dependency remediation

The initial npm audit reported nine affected dependency entries (one critical, five high, three moderate) in build/lint tooling. The release pins patched transitive versions via npm overrides: brace-expansion 2.1.8, cross-spawn 7.1.1, glob 15.0.9, minimatch 11.0.19 for versions >=7, and postcss-selector-parser 6.1.6 for the existing 6.x branch. Existing minimatch 3.x callers retain their compatible API. Node.js is pinned to 24.x. The approved design and Next.js/React/Tailwind versions are unchanged.

## Secret-scan scope

Gitleaks initially flagged assignments to the public schema key `nutrition_per_100g` in foodguard/catalog.py and foodguard/guardrails.py. These are field names, not credentials. `.gitleaks.toml` keeps all default rules and allowlists only exact secret values `nutrition_per_100g` or `nutrition_per_100ml`; it does not ignore files or entire rules. Actual `.env` files remain excluded from source publication and deployment.

The existing known-value/pattern scanner is complementary, not a complete credential inventory. History and staged source/build scans must be recorded before publication. No credential rotation or Git-history rewrite is required by the two reviewed false positives.

## Browser evidence

Actual screenshots in docs/screenshots include desktop/tablet/mobile home, product, chips search, chocolate results, cited answer and friendly pantry suggestions. Tests verify all six product routes, every supplied nutrition value/unit, separate declared/may-contain warnings, source references, clear/reset behavior, pending-answer cancellation, contextual follow-ups, accessible menu/keyboard navigation, local image/font loading and no horizontal overflow.

Automated scans do not constitute a full manual screen-reader audit or WCAG certification.

## Remote gates

The pre-release repository head 1fa83ad55be7499ae8c312b3b47c77c00d75097b had a successful GitHub Actions run. This does not prove the new release commit passes; the new commit must be pushed and its own run verified.

Vercel account/plan checked read-only: active Hobby account, no existing FoodGuard project. Public deployment and hosted URL/header verification await owner approval. No paid Azure test, new Azure resource or public Python API deployment was performed.
