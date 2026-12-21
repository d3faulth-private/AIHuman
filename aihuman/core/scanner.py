"""Conservative, read-only source scanner."""
import re
from collections.abc import Iterator
from pathlib import Path

from aihuman.core.models import Finding

DEFAULT_EXTENSIONS = {".py", ".js", ".jsx", ".ts", ".tsx", ".php", ".rb", ".go", ".java"}
EXCLUDED_DIRS = {".git", ".venv", "venv", "node_modules", "dist", "build", "__pycache__"}
RULES: tuple[tuple[str, str, str, re.Pattern[str], str], ...] = (
    ("PY-SEC-001", "Dynamic code evaluation", "high", re.compile(r"\b(?:eval|exec)\s*\("),
     "Avoid evaluating untrusted input; use a constrained parser or explicit dispatch."),
    ("PY-SEC-002", "Subprocess with shell=True", "high",
     re.compile(r"\bsubprocess\.(?:run|Popen|call|check_call|check_output)\s*\([^\n]*\bshell\s*=\s*True"),
     "Prefer argument arrays with shell=False and validate externally supplied arguments."),
    ("PY-SEC-003", "Potential unsafe pickle deserialization", "medium",
     re.compile(r"\bpickle\.loads?\s*\("),
     "Do not deserialize untrusted pickle data; use a safe, schema-validated format."),
    ("GEN-SEC-001", "Possible hard-coded secret", "medium",
     re.compile(r"""(?i)\b(?:api[_-]?key|secret|password|token)\b\s*[:=]\s*['"][^'"]{8,}['"]"""),
     "Move credentials to a secret manager or environment variable and rotate exposed values."),
)


def _iter_files(target: Path) -> Iterator[Path]:
    if target.is_file():
        if target.suffix.lower() in DEFAULT_EXTENSIONS:
            yield target
        return
    for path in target.rglob("*"):
        if not path.is_file() or any(part in EXCLUDED_DIRS for part in path.parts):
            continue
        if path.suffix.lower() in DEFAULT_EXTENSIONS:
            yield path


def scan_path(target: Path, max_file_size_bytes: int = 1_048_576) -> list[Finding]:
    """Inspect source text without importing or executing target code."""
    root = target.resolve()
    findings: list[Finding] = []
    for file_path in _iter_files(root):
        try:
            if file_path.stat().st_size > max_file_size_bytes:
                continue
            content = file_path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        display_path = str(file_path.relative_to(root)) if root.is_dir() else file_path.name
        for line_number, line in enumerate(content.splitlines(), start=1):
            for rule_id, title, severity, pattern, recommendation in RULES:
                if pattern.search(line):
                    findings.append(Finding(
                        rule_id=rule_id, title=title, severity=severity,
                        path=display_path, line=line_number, evidence=line.strip()[:240],
                        recommendation=recommendation,
                    ))
    return findings
