import json

from azure.search.documents import SearchClient

from foodguard.config import config, credential


search_client = SearchClient(
    endpoint=config.SEARCH_ENDPOINT,
    index_name=config.SEARCH_INDEX_NAME,
    credential=credential,
)


def load_products():
    file_path = config.DATA_DIR / "food_products.json"

    with open(file_path, encoding="utf-8") as file:
        return json.load(file)


def transform_product(product):
    if "nutrition_per_100g" in product:
        nutrition = product["nutrition_per_100g"]
        basis = "100g"
    else:
        nutrition = product["nutrition_per_100ml"]
        basis = "100ml"

    content = f"""
    Product: {product["product_name"]}
    Category: {product["category"]}
    Ingredients: {product["ingredients"]}
    Allergens: {", ".join(product["allergens"]) or "None listed"}
    May contain: {", ".join(product["may_contain"]) or "None listed"}
    Additives: {", ".join(product["additives"]) or "None listed"}

    Nutrition per {basis}:
    Energy: {nutrition["energy_kcal"]} kcal
    Sugar: {nutrition["sugar_g"]} g
    Fat: {nutrition["fat_g"]} g
    Saturated fat: {nutrition["saturated_fat_g"]} g
    Protein: {nutrition["protein_g"]} g
    Fiber: {nutrition["fiber_g"]} g
    Salt: {nutrition["salt_g"]} g

    Source: {product["source"]}
    """.strip()

    return {
        "id": product["id"],
        "product_name": product["product_name"],
        "category": product["category"],
        "ingredients": product["ingredients"],
        "allergens": product["allergens"],
        "may_contain": product["may_contain"],
        "additives": product["additives"],
        "sugar_g": nutrition["sugar_g"],
        "salt_g": nutrition["salt_g"],
        "nutrition_basis": basis,
        "content": content,
        "source": product["source"],
    }


def ingest_documents():
    from foodguard.ops import require_mutation

    require_mutation()
    products = load_products()

    documents = [transform_product(product) for product in products]

    results = search_client.upload_documents(documents=documents)

    for result in results:
        if result.succeeded:
            print(f"Uploaded: {result.key}")
        else:
            print(f"Failed: {result.key} - {result.error_message}")

    successful = sum(result.succeeded for result in results)

    print(f"\nSuccessfully uploaded: {successful}/{len(documents)}")


if __name__ == "__main__":
    ingest_documents()
