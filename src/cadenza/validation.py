"""Independent annotations for evaluation only."""

from dataclasses import dataclass

from .events import EventKind, Limb


@dataclass(frozen=True, slots=True)
class ReferenceEvent:
    source_id: str
    clock_id: str
    event_ns: int
    kind: EventKind
    limb: Limb
    uncertainty_ns: int | None
