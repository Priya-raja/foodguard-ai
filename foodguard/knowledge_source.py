from azure.search.documents.indexes import SearchIndexClient
from azure.search.documents.indexes.models import (
    SearchIndexKnowledgeSource,
    SearchIndexKnowledgeSourceParameters,
)

from foodguard.config import config, credential


index_client = SearchIndexClient(
    endpoint=config.SEARCH_ENDPOINT,
    credential=credential,
)


def create_knowledge_source():
    from foodguard.ops import require_mutation

    require_mutation()
    knowledge_source = SearchIndexKnowledgeSource(
        name=config.KNOWLEDGE_SOURCE_NAME,
        description=(
            "FoodGuard product knowledge source containing "
            "food ingredients, allergens, additives "
            "and nutritional information."
        ),
        search_index_parameters=SearchIndexKnowledgeSourceParameters(
            search_index_name=config.SEARCH_INDEX_NAME,
        ),
    )

    result = index_client.create_or_update_knowledge_source(knowledge_source)

    print(f"Knowledge source created: {result.name}")


if __name__ == "__main__":
    create_knowledge_source()
