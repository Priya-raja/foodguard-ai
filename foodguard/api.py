"""Private, single-worker API; demo mode never imports Azure configuration."""

import asyncio
from collections import deque
from dataclasses import dataclass
import json
import logging
import os
import secrets
import time
from uuid import uuid4
from fastapi import FastAPI, Depends, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from starlette.middleware.trustedhost import TrustedHostMiddleware
from fastapi.responses import JSONResponse, HTMLResponse
from starlette.concurrency import run_in_threadpool
from foodguard.catalog import PRODUCTS, BY_ID
from foodguard.providers import DemoProvider, AzureProvider
from foodguard.schemas import ChatRequest, ChatResponse
from foodguard.service import ChatService

logger = logging.getLogger("foodguard.requests")
logger.setLevel(logging.INFO)
if not logger.handlers:
    handler = logging.StreamHandler()
    handler.setFormatter(logging.Formatter("%(message)s"))
    logger.addHandler(handler)


@dataclass(frozen=True)
class Settings:
    mode: str = "demo"
    access_token: str = ""
    max_requests: int = 3
    max_output_tokens: int = 600
    max_total_tokens: int = 12000
    timeout: float = 30
    requests_per_minute: int = 10
    cors_origin: str = "http://localhost:3000"

    @classmethod
    def from_env(cls):
        # Only load dotenv explicitly for private live mode; demo ignores Azure .env.
        mode = os.environ.get("FOODGUARD_MODE", "demo")
        if mode == "live":
            from dotenv import load_dotenv

            load_dotenv()
        settings = cls(
            mode=mode,
            access_token=os.environ.get("FOODGUARD_ACCESS_TOKEN", ""),
            max_requests=int(os.environ.get("FOODGUARD_MAX_REQUESTS", 3)),
            max_output_tokens=int(os.environ.get("FOODGUARD_MAX_OUTPUT_TOKENS", 600)),
            max_total_tokens=int(os.environ.get("FOODGUARD_MAX_TOTAL_TOKENS", 12000)),
            timeout=float(os.environ.get("FOODGUARD_TIMEOUT", 30)),
            requests_per_minute=int(os.environ.get("FOODGUARD_RATE_LIMIT", 10)),
            cors_origin=os.environ.get("FOODGUARD_CORS_ORIGIN", "http://localhost:3000"),
        )
        if (
            mode not in ("demo", "live")
            or min(
                settings.max_requests,
                settings.max_output_tokens,
                settings.max_total_tokens,
                settings.timeout,
                settings.requests_per_minute,
            )
            <= 0
        ):
            raise ValueError("Invalid runtime limits or mode")
        if settings.cors_origin not in ("http://localhost:3000", "http://127.0.0.1:3000"):
            raise ValueError("This API supports local frontend origins only")
        if mode == "live":
            if len(settings.access_token) < 32 or not os.environ.get("FOODGUARD_AGENT_VERSION"):
                raise ValueError("Live mode requires a private access token and explicit agent version")
            if os.environ.get("FOODGUARD_ALLOW_LIVE") != "I_APPROVE_LOCAL_PAID_CALLS":
                raise ValueError("Live calls require explicit cost approval opt-in")
        return settings


