from azure.ai.projects import AIProjectClient
from azure.ai.projects.models import (
    PromptAgentDefinition,
    MCPTool,
)

from foodguard.config import config, credential


project_client = AIProjectClient(
    endpoint=config.PROJECT_ENDPOINT,
    credential=credential,
    allow_preview=True,
)


def create_agent():
    from foodguard.ops import require_mutation

    require_mutation()
    connection_id = f"{config.PROJECT_RESOURCE_ID}/connections/{config.MCP_CONNECTION_NAME}"

    kb_tool = MCPTool(
        server_label="foodguard_knowledge",
        server_url=config.KB_MCP_URL,
        require_approval="never",
        allowed_tools=["knowledge_base_retrieve"],
        project_connection_id=connection_id,
    )

    from pathlib import Path

    instructions = (Path(__file__).parent / "prompts" / "v2.txt").read_text()

    agent = project_client.agents.create_version(
        agent_name=config.AGENT_NAME,
        definition=PromptAgentDefinition(
            model=config.MODEL_DEPLOYMENT_NAME,
            instructions=instructions,
            tools=[kb_tool],
        ),
    )

    print("FoodGuard agent created successfully!")
    print(f"Agent name: {agent.name}")
    print(f"Agent version: {agent.version}")
    # Resource IDs deliberately omitted from logs.

    return agent


if __name__ == "__main__":
    create_agent()
