"""JSON report writer."""
import json
from pathlib import Path

from aihuman.core.models import Finding


def write_json(findings: list[Finding], destination: Path, target: Path) -> None:
    payload = {
        "tool": "AIHuman",
        "schema_version": "1.0",
        "target": str(target),
        "mode": "local-read-only-static",
        "summary": {"candidate_count": len(findings)},
        "findings": [item.to_dict() for item in findings],
        "notice": "Static-analysis candidates are not proof of exploitability.",
    }
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
