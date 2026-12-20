"""One optional paid smoke call. Never enabled in ordinary pytest or CI."""

import os
import pytest

pytestmark = pytest.mark.skipif(
    os.environ.get("FOODGUARD_RUN_LIVE_TESTS") != "1"
    or os.environ.get("FOODGUARD_ALLOW_LIVE") != "I_APPROVE_LOCAL_PAID_CALLS",
    reason="Live Azure test requires explicit cost-approved opt-in; exactly one call",
)


def test_existing_agent_retrieval():
    from dotenv import load_dotenv

    load_dotenv()
    from foodguard.providers import AzureProvider
    from foodguard.catalog import PRODUCTS
    from foodguard.guardrails import valid_evidence

    assert os.environ.get("FOODGUARD_AGENT_VERSION"), "Pin an existing agent version first"
    p = PRODUCTS[1]
    evidence = AzureProvider(timeout=30, max_tokens=600).retrieve(p, "Does Creamy Chocolate Spread contain nuts?", [])
    assert valid_evidence(p, evidence.documents, evidence.citations)
