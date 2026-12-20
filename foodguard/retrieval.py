from azure.search.documents import SearchClient

from foodguard.config import config, credential


search_client = SearchClient(
    endpoint=config.SEARCH_ENDPOINT,
    index_name=config.SEARCH_INDEX_NAME,
    credential=credential,
)


def search_products(query: str, top: int = 3):
    from foodguard.ops import require_live

    require_live()
    results = search_client.search(
        search_text=query,
        top=top,
    )

    for result in results:
        print(f"Product: {result['product_name']}")
        print(f"Score: {result['@search.score']}")
        print(f"Ingredients: {result['ingredients']}")
        print(f"Allergens: {result['allergens']}")
        print("-" * 50)


def filter_products(filter_expression: str):
    from foodguard.ops import require_live

    require_live()
    results = search_client.search(
        search_text="*",
        filter=filter_expression,
    )

    for result in results:
        print(result["product_name"])


if __name__ == "__main__":
    print("\nTEST 1: Product search")
    search_products("chocolate spread")

    print("\nTEST 2: Allergen filtering")
    filter_products("allergens/any(a: a eq 'Milk')")

    print("\nTEST 3: Low sugar products per 100g")
    filter_products("sugar_g lt 5 and nutrition_basis eq '100g'")
