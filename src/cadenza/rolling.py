"""Retrospective window boundaries in the output clock."""

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Window:
    start_ns: int
    end_ns: int

    def __post_init__(self) -> None:
        if self.start_ns >= self.end_ns:
            raise ValueError("Expected a nonempty window")
