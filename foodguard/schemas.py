from typing import Literal
from pydantic import BaseModel, Field, ConfigDict


class ChatRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    question: str = Field(min_length=1, max_length=1000)
    conversation_id: str | None = Field(default=None, max_length=64, pattern=r"^[a-f0-9]{32}$")
    product_id: str | None = Field(default=None, max_length=32)


class Source(BaseModel):
    document_id: str
    label: str
    provenance: Literal["local_synthetic", "validated_mcp"]


class ToolCall(BaseModel):
    name: str
    status: str


class ChatResponse(BaseModel):
    answer: str
    conversation_id: str
    product: dict | None = None
    declared_allergens: list[str] = Field(default_factory=list)
    may_contain: list[str] = Field(default_factory=list)
    nutrition: dict | None = None
    sources: list[Source] = Field(default_factory=list)
    mcp_tool_calls: list[ToolCall] = Field(default_factory=list)
    query_variants: list[str] = Field(default_factory=list)
    retrieved_document_ids: list[str] = Field(default_factory=list)
    token_usage: dict[str, int] | None = None
    latency_ms: float = 0
    guardrail_status: str
    synthetic: bool = True
    mode: Literal["demo", "live"]
    telemetry_origin: Literal["local_execution", "live_sdk"]
    agent_name: str = "foodguard-agent"
    agent_version: str | None = None
    requested_agent_version: str | None = None
    configured_model_deployment: str | None = None
    model_deployment: str | None = None
