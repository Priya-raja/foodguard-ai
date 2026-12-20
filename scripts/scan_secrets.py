"""Publication scan. Reports paths only, never matching values.

Not a replacement for provider scanning or a full Git history secret scanner.
"""

from pathlib import Path
import re
from dotenv import dotenv_values

ROOT = Path(__file__).resolve().parent.parent
EXCLUDED = {
    ".git",
    ".venv",
    "node_modules",
    ".next",
    "__pycache__",
    ".pytest_cache",
    ".ruff_cache",
    ".vercel",
    ".local",
}
PATTERNS = [
    re.compile(r"gh[pousr]_[A-Za-z0-9]{30,}"),
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    re.compile(r"(?i)(?:[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})"),
]


def scan():
    private = dotenv_values(ROOT / ".env")
    values = [
        str(private[k])
        for k in ("PROJECT_ENDPOINT", "SEARCH_ENDPOINT", "PROJECT_RESOURCE_ID", "FOODGUARD_ACCESS_TOKEN")
        if private.get(k) and len(str(private[k])) > 10
    ]
    violations = []
    for path in ROOT.rglob("*"):
        if (
            any(p in EXCLUDED for p in path.relative_to(ROOT).parts)
            or not path.is_file()
            or path.name.startswith(".env")
            and path.name != ".env.example"
        ):
            continue
        if path.suffix in (".png", ".jpg", ".woff", ".woff2", ".pyc", ".tsbuildinfo"):
            continue
        text = path.read_text(errors="ignore")
        if any(v in text for v in values) or any(p.search(text) for p in PATTERNS):
            violations.append(str(path.relative_to(ROOT)))
    print("Publication file scan: " + ("PASS" if not violations else "REVIEW REQUIRED: " + ", ".join(violations)))
    return not violations


if __name__ == "__main__":
    raise SystemExit(0 if scan() else 1)
