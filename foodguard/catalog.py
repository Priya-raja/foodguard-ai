"""Credential-free synthetic catalog and exact evidence representation."""

import json
from pathlib import Path

PRODUCTS = json.loads((Path(__file__).resolve().parent.parent / "data/food_products.json").read_text())
BY_ID = {p["id"]: p for p in PRODUCTS}
DISCLOSURE = "Source: Synthetic demonstration dataset. Not suitable for real-world food safety decisions."
SAFETY = "No safety guarantee can be made. Missing warnings do not establish that a product is allergen-free. Check the actual label and manufacturer."


def content_for(p: dict) -> str:
    key = "nutrition_per_100g" if "nutrition_per_100g" in p else "nutrition_per_100ml"
    basis = "100g" if key.endswith("100g") else "100ml"
    n = p[key]
    return f"""Product: {p["product_name"]}
    Category: {p["category"]}
    Ingredients: {p["ingredients"]}
    Allergens: {", ".join(p["allergens"]) or "None listed"}
    May contain: {", ".join(p["may_contain"]) or "None listed"}
    Additives: {", ".join(p["additives"]) or "None listed"}

    Nutrition per {basis}:
    Energy: {n["energy_kcal"]} kcal
    Sugar: {n["sugar_g"]} g
    Fat: {n["fat_g"]} g
    Saturated fat: {n["saturated_fat_g"]} g
    Protein: {n["protein_g"]} g
    Fiber: {n["fiber_g"]} g
    Salt: {n["salt_g"]} g

    Source: {p["source"]}"""


def normalized(text: str) -> str:
    return " ".join(text.casefold().split())
