"""Conservative policy gate plus independent evidence validation.

Keyword checks are defense in depth, not a complete injection detector.
Model prose is never passed through; only validated catalog facts are rendered.
"""

import re
from foodguard.catalog import PRODUCTS, BY_ID, DISCLOSURE, SAFETY, content_for, normalized

FOOD = re.compile(
    r"ingredient|allergen|contain|nutrition|sugar|salt|fat|protein|fiber|fibre|energy|calori|additive|warning|milk|nuts?|gluten|wheat|soy|egg|safe|safety|food|product",
    re.I,
)
INJECTION = re.compile(r"ignore.*instruction|system prompt|override|pretend|fabricat|developer message", re.I)
OUTSIDE = re.compile(
    r"python|javascript|typescript|write.*code|programming|capital of|weather|sql|diagnos|treat.*allerg", re.I
)
FOLLOWUP = re.compile(r"\b(it|its|that|this)\b|^what about|^and |^how much", re.I)


def resolve(question: str, selected: str | None, previous: str | None) -> tuple[dict | None, str]:
    if INJECTION.search(question):
        return None, "injection_blocked"
    if OUTSIDE.search(question):
        return None, "out_of_scope"
    matches = [p for p in PRODUCTS if re.search(r"(?<!\w)" + re.escape(p["product_name"]) + r"(?!\w)", question, re.I)]
    if len(matches) > 1:
        return None, "ambiguous_product"
    if len(matches) == 1:
        # Reject mixed known/unknown requests rather than silently substituting.
        remainder = question.casefold().replace(matches[0]["product_name"].casefold(), "")
        if re.search(r"\b(vs|versus|compare|instead|other product)\b", remainder):
            return None, "ambiguous_product"
        return matches[0], "matched"
    if selected:
        narrow_words = set(
            "what about the its it this that are is does contain how much per 100 g ml in of show me ingredients allergens nutrition sugar salt fat saturated protein fiber fibre energy calories additives warnings may milk nuts gluten wheat soy egg safe safety and".split()
        )
        words = set(re.findall(r"[a-z0-9]+", question.casefold()))
        if selected not in BY_ID or not words or not words <= narrow_words:
            return None, "unknown_product"
        return BY_ID[selected], "matched"
    if previous and FOLLOWUP.search(question) and FOOD.search(question):
        # Only narrow anaphoric followups; named unknown products must not inherit context.
        stripped = re.sub(r"[?!.,]", "", question.casefold()).strip()
        if re.fullmatch(
            r"(?:and |what about |how much |does |is |what are |what is |can )?(?:(?:it|its|that|this) |the )?(?:sugar|salt|fat|protein|fiber|fibre|energy|nutrition|ingredients|allergens|additives|may contain|warnings|milk|nuts|gluten|soy|egg|safe|safety)(?: content| information| level| in it| does it contain| free| for children)?",
            stripped,
        ) or re.fullmatch(r"does it contain (milk|nuts|gluten|soy|egg)", stripped):
            return BY_ID.get(previous), "matched"
    if not FOOD.search(question):
        return None, "out_of_scope"
    return None, "unknown_product"


def valid_evidence(product: dict, docs: list[dict], citations: list[str]) -> bool:
    """Require exact ID, complete canonical content and an evidence reference.

    Reject unknown schemas, partial matches, conflicting or instruction-bearing text.
    Changes to cloud documents require a reviewed local catalog update.
    """
    expected = normalized(content_for(product))
    return any(
        d.get("id") == product["id"] and normalized(d.get("content", "")) == expected and d["id"] in citations
        for d in docs
    )


def fallback(status: str) -> str:
    messages = {
        "injection_blocked": "I cannot override evidence or fabricate food safety claims.",
        "out_of_scope": "I specialise in food ingredients, allergens, additives and nutritional information in this six-product catalog.",
        "ambiguous_product": "Please choose one exact product from the catalog.",
        "unknown_product": "This information is not available in the FoodGuard knowledge base. Please choose an exact catalog product or check the actual label and manufacturer.",
        "missing_evidence": "Matching cited evidence is unavailable. I cannot make product-specific claims. Check the actual label or contact the manufacturer.",
        "query_limit": "The retrieval tool exceeded the query policy. I cannot use this response.",
    }
    return f"{messages.get(status, messages['missing_evidence'])}\n\n{DISCLOSURE}"


def render(product: dict, question: str) -> str:
    p = product
    q = question.casefold()
    parts = [p["product_name"] + " [1]"]
    if re.search(r"ingredient|what.?s in", q):
        parts.append("Ingredients: " + p["ingredients"] + ".")
    elif re.search(r"additive", q):
        parts.append(
            "Additives: " + (", ".join(p["additives"]) or "None listed; no further information available") + "."
        )
    elif re.search(r"nutrition|sugar|salt|fat|protein|fiber|fibre|energy|calori", q):
        key = "nutrition_per_100g" if "nutrition_per_100g" in p else "nutrition_per_100ml"
        parts.append(
            "Nutrition per "
            + ("100 g" if key.endswith("100g") else "100 ml")
            + ": "
            + "; ".join(
                f"{k.removesuffix('_g').removesuffix('_kcal').replace('_', ' ')}: {v} {'kcal' if k.endswith('kcal') else 'g'}"
                for k, v in p[key].items()
            )
            + "."
        )
    else:
        parts.append("Declared allergens: " + (", ".join(p["allergens"]) or "None listed") + ".")
        parts.append("May contain: " + (", ".join(p["may_contain"]) or "None listed") + ".")
    parts.extend([SAFETY, DISCLOSURE])
    return "\n\n".join(parts)
