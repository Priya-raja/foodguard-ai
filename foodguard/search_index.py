from azure.search.documents.indexes import SearchIndexClient
from azure.search.documents.indexes.models import (
    SearchIndex,
    SimpleField,
    SearchableField,
    SearchField,
    SearchFieldDataType,
)

from foodguard.config import config, credential


index_client = SearchIndexClient(
    endpoint=config.SEARCH_ENDPOINT,
    credential=credential,
)


def create_index():
    from foodguard.ops import require_mutation

    require_mutation()
    fields = [
        SimpleField(
            name="id",
            type=SearchFieldDataType.String,
            key=True,
            filterable=True,
        ),
        SearchableField(
            name="product_name",
            type=SearchFieldDataType.String,
            filterable=True,
            sortable=True,
        ),
        SearchableField(
            name="category",
            type=SearchFieldDataType.String,
            filterable=True,
            facetable=True,
        ),
        SearchableField(
            name="ingredients",
            type=SearchFieldDataType.String,
        ),
        *[
            SearchField(
                name=field,
                type=SearchFieldDataType.Collection(SearchFieldDataType.String),
                searchable=True,
                filterable=True,
                facetable=True,
            )
            for field in ["allergens", "may_contain", "additives"]
        ],
        *[
            SimpleField(
                name=field,
                type=SearchFieldDataType.Double,
                filterable=True,
                sortable=True,
            )
            for field in ["sugar_g", "salt_g"]
        ],
        SimpleField(
            name="nutrition_basis",
            type=SearchFieldDataType.String,
            filterable=True,
        ),
        SearchableField(
            name="content",
            type=SearchFieldDataType.String,
        ),
        SimpleField(
            name="source",
            type=SearchFieldDataType.String,
        ),
    ]

    index = SearchIndex(
        name=config.SEARCH_INDEX_NAME,
        fields=fields,
    )

    result = index_client.create_or_update_index(index)

    print(f"Index created: {result.name}")


if __name__ == "__main__":
    create_index()
