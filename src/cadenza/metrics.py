"""Retrospective metric outputs."""

from dataclasses import dataclass

from .events import OutputContext
from .rolling import Window


@dataclass(frozen=True, slots=True)
class Metric:
    context: OutputContext
    window: Window
    name: str
    unit: str
    value: float | None
    uncertainty: float | None
    missing_reason: str | None

    def __post_init__(self) -> None:
        if self.context.pipeline != "retrospective":
            raise ValueError("Metrics require retrospective provenance")
        if self.window.end_ns > self.context.input_through_ns:
            raise ValueError("Window extends beyond available data")
        if (self.value is None) != bool(self.missing_reason):
            raise ValueError("Provide a reason only for missing values")
