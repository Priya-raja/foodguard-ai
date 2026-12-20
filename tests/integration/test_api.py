"""Mocked/credential-free HTTP integration tests."""

import pytest
from fastapi.testclient import TestClient
from foodguard.api import create_app, Settings


@pytest.fixture
def client():
    return TestClient(create_app(Settings(requests_per_minute=100)))


def test_health_catalog_and_chat(client):
    assert client.get("/health").json()["azure_checked"] is False
    assert len(client.get("/api/products").json()) == 6
    assert client.get("/api/products/missing").status_code == 404
    cid = client.post("/api/conversations").json()["conversation_id"]
    r = client.post("/api/chat", json={"question": "Creamy Chocolate Spread allergens", "conversation_id": cid})
    assert r.status_code == 200
    data = r.json()
    assert data["declared_allergens"] == ["Hazelnuts", "Milk", "Soy"]
    assert data["sources"][0]["document_id"] == "food-002"
    assert data["mcp_tool_calls"] == [] and data["token_usage"] is None
    assert "X-Request-ID" in r.headers
    assert client.get("/api/demo/scenarios").status_code == 200


def test_validation_and_unknown_session(client):
    assert client.post("/api/chat", json={"question": " "}).status_code == 422
    assert client.post("/api/chat", json={"question": "x" * 1001}).status_code == 422
    assert client.post("/api/chat", json={"question": "x", "unexpected": True}).status_code == 422
    assert client.post("/api/chat", json={"question": "x", "conversation_id": "0" * 32}).status_code == 404
    assert client.post("/api/chat", content="x" * 9000).status_code == 413


def test_cors_and_rate_limit():
    client = TestClient(create_app(Settings(requests_per_minute=1)))
    assert client.post("/api/chat", json={"question": "write code"}).status_code == 200
    assert client.post("/api/chat", json={"question": "write code"}).status_code == 429
    assert (
        "access-control-allow-origin" not in client.get("/health", headers={"Origin": "https://untrusted.test"}).headers
    )


def test_upstream_error_redaction():
    class Broken:
        def retrieve(self, *args):
            raise RuntimeError("SECRET_SUBSCRIPTION_ID")

    client = TestClient(create_app(Settings(), Broken()))
    response = client.post("/api/chat", json={"question": "Choco Crunch Cereal allergens"})
    assert response.status_code == 502
    assert "SECRET" not in response.text


def test_live_disabled(monkeypatch):
    monkeypatch.delenv("FOODGUARD_ALLOW_LIVE", raising=False)
    with pytest.raises(ValueError):
        create_app(Settings(mode="live"))


def test_live_auth_and_request_budget(monkeypatch):
    from foodguard.providers import DemoProvider

    monkeypatch.setenv("FOODGUARD_ALLOW_LIVE", "I_APPROVE_LOCAL_PAID_CALLS")
    monkeypatch.setenv("FOODGUARD_AGENT_VERSION", "2")
    token = "private-test-token-" * 3
    client = TestClient(
        create_app(Settings(mode="live", access_token=token, max_requests=1, requests_per_minute=100), DemoProvider())
    )
    assert client.get("/api/products").status_code == 401
    headers = {"Authorization": "Bearer " + token}
    request = {"question": "Choco Crunch Cereal allergens"}
    assert client.post("/api/chat", json=request, headers=headers).status_code == 200
    assert client.post("/api/chat", json=request, headers=headers).status_code == 429


def test_private_console_disabled_in_demo(client):
    assert client.get("/private").status_code == 404


def test_private_console_and_sensitive_telemetry_not_logged(monkeypatch, caplog):
    import logging
    from foodguard.providers import DemoProvider

    monkeypatch.setenv("FOODGUARD_ALLOW_LIVE", "I_APPROVE_LOCAL_PAID_CALLS")
    monkeypatch.setenv("FOODGUARD_AGENT_VERSION", "2")
    token = "private-test-token-" * 3
    client = TestClient(create_app(Settings(mode="live", access_token=token), DemoProvider()))
    assert client.get("/private").status_code == 200
    caplog.set_level(logging.INFO, logger="foodguard.requests")
    question = "Creamy Chocolate Spread allergens private-marker"
    response = client.post("/api/chat", json={"question": question}, headers={"Authorization": "Bearer " + token})
    assert response.status_code == 200
    assert question not in caplog.text and token not in caplog.text
    assert response.headers["x-request-id"] in caplog.text


def test_live_token_budget_reserves_before_provider(monkeypatch):
    monkeypatch.setenv("FOODGUARD_ALLOW_LIVE", "I_APPROVE_LOCAL_PAID_CALLS")
    monkeypatch.setenv("FOODGUARD_AGENT_VERSION", "2")

    class NeverCalled:
        def retrieve(self, *args):
            raise AssertionError("Budget must reject before inference")

    token = "private-test-token-" * 3
    client = TestClient(create_app(Settings(mode="live", access_token=token, max_total_tokens=1), NeverCalled()))
    r = client.post(
        "/api/chat", json={"question": "Choco Crunch Cereal allergens"}, headers={"Authorization": "Bearer " + token}
    )
    assert r.status_code == 429
    assert r.json()["error"]["code"] == "live_budget_limit"


def test_untrusted_host_rejected(client):
    assert client.get("/health", headers={"Host": "untrusted.example"}).status_code == 400
