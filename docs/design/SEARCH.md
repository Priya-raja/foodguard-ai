# Search results experience

The homepage has two explicit states. An empty/whitespace-only field shows the original hero, search/chips, spotlight and complete pantry. Any non-empty field immediately activates a compact results layout. The hero, spotlight and default pantry are unmounted, leaving navigation, search and relevant results at the top of the page. Clearing via the field, clear button or empty-state action restores the complete original homepage.

Keyword searches update as the user types. One match gets a responsive product summary with its existing photograph, category, canonical ingredients, separate declared/may-contain facts, sugar/salt with the dataset's 100 g or 100 ml basis, product/source links and contextual question buttons. Multiple matches use the existing product grid. Missing matches explain the six-product demo's scope and offer a pantry reset. “Chocolate” also discovers products with cocoa/Choco in their actual catalog fields; this is keyword discovery, not a new product fact.

Questions run on submit through the existing local guarded demo. Only explicit product-name phrases can resolve a short reference (e.g. chips → Classic Potato Chips); unknown qualifiers remain unknown. Ingredient matches are not used as question evidence. Ambiguous product-name references request a single selection. Original scope, injection and missing-evidence fallbacks remain in the demo engine.

The latest answer appears directly below search, followed by relevant product information and citations. Earlier exchanges remain in a collapsed history, and follow-ups retain exact context. A follow-up triggered below a long result returns the search/answer area into view without changing the URL hash or opening the mobile keyboard. Clearing/editing invalidates pending responses so an old answer cannot restore results after reset.

Changed frontend only. Backend, palette, typefaces, existing photography, guardrail engine and private Azure integrations are unchanged. Consumer search remains a deterministic static demo; no inference endpoint is connected.

Verification: 10 pure frontend tests; 15 browser tests across 1440px, 768px and 390px; production build/TypeScript and ESLint. Browser checks cover chips, chocolate, unknown products, milk questions, context, unknown qualifiers, units, early result visibility, empty-state reset, button/field clearing, pending-response cancellation, no pantry hash jumps, existing product pages/navigation, image decoding and automated accessibility scans.

Screenshots: docs/screenshots/{desktop,tablet,mobile}-search-{chips,chocolate,answer}.png. Original homepage/product screenshots are also refreshed. Local preview: http://127.0.0.1:4173 .
