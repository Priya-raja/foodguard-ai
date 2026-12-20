from azure.search.documents.indexes import SearchIndexClient
from azure.search.documents.indexes.models import (
    KnowledgeBase,
    KnowledgeSourceReference,
)
from azure.search.documents.knowledgebases.models import (
    KnowledgeRetrievalMinimalReasoningEffort,
    KnowledgeRetrievalOutputMode,
)

from foodguard.config import config, credential


index_client = SearchIndexClient(
    endpoint=config.SEARCH_ENDPOINT,
    credential=credential,
)


def create_knowledge_base():
    from foodguard.ops import require_mutation

    require_mutation()
    knowledge_base = KnowledgeBase(
        name=config.KNOWLEDGE_BASE_NAME,
        knowledge_sources=[KnowledgeSourceReference(name=config.KNOWLEDGE_SOURCE_NAME)],
        retrieval_reasoning_effort=(KnowledgeRetrievalMinimalReasoningEffort()),
        output_mode=(KnowledgeRetrievalOutputMode.EXTRACTIVE_DATA),
    )

    result = index_client.create_or_update_knowledge_base(knowledge_base)

    print(f"Knowledge base created: {result.name}")
    print(f"Output mode: {result.output_mode}")
    print(f"Knowledge source: {config.KNOWLEDGE_SOURCE_NAME}")


if __name__ == "__main__":
    create_knowledge_base()
