import secrets
import time
from dataclasses import dataclass, field
from foodguard.catalog import DISCLOSURE, BY_ID
from foodguard.guardrails import resolve, valid_evidence, fallback, render
from foodguard.schemas import ChatRequest, ChatResponse, Source


@dataclass
class Session:
    owner: str
    touched: float = field(default_factory=time.monotonic)
    product_id: str | None = None
    history: list[dict] = field(default_factory=list)
    busy: bool = False


class ChatService:
    def __init__(self, provider, mode="demo", session_limit=100, ttl=1800):
        self.provider, self.mode = provider, mode
        self.sessions: dict[str, Session] = {}
        self.session_limit, self.ttl = session_limit, ttl

    def create(self, owner: str) -> str:
        now = time.monotonic()
        self.sessions = {k: v for k, v in self.sessions.items() if v.busy or now - v.touched < self.ttl}
        if len(self.sessions) >= self.session_limit:
            raise OverflowError("session_limit")
        cid = secrets.token_hex(16)
        self.sessions[cid] = Session(owner)
        return cid

    def session(self, cid: str, owner: str) -> Session:
        session = self.sessions.get(cid)
        if not session or session.owner != owner or time.monotonic() - session.touched >= self.ttl:
            raise KeyError("conversation_not_found")
        return session

    def prepare(self, request: ChatRequest, owner: str):
        cid = request.conversation_id or self.create(owner)
        session = self.session(cid, owner)
        if session.busy:
            raise OverflowError("conversation_busy")
        session.busy = True
        return cid, session

    def answer(self, request: ChatRequest, cid: str, session: Session) -> ChatResponse:
        start = time.monotonic()
        try:
            product, status = resolve(request.question, request.product_id, session.product_id)
            evidence = None
            if product:
                evidence = self.provider.retrieve(product, request.question, session.history)
                if len(evidence.queries) > 2:
                    status = "query_limit"
                elif not valid_evidence(product, evidence.documents, evidence.citations):
                    status = "missing_evidence"
                else:
                    status = "validated"
            approved = status == "validated"
            answer = render(product, request.question) if approved else fallback(status)
            assert DISCLOSURE in answer
            if approved:
                session.product_id = product["id"]
                session.history = (
                    session.history
                    + [{"role": "user", "content": request.question}, {"role": "assistant", "content": answer}]
                )[-6:]
            # Clear context after an unknown/ambiguous reference to avoid stale substitution.
            elif status in ("unknown_product", "ambiguous_product"):
                session.product_id = None
                session.history = []
            session.touched = time.monotonic()
            nutrition = (
                next((v for k, v in product.items() if k.startswith("nutrition_per_")), None) if approved else None
            )
            if nutrition is not None:
                nutrition = {"basis": "100 g" if "nutrition_per_100g" in product else "100 ml", "values": nutrition}
            return ChatResponse(
                answer=answer,
                conversation_id=cid,
                product=product if approved else None,
                declared_allergens=product["allergens"] if approved else [],
                may_contain=product["may_contain"] if approved else [],
                nutrition=nutrition,
                sources=[
                    Source(
                        document_id=product["id"],
                        label=product["source"],
                        provenance="local_synthetic" if self.mode == "demo" else "validated_mcp",
                    )
                ]
                if approved
                else [],
                mcp_tool_calls=evidence.tools if evidence else [],
                query_variants=evidence.queries if evidence else [],
                retrieved_document_ids=list(
                    dict.fromkeys(
                        d["id"] for d in evidence.documents if d.get("id", "").startswith("food-") and d["id"] in BY_ID
                    )
                )
                if evidence
                else [],
                token_usage=evidence.usage if evidence else None,
                latency_ms=round((time.monotonic() - start) * 1000, 2),
                guardrail_status=status,
                mode=self.mode,
                telemetry_origin="live_sdk" if self.mode == "live" and evidence else "local_execution",
                agent_version=evidence.version if evidence else None,
                requested_agent_version=evidence.requested_version if evidence else None,
                configured_model_deployment=evidence.configured_model if evidence else None,
                model_deployment=evidence.model if evidence else None,
            )
        finally:
            session.busy = False
