"""Event timing and processing provenance."""

from dataclasses import dataclass
from typing import Literal

Limb = Literal["left", "right", "unknown"]
EventKind = Literal["initial_contact", "toe_off"]


@dataclass(frozen=True, slots=True)
class OutputContext:
    run_id: str
    clock_id: str
    pipeline: Literal["causal", "retrospective"]
    input_through_ns: int
    emitted_ns: int
    compute_ns: int | None

    def __post_init__(self) -> None:
        if self.input_through_ns > self.emitted_ns:
            raise ValueError("Input cutoff exceeds emission time")
        if self.compute_ns is not None and self.compute_ns < 0:
            raise ValueError("Negative computation duration")


@dataclass(frozen=True, slots=True)
class GaitEvent:
    context: OutputContext
    kind: EventKind
    limb: Limb
    evidence: Literal["observed", "estimated", "predicted"]
    event_ns: int
    uncertainty_ns: int | None
    confidence: float | None

    def __post_init__(self) -> None:
        if self.evidence != "predicted" and self.event_ns > self.context.input_through_ns:
            raise ValueError("Only predictions can extend beyond the input cutoff")
        if self.uncertainty_ns is not None and self.uncertainty_ns < 0:
            raise ValueError("Negative timing uncertainty")
        if self.confidence is not None and not 0 <= self.confidence <= 1:
            raise ValueError("Confidence outside [0, 1]")
