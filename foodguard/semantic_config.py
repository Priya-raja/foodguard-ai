from azure.search.documents.indexes import SearchIndexClient
from azure.search.documents.indexes.models import (
    SemanticSearch,
    SemanticConfiguration,
    SemanticPrioritizedFields,
    SemanticField,
)

from foodguard.config import config, credential


index_client = SearchIndexClient(
    endpoint=config.SEARCH_ENDPOINT,
    credential=credential,
)


def configure_semantic_search():
    from foodguard.ops import require_mutation

    require_mutation()
    index = index_client.get_index(config.SEARCH_INDEX_NAME)

    semantic_config = SemanticConfiguration(
        name="foodguard-semantic",
        prioritized_fields=SemanticPrioritizedFields(
            title_field=SemanticField(field_name="product_name"),
            content_fields=[SemanticField(field_name="content")],
            keywords_fields=[
                SemanticField(field_name="category"),
                SemanticField(field_name="ingredients"),
                SemanticField(field_name="allergens"),
                SemanticField(field_name="additives"),
            ],
        ),
    )

    index.semantic_search = SemanticSearch(
        default_configuration_name="foodguard-semantic",
        configurations=[semantic_config],
    )

    index_client.create_or_update_index(index)

    print("Semantic configuration created successfully!")


if __name__ == "__main__":
    configure_semantic_search()
