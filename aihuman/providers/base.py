"""Provider-neutral interface for future model integrations."""
from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class ModelResponse:
    text: str
    provider: str
    model: str


class ModelProvider(ABC):
    """Minimal adapter contract. Model output is untrusted and never self-executing."""

    @abstractmethod
    def complete(self, prompt: str, *, system: str = "") -> ModelResponse:
        """Return a model response without executing any suggested actions."""
