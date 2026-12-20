"""Mocked Azure adapter contract, not recorded cloud behavior."""

import json
from types import SimpleNamespace
from foodguard.catalog import PRODUCTS, content_for
from foodguard.providers import AzureProvider
from foodguard.guardrails import valid_evidence


def test_context_rewrite_version_and_telemetry_are_from_mocked_sdk(monkeypatch):
    import azure.ai.projects
    import azure.identity

    monkeypatch.setenv("FOODGUARD_AGENT_VERSION", "2")
    monkeypatch.setenv("FOODGUARD_ALLOW_LIVE", "I_APPROVE_LOCAL_PAID_CALLS")
    monkeypatch.setenv("PROJECT_ENDPOINT", "https://example.invalid/api/projects/demo")
    monkeypatch.setenv("MODEL_DEPLOYMENT_NAME", "gpt-4.1-mini")
    calls = {}
    product = PRODUCTS[1]
    data = {
        "usage": {"input_tokens": 20, "output_tokens": 12, "total_tokens": 32},
        "output": [
            {
                "type": "mcp_call",
                "name": "knowledge_base_retrieve",
                "status": "completed",
                "arguments": json.dumps({"intents": [{"search": "Creamy Chocolate Spread sugar"}]}),
                "output": json.dumps(
                    {
                        "references": [
                            {"id": "ref1", "source_data": {"id": product["id"], "content": content_for(product)}}
                        ]
                    }
                ),
            }
        ],
    }

    class Context:
        def __enter__(self):
            return self

        def __exit__(self, *args):
            pass

    class OpenAI(Context):
        def with_options(self, **kwargs):
            calls["options"] = kwargs
            return self

        @property
        def responses(self):
            return self

        def create(self, **kwargs):
            calls["request"] = kwargs
            return SimpleNamespace(model_dump=lambda: data)

    class Project(Context):
        def __init__(self, **kwargs):
            calls["project"] = kwargs

        def get_openai_client(self):
            return OpenAI()

    monkeypatch.setattr(azure.ai.projects, "AIProjectClient", Project)
    monkeypatch.setattr(azure.identity, "DefaultAzureCredential", Context)
    history = [{"role": "user", "content": "older"}] * 8
    evidence = AzureProvider(12, 500).retrieve(product, "What about sugar?", history)
    request = calls["request"]
    assert request["input"][:-1] == history[-6:]
    assert "Exact catalog product: Creamy Chocolate Spread" in request["input"][-1]["content"]
    assert request["extra_body"]["agent_reference"]["version"] == "2"
    assert request["max_output_tokens"] == 500
    assert calls["options"] == {"timeout": 12, "max_retries": 0}
    assert evidence.usage["total_tokens"] == 32
    assert evidence.version is None and evidence.requested_version == "2"
    assert valid_evidence(product, evidence.documents, evidence.citations)
