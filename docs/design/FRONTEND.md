# Exact consumer frontend specification

Implemented the owner's latest pasted design, superseding the preceding all-yellow revision.

- Navigation: green leaf, lowercase foodguard., Explore food, Behind the AI, working disclosure menu.
- Homepage section order: editorial text hero; white pill search and four topic chips; buttery horizontal spread spotlight; six square pantry photographs in the requested product order; disclosure footer and the three requested links.
- Exact palette tokens: background #FAF8F1, surface #FFFDF7, spotlight #F3E9C9, chips #EEE9D9, green #58774A, ink #30392A, secondary #77766A, allergen #9E5839. Small secondary text on cream uses #706F63, on butter #696659, and spotlight warning #9A5437 to meet 4.5:1 contrast. The specified secondary color is retained on the white search surface. These small contrast adjustments preserve the requested visual direction.
- Actual Playfair Display and DM Sans font files are served locally; no runtime Google Fonts requests. Their SIL Open Font Licenses are included in frontend/public/fonts.
- Search accepts food/ingredient names to filter the pantry, and food questions to invoke the existing guarded deterministic demo. All four topic chips return grounded product-specific information; narrow follow-ups retain exact product context. Unsupported questions retain the existing fallback.
- Consumer answers contain facts, warnings and source references. Technical metadata is kept only in sessionStorage for the separate Behind the AI page; question text is not stored there. Evaluation remains linked from Behind the AI.
- Product pages retain all canonical values and units, separate declared/may-contain warnings, ordered ingredients without invented percentages, additive codes, contextual search and source references.
- All prior accumulated CSS theme overrides were replaced with a single stylesheet organized around the current specification. Backend, Azure integration, guardrails and evaluation logic are unchanged. No new runtime dependencies or Azure resources.

Photography provenance and generation/edit prompts: PHOTOGRAPHY.md.

Local preview: http://127.0.0.1:4173 . Local FastAPI demo API: http://127.0.0.1:8001 (8000 was already occupied). Public static demo intentionally remains independent of private/live inference.
