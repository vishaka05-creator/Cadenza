"""Bilateral state at the current causal input cutoff."""

from dataclasses import dataclass
from typing import Literal

from .events import OutputContext
from .locomotion import Locomotion


@dataclass(frozen=True, slots=True)
class LimbState:
    support: Literal["stance", "swing", "unknown"]
    phase_fraction: float | None
    confidence: float | None

    def __post_init__(self) -> None:
        if self.phase_fraction is not None and not 0 <= self.phase_fraction < 1:
            raise ValueError("Phase outside [0, 1)")
        if self.confidence is not None and not 0 <= self.confidence <= 1:
            raise ValueError("Confidence outside [0, 1]")


@dataclass(frozen=True, slots=True)
class GaitState:
    context: OutputContext
    locomotion: Locomotion
    left: LimbState
    right: LimbState

    def __post_init__(self) -> None:
        if self.context.pipeline != "causal":
            raise ValueError("GaitState requires causal provenance")
