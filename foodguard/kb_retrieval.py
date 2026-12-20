from azure.search.documents.knowledgebases import (
    KnowledgeBaseRetrievalClient,
)
from azure.search.documents.knowledgebases.models import (
    KnowledgeBaseRetrievalRequest,
    KnowledgeRetrievalSemanticIntent,
    KnowledgeRetrievalMinimalReasoningEffort,
    KnowledgeRetrievalOutputMode,
    SearchIndexKnowledgeSourceParams,
)

from foodguard.config import config, credential


kb_client = KnowledgeBaseRetrievalClient(
    endpoint=config.SEARCH_ENDPOINT,
    knowledge_base_name=config.KNOWLEDGE_BASE_NAME,
    credential=credential,
)


def retrieve_knowledge(question: str):
    from foodguard.ops import require_live

    require_live()
    request = KnowledgeBaseRetrievalRequest(
        intents=[KnowledgeRetrievalSemanticIntent(search=question)],
        retrieval_reasoning_effort=(KnowledgeRetrievalMinimalReasoningEffort()),
        output_mode=(KnowledgeRetrievalOutputMode.EXTRACTIVE_DATA),
        include_activity=True,
        max_output_documents=3,
        max_output_size_in_tokens=6000,
        knowledge_source_params=[
            SearchIndexKnowledgeSourceParams(
                knowledge_source_name=(config.KNOWLEDGE_SOURCE_NAME),
                include_references=True,
                include_reference_source_data=True,
            )
        ],
    )

    response = kb_client.retrieve(request)

    print(f"Retrieved messages: {len(response.response or [])}")
    print(f"References: {len(response.references or [])}")
    print(f"Activity events: {len(response.activity or [])}")

    return response


if __name__ == "__main__":
    retrieve_knowledge("Does Creamy Chocolate Spread contain nuts?")
