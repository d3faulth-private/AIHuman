"""Shared finding data structures."""
from dataclasses import asdict, dataclass


@dataclass(frozen=True, slots=True)
class Finding:
    rule_id: str
    title: str
    severity: str
    path: str
    line: int
    evidence: str
    confidence: str = "low"
    status: str = "candidate"
    recommendation: str = ""

    def to_dict(self) -> dict[str, str | int]:
        return asdict(self)
