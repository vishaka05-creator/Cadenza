"""Timestamped six-axis sensor input."""

from dataclasses import dataclass

Vector3 = tuple[float | None, float | None, float | None]


@dataclass(frozen=True, slots=True)
class ImuSample:
    source_id: str
    clock_id: str
    timestamp_ns: int
    sequence: int | None
    acceleration_m_s2: Vector3
    angular_velocity_rad_s: Vector3
