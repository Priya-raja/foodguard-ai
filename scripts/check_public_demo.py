"""Release gate: the public artifact must remain static and disconnected from inference."""

import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent.parent
FRONTEND = ROOT / "frontend"


def check():
    failures = []
    config = (FRONTEND / "next.config.ts").read_text()
    if not re.search(r"output:\s*['\"]export['\"]", config):
        failures.append("Next.js static export is required")
    hosting = json.loads((FRONTEND / "vercel.json").read_text())
    if hosting.get("framework") is not None:
        failures.append("Hosting must use the static Other framework, not a server builder")
    if hosting.get("outputDirectory") != "out" or hosting.get("rewrites"):
        failures.append("Hosting must serve out/ without backend rewrites")
    headers = {h["key"].lower(): h["value"] for rule in hosting.get("headers", []) for h in rule["headers"]}
    if "connect-src 'none'" not in headers.get("content-security-policy", ""):
        failures.append("Public CSP must prohibit browser API connections")
    source = FRONTEND / "src"
    for path in source.rglob("*"):
        if not path.is_file() or path.suffix not in {".ts", ".tsx", ".js", ".jsx"}:
            continue
        name = path.relative_to(FRONTEND).as_posix()
        if path.stem == "route" or "pages/api/" in name:
            failures.append(f"Public server endpoint is forbidden: {name}")
        text = path.read_text()
        if re.search(r"\b(?:fetch|XMLHttpRequest|WebSocket|EventSource)\s*\(|\bsendBeacon\s*\(", text):
            failures.append(f"Public network invocation is forbidden: {name}")
        if re.search(r"process\.env|import\.meta\.env|['\"]use server['\"]", text):
            failures.append(f"Public environment/server dependency is forbidden: {name}")
    if list(FRONTEND.glob(".env*")):
        failures.append("Public frontend must not have environment files")
    output = FRONTEND / "out"
    if not (output / "index.html").is_file():
        failures.append("Build the public static export before running this gate")
    else:
        for path in output.rglob("*"):
            if not path.is_file():
                continue
            name = path.relative_to(output).as_posix()
            if path.suffix == ".py" or path.name.startswith(".env") or ".func/" in name:
                failures.append(f"Non-static/private artifact is forbidden: {name}")
            if path.suffix in {".js", ".html", ".json", ".txt"} and re.search(
                r"https?://[^\s\"'<>]*(?:openai\.azure\.com|services\.ai\.azure\.com|search\.windows\.net|api\.openai\.com)",
                path.read_text(errors="replace"),
            ):
                failures.append(f"Inference/service URL found in artifact: {name}")
    print("Public static/inference boundary: " + ("PASS" if not failures else "FAIL"))
    for failure in failures:
        print(failure)
    return not failures


if __name__ == "__main__":
    raise SystemExit(0 if check() else 1)
