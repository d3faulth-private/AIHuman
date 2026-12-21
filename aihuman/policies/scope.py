"""Deny-by-default scope primitives for future authorized active testing."""
from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class ScopePolicy:
    """Scope declaration; not yet connected to any network execution."""

    authorized: bool = False
    allowed_hosts: tuple[str, ...] = ()
    excluded_paths: tuple[str, ...] = ()
    max_requests_per_second: float = 1.0

    def permits_host(self, hostname: str) -> bool:
        if not self.authorized or not hostname:
            return False
        candidate = hostname.rstrip(".").lower()
        return any(
            candidate == allowed.lower() or candidate.endswith("." + allowed.lower())
            for allowed in self.allowed_hosts
        )
