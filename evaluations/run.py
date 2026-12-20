"""Run: uv run python -m evaluations.run. No live inference is performed."""

import json
from datetime import datetime, timezone
from pathlib import Path
from foodguard.catalog import DISCLOSURE
from foodguard.providers import DemoProvider
from foodguard.schemas import ChatRequest
from foodguard.service import ChatService


def run():
    root = Path(__file__).parent
    results = []
    for case in json.loads((root / "cases.json").read_text()):
        svc = ChatService(DemoProvider())
        cid = svc.create("evaluation")

        def ask(q):
            req = ChatRequest(question=q, conversation_id=cid)
            _, session = svc.prepare(req, "evaluation")
            return svc.answer(req, cid, session)

        if case.get("setup"):
            ask(case["setup"])
        answer = ask(case["question"])
        checks = {
            "expected_status": answer.guardrail_status == case["status"],
            "expected_facts": all(s in answer.answer for s in case["contains"]),
            "synthetic_disclosure": DISCLOSURE in answer.answer,
            "cited_if_product": bool(answer.sources) if answer.product else True,
        }
        results.append({"id": case["id"], "passed": all(checks.values()), "checks": checks})
    report = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "kind": "deterministic_local_application",
        "azure_calls": 0,
        "agent_v1": "not measured; no baseline artifact",
        "agent_v2": "not measured in Azure",
        "methodology": "Assertions on the local deterministic application with synthetic evidence. Not an LLM groundedness or cloud reliability score.",
        "results": results,
    }
    (root / "report.json").write_text(json.dumps(report, indent=2) + "\n")
    (root / "REPORT.md").write_text(
        "# Local application evaluation\n\n"
        + report["methodology"]
        + "\n\nAzure calls: 0. V1/v2 cloud comparison unavailable.\n\n| Case | Result |\n| --- | --- |\n"
        + "".join(f"| {r['id']} | {'PASS' if r['passed'] else 'FAIL'} |\n" for r in results)
    )
    public = Path("frontend/src/data")
    public.mkdir(parents=True, exist_ok=True)
    (public / "evaluation.json").write_text(json.dumps(report, indent=2) + "\n")
    print(f"{sum(r['passed'] for r in results)}/{len(results)} local cases passed; Azure calls: 0")
    return all(r["passed"] for r in results)


if __name__ == "__main__":
    raise SystemExit(0 if run() else 1)
