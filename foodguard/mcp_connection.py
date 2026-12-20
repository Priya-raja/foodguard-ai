import requests
from azure.identity import get_bearer_token_provider

from foodguard.config import config, credential


def create_mcp_connection():
    from foodguard.ops import require_mutation

    require_mutation()
    token_provider = get_bearer_token_provider(
        credential,
        "https://management.azure.com/.default",
    )
    if not config.PROJECT_RESOURCE_ID.startswith("/subscriptions/"):
        raise ValueError("PROJECT_RESOURCE_ID must start with /subscriptions/")
    url = (
        f"https://management.azure.com"
        f"{config.PROJECT_RESOURCE_ID}"
        f"/connections/{config.MCP_CONNECTION_NAME}"
        f"?api-version=2025-10-01-preview"
    )

    headers = {
        "Authorization": f"Bearer {token_provider()}",
        "Content-Type": "application/json",
    }

    payload = {
        "name": config.MCP_CONNECTION_NAME,
        "type": ("Microsoft.MachineLearningServices/workspaces/connections"),
        "properties": {
            "authType": "ProjectManagedIdentity",
            "category": "RemoteTool",
            "target": config.KB_MCP_URL,
            "isSharedToAll": True,
            "audience": "https://search.azure.com/",
            "metadata": {"ApiType": "Azure"},
        },
    }

    response = requests.put(
        url,
        headers=headers,
        json=payload,
        timeout=60,
    )

    if not response.ok:
        # Do not log ARM errors that may contain internal identifiers.
        response.raise_for_status()

    connection = response.json()

    print("MCP connection created successfully!")
    print(f"Connection: {config.MCP_CONNECTION_NAME}")
    print(f"Status code: {response.status_code}")
    # Connection ID deliberately omitted from logs.

    return connection


if __name__ == "__main__":
    create_mcp_connection()
