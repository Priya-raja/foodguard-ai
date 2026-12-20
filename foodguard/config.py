import os
from pathlib import Path

from dotenv import load_dotenv
from azure.identity import DefaultAzureCredential

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")


class Config:
    # Microsoft Foundry
    PROJECT_ENDPOINT = os.environ["PROJECT_ENDPOINT"]
    MODEL_DEPLOYMENT_NAME = os.environ["MODEL_DEPLOYMENT_NAME"]

    # Foundry IQ
    SEARCH_ENDPOINT = os.environ["SEARCH_ENDPOINT"]
    SEARCH_INDEX_NAME = os.environ["SEARCH_INDEX_NAME"]
    KNOWLEDGE_SOURCE_NAME = os.environ["KNOWLEDGE_SOURCE_NAME"]
    KNOWLEDGE_BASE_NAME = os.environ["KNOWLEDGE_BASE_NAME"]

    # Agent
    AGENT_NAME = os.environ["AGENT_NAME"]
    MCP_CONNECTION_NAME = os.environ["MCP_CONNECTION_NAME"]

    # Local dataset
    DATA_DIR = BASE_DIR / "data"

    KB_MCP_URL = f"{SEARCH_ENDPOINT}/knowledgebases/{KNOWLEDGE_BASE_NAME}/mcp?api-version=2026-11-01-preview"
    PROJECT_RESOURCE_ID = os.environ["PROJECT_RESOURCE_ID"]


config = Config()
credential = DefaultAzureCredential()
