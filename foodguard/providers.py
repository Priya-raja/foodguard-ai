"""Replaceable retrieval boundary. Imports Azure only inside explicit live calls."""

from dataclasses import dataclass, field
import json
import os
from foodguard.catalog import content_for, PRODUCTS


@dataclass
class Evidence:
    documents: list[dict] = field(default_factory=list)
    citations: list[str] = field(default_factory=list)
    tools: list[dict] = field(default_factory=list)
    queries: list[str] = field(default_factory=list)
    usage: dict | None = None
    version: str | None = None
    requested_version: str | None = None
    configured_model: str | None = None
    model: str | None = None


class DemoProvider:
    def retrieve(self, product: dict, question: str, history: list[dict]) -> Evidence:
        return Evidence(documents=[{"id": product["id"], "content": content_for(product)}], citations=[product["id"]])


def parse_mcp(response: dict, version: str, model: str) -> Evidence:
    """Allowlist telemetry, never return raw arguments, URLs, IDs or model prose.

    Unknown tool schemas fail closed. A document must have a reference ID in the
    same fresh retrieval result, not merely an ID embedded in agent prose.
    """
    observed_reference = response.get("agent_reference") or {}
    observed_version = (
        observed_reference.get("version")
        if isinstance(observed_reference, dict) and observed_reference.get("name") == "foodguard-agent"
        else None
    )
    evidence = Evidence(
        version=observed_version if isinstance(observed_version, str) and observed_version.isdigit() else None,
        requested_version=version,
        configured_model=model,
        model=model if response.get("model") == model else None,
    )
    usage = response.get("usage") or {}
    evidence.usage = {
        k: usage[k] for k in ("input_tokens", "output_tokens", "total_tokens") if isinstance(usage.get(k), int)
    } or None

    def walk(value):
        if isinstance(value, str):
            try:
                walk(json.loads(value))
            except (ValueError, TypeError):
                pass
        elif isinstance(value, list):
            for v in value:
                walk(v)
        elif isinstance(value, dict):
            if isinstance(value.get("id"), str) and isinstance(value.get("content"), str):
                evidence.documents.append({"id": value["id"], "content": value["content"]})
            # Foundry IQ references commonly carry source_data as serialized JSON.
            if "source_data" in value and value.get("id") is not None:
                data = value["source_data"]
                if isinstance(data, str):
                    try:
                        data = json.loads(data)
                    except ValueError:
                        data = {}
                if isinstance(data, dict) and data.get("id") in {p["id"] for p in PRODUCTS}:
                    evidence.citations.append(data["id"])
            for key, v in value.items():
                if key in ("search", "search_text") and isinstance(v, str):
                    # Return only catalog name and allowed food terms; never arbitrary user/tool text.
                    names = [p["product_name"] for p in PRODUCTS if p["product_name"].casefold() in v.casefold()]
                    evidence.queries.append(names[0] + " [query text redacted]" if names else "[query text redacted]")
                if key != "search" and key != "search_text":
                    walk(v)

    for item in response.get("output", []):
        if item.get("type") == "mcp_call":
            name = item.get("name")
            if name == "knowledge_base_retrieve":
                status = "completed" if item.get("status") == "completed" and not item.get("error") else "failed"
                evidence.tools.append({"name": name, "status": status})
                if status == "completed":
                    walk(item.get("output"))
                    # Arguments are agent-controlled: only count query keys, never accept evidence.
                    try:
                        args = json.loads(item.get("arguments") or "{}")
                    except (ValueError, TypeError):
                        args = {}

                    def query_only(v):
                        if isinstance(v, list):
                            for item in v:
                                query_only(item)
                        elif isinstance(v, dict):
                            for k, item in v.items():
                                if k in ("search", "search_text") and isinstance(item, str):
                                    names = [
                                        p["product_name"]
                                        for p in PRODUCTS
                                        if p["product_name"].casefold() in item.casefold()
                                    ]
                                    evidence.queries.append(
                                        names[0] + " [query text redacted]" if names else "[query text redacted]"
                                    )
                                else:
                                    query_only(item)

                    query_only(args)
    return evidence


class AzureProvider:
    def __init__(self, timeout: float, max_tokens: int):
        self.timeout, self.max_tokens = timeout, max_tokens

    def retrieve(self, product: dict, question: str, history: list[dict]) -> Evidence:
        from foodguard.ops import require_live

        require_live()
        from azure.ai.projects import AIProjectClient
        from azure.identity import DefaultAzureCredential

        version = os.environ["FOODGUARD_AGENT_VERSION"]
        # No automatic retry: a timeout may still incur inference charges.
        with DefaultAzureCredential() as credential:
            with AIProjectClient(
                endpoint=os.environ["PROJECT_ENDPOINT"], credential=credential, allow_preview=True
            ) as project:
                with project.get_openai_client() as base:
                    client = base.with_options(timeout=self.timeout, max_retries=0)
                    response = client.responses.create(
                        input=history[-6:]
                        + [
                            {
                                "role": "user",
                                "content": f"Exact catalog product: {product['product_name']}. Question: {question}",
                            }
                        ],
                        max_output_tokens=self.max_tokens,
                        extra_body={
                            "agent_reference": {
                                "name": "foodguard-agent",
                                "type": "agent_reference",
                                "version": version,
                            }
                        },
                    )
                    return parse_mcp(
                        response.model_dump(), version, os.environ.get("MODEL_DEPLOYMENT_NAME", "gpt-4.1-mini")
                    )
