"""Import preserved SDK integration against pinned packages without any network."""

import os
from pathlib import Path
import subprocess
import sys


def test_preserved_modules_import_without_network():
    env = dict(os.environ)
    env.update(
        {
            "PROJECT_ENDPOINT": "https://example.invalid/api/projects/demo",
            "PROJECT_RESOURCE_ID": "/subscriptions/demo/resourceGroups/demo/providers/Microsoft.CognitiveServices/accounts/demo/projects/demo",
            "MODEL_DEPLOYMENT_NAME": "gpt-4.1-mini",
            "SEARCH_ENDPOINT": "https://example.invalid",
            "SEARCH_INDEX_NAME": "foodguard-index",
            "KNOWLEDGE_SOURCE_NAME": "foodguard-source",
            "KNOWLEDGE_BASE_NAME": "foodguard-kb",
            "AGENT_NAME": "foodguard-agent",
            "MCP_CONNECTION_NAME": "foodguard-kb-connection",
        }
    )
    code = """
import socket

def blocked(*args, **kwargs):
    raise AssertionError('Network forbidden in SDK import test')
socket.socket.connect = blocked
socket.socket.connect_ex = blocked
import importlib
for name in ('config', 'search_index', 'ingest', 'retrieval', 'semantic_config', 'knowledge_source', 'knowledge_base', 'kb_retrieval', 'mcp_connection', 'agent', 'main'):
    importlib.import_module('foodguard.' + name)
from azure.ai.projects.models import PromptAgentDefinition, MCPTool
from azure.search.documents.knowledgebases.models import KnowledgeBaseRetrievalRequest, KnowledgeRetrievalSemanticIntent
PromptAgentDefinition(model='gpt-4.1-mini', instructions='test')
KnowledgeBaseRetrievalRequest(intents=[KnowledgeRetrievalSemanticIntent(search='test')])
"""
    result = subprocess.run(
        [sys.executable, "-c", code], env=env, cwd=Path(__file__).resolve().parents[2], capture_output=True, timeout=15
    )
    assert result.returncode == 0, result.stderr.decode()
