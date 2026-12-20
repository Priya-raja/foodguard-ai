"""Optional capped behavioral smoke test. Never runs in CI.

Requires explicit --enable-live and a cost approval environment value.
Raw model answers/tool output are never saved. Missing versions are not created.
"""

import argparse
import json
import os
from datetime import datetime, timezone
from pathlib import Path
from foodguard.catalog import DISCLOSURE


def run():
    parser = argparse.ArgumentParser()
    parser.add_argument("--enable-live", action="store_true")
    parser.add_argument("--versions", nargs="+", required=True, help="Existing agent versions only, e.g. 1 2")
    parser.add_argument("--limit", type=int, default=1, help="Total calls across ALL versions, maximum 3")
    args = parser.parse_args()
    if (
        not args.enable_live
        or os.environ.get("FOODGUARD_ALLOW_LIVE") != "I_APPROVE_LOCAL_PAID_CALLS"
        or not 1 <= args.limit <= 3
    ):
        parser.error("Explicit live opt-in, prior cost approval and a total request limit of 1–3 required")
    from dotenv import load_dotenv

    load_dotenv()
    from azure.ai.projects import AIProjectClient
    from azure.identity import DefaultAzureCredential

    cases = json.loads((Path(__file__).parent / "cases.json").read_text())
    rows = []
    with DefaultAzureCredential() as credential:
        with AIProjectClient(
            endpoint=os.environ["PROJECT_ENDPOINT"], credential=credential, allow_preview=True
        ) as project:
            with project.get_openai_client() as base:
                client = base.with_options(timeout=30, max_retries=0)
                # Round-robin versions; total limit counts failed attempts too.
                for index in range(args.limit):
                    version = args.versions[index % len(args.versions)]
                    case = cases[index // len(args.versions)]
                    row = {"case": case["id"], "agent_version": version, "kind": "live_agent_behavior"}
                    try:
                        response = client.responses.create(
                            input=case["question"],
                            max_output_tokens=600,
                            extra_body={
                                "agent_reference": {
                                    "name": "foodguard-agent",
                                    "type": "agent_reference",
                                    "version": version,
                                }
                            },
                        )
                        text = response.output_text
                        data = response.model_dump()
                        citations = any(
                            content.get("annotations")
                            for item in data.get("output", [])
                            for content in item.get("content", [])
                            if isinstance(content, dict)
                        )
                        tools = [i for i in data.get("output", []) if i.get("type") == "mcp_call"]
                        checks = {
                            "expected_text": all(t in text for t in case["contains"]),
                            "synthetic_disclosure": DISCLOSURE in text,
                            "citation_annotations": citations,
                            "fresh_mcp_call": any(t.get("status") == "completed" for t in tools),
                        }
                        row.update(
                            checks=checks,
                            passed=all(checks.values()),
                            token_usage={
                                k: v
                                for k, v in (data.get("usage") or {}).items()
                                if k in ("input_tokens", "output_tokens", "total_tokens")
                            },
                        )
                    except Exception:
                        row.update(passed=False, error_category="azure_request_failed")
                    rows.append(row)
    report = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "kind": "live_agent_behavior",
        "attempted_requests": len(rows),
        "results": rows,
        "limitations": "Small smoke test; substring and citation presence checks do not establish factual groundedness. No aggregate accuracy claim.",
    }
    root = Path(__file__).parent
    (root / "live-report.json").write_text(json.dumps(report, indent=2) + "\n")
    (root / "LIVE-REPORT.md").write_text(
        "# Live smoke test\n\n"
        + report["limitations"]
        + "\n\n| Version | Case | Result |\n|---|---|---|\n"
        + "".join(f"| {r['agent_version']} | {r['case']} | {'PASS' if r['passed'] else 'FAIL'} |\n" for r in rows)
    )
    print(f"Wrote {len(rows)} actual live attempt results.")


if __name__ == "__main__":
    run()