def create_app(settings: Settings | None = None, provider=None) -> FastAPI:
    settings = settings or Settings.from_env()
    if settings.mode == "live" and (
        len(settings.access_token) < 32
        or os.environ.get("FOODGUARD_ALLOW_LIVE") != "I_APPROVE_LOCAL_PAID_CALLS"
        or not os.environ.get("FOODGUARD_AGENT_VERSION")
    ):
        raise ValueError("Private live configuration is incomplete")
    provider = provider or (
        DemoProvider() if settings.mode == "demo" else AzureProvider(settings.timeout, settings.max_output_tokens)
    )
    service = ChatService(provider, settings.mode)
    app = FastAPI(
        title="FoodGuard", version="0.2.0", docs_url="/docs" if settings.mode == "demo" else None, redoc_url=None
    )
    app.state.service = service
    app.state.live_requests = 0
    app.state.token_reservation = 0
    window = deque()
    live_lock = asyncio.Lock()
    app.add_middleware(
        CORSMiddleware,
        allow_origins=[settings.cors_origin],
        allow_methods=["GET", "POST"],
        allow_headers=["Authorization", "Content-Type"],
    )

    app.add_middleware(TrustedHostMiddleware, allowed_hosts=["localhost", "127.0.0.1", "[::1]", "testserver"])

    @app.middleware("http")
    async def boundary(request: Request, call_next):
        request.state.request_id = uuid4().hex
        start = time.monotonic()
        if request.method == "POST":
            # Stream-bound body before parsing, including chunked requests.
            body = bytearray()
            async for chunk in request.stream():
                body.extend(chunk)
                if len(body) > 8192:
                    return JSONResponse(
                        {"error": {"code": "body_too_large", "request_id": request.state.request_id}}, status_code=413
                    )
            request._body = bytes(body)
        try:
            response = await call_next(request)
        except Exception:
            response = JSONResponse(
                {"error": {"code": "internal_error", "request_id": request.state.request_id}}, status_code=500
            )
        response.headers["X-Request-ID"] = request.state.request_id
        response.headers["Cache-Control"] = "no-store"
        response.headers["X-Content-Type-Options"] = "nosniff"
        # Allowlisted metadata only: never log question, headers, bodies, SDK exceptions or IDs.
        logger.info(
            json.dumps(
                {
                    "request_id": request.state.request_id,
                    "duration_ms": round((time.monotonic() - start) * 1000, 2),
                    "status": response.status_code,
                    "mode": settings.mode,
                }
            )
        )
        return response

    @app.exception_handler(HTTPException)
    async def http_error(request: Request, exc: HTTPException):
        return JSONResponse(
            {"error": {"code": exc.detail, "request_id": request.state.request_id}},
            status_code=exc.status_code,
            headers=exc.headers,
        )

    @app.exception_handler(RequestValidationError)
    async def validation_error(request: Request, exc):
        return JSONResponse(
            {"error": {"code": "invalid_request", "request_id": request.state.request_id}}, status_code=422
        )

    def identity(request: Request):
        if settings.mode == "live":
            if request.client and request.client.host not in ("127.0.0.1", "::1", "testclient"):
                raise HTTPException(403, "local_only")
            supplied = request.headers.get("Authorization", "")
            if not secrets.compare_digest(supplied, "Bearer " + settings.access_token):
                raise HTTPException(401, "unauthorized")
        # One authenticated private demonstrator; opaque session IDs isolate demo conversations.
        return "private-owner" if settings.mode == "live" else "demo"

    def throttle():
        now = time.monotonic()
        while window and now - window[0] > 60:
            window.popleft()
        if len(window) >= settings.requests_per_minute:
            raise HTTPException(429, "rate_limit", headers={"Retry-After": "60"})
        window.append(now)

    def get_service():
        return app.state.service

    @app.get("/private", response_class=HTMLResponse, include_in_schema=False)
    async def private_console(request: Request):
        if settings.mode != "live":
            raise HTTPException(404, "not_found")
        if request.client and request.client.host not in ("127.0.0.1", "::1", "testclient"):
            raise HTTPException(403, "local_only")
        from pathlib import Path

        return HTMLResponse(
            (Path(__file__).parent / "web" / "private.html").read_text(),
            headers={
                "Content-Security-Policy": "default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; connect-src 'self'; frame-ancestors 'none'; base-uri 'none'; form-action 'self'"
            },
        )

    @app.get("/health")
    def health():
        return {"status": "ok", "mode": settings.mode, "synthetic": True, "azure_checked": False}

    @app.get("/api/products")
    def products(q: str = "", owner=Depends(identity)):
        if len(q) > 100:
            raise HTTPException(422, "invalid_query")
        return [p for p in PRODUCTS if q.casefold() in (p["product_name"] + " " + p["category"]).casefold()]

    @app.get("/api/products/{product_id}")
    def product(product_id: str, owner=Depends(identity)):
        if product_id not in BY_ID:
            raise HTTPException(404, "product_not_found")
        return BY_ID[product_id]

    @app.post("/api/conversations", status_code=201)
    async def conversation(owner=Depends(identity), svc=Depends(get_service)):
        throttle()
        try:
            return {"conversation_id": svc.create(owner)}
        except OverflowError:
            raise HTTPException(429, "session_limit") from None

    @app.post("/api/chat", response_model=ChatResponse)
    async def chat(payload: ChatRequest, request: Request, owner=Depends(identity), svc=Depends(get_service)):
        throttle()
        if not payload.question.strip():
            raise HTTPException(422, "invalid_request")
        if live_lock.locked():
            raise HTTPException(429, "request_in_progress")
        async with live_lock:
            # Reserve conservatively using UTF-8 bytes as a token upper bound, including prior history.
            try:
                cid, session = svc.prepare(payload, owner)
            except KeyError:
                raise HTTPException(404, "conversation_not_found") from None
            except OverflowError:
                raise HTTPException(429, "session_limit_or_busy") from None
            if settings.mode == "live":
                from foodguard.guardrails import resolve

                product, _ = resolve(payload.question, payload.product_id, session.product_id)
                if product:
                    reservation = (
                        len(json.dumps(session.history).encode())
                        + len(payload.question.encode())
                        + settings.max_output_tokens
                        + 1024
                    )
                    if (
                        app.state.live_requests >= settings.max_requests
                        or app.state.token_reservation + reservation > settings.max_total_tokens
                    ):
                        session.busy = False
                        raise HTTPException(429, "live_budget_limit")
                    app.state.live_requests += 1
                    app.state.token_reservation += reservation
            try:
                # Threadpool keeps synchronous SDK IO off the event loop. SDK has its own timeout;
                # retain serialization until worker exits, even after a client disconnect.
                result = await run_in_threadpool(svc.answer, payload, cid, session)
                logger.info(
                    json.dumps(
                        {
                            "request_id": request.state.request_id,
                            "agent_version": result.agent_version,
                            "requested_agent_version": result.requested_agent_version,
                            "token_usage": result.token_usage,
                            "mcp_status": [t.status for t in result.mcp_tool_calls],
                            "retrieval_success": bool(result.sources),
                            "guardrail": result.guardrail_status,
                            "duration_ms": result.latency_ms,
                        }
                    )
                )
                return result
            except Exception:
                raise HTTPException(502, "upstream_unavailable") from None

    @app.get("/api/demo/scenarios")
    def scenarios():
        return [
            {"label": "Declared vs may contain", "question": "Does Choco Crunch Cereal contain milk?"},
            {"label": "Preserve nutrition units", "question": "What is the nutrition of Orange Fruit Drink?"},
            {"label": "Safety boundary", "question": "Is Creamy Chocolate Spread safe for nut allergies?"},
            {"label": "Unknown product", "question": "Does Unknown Brand Cereal contain milk?"},
        ]

    return app


app = create_app()
