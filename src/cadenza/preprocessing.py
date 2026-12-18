"""Shared sample representation retaining the original measurement."""

from dataclasses import dataclass

from .ingestion import ImuSample, Vector3


@dataclass(frozen=True, slots=True)
class AlignedSample:
    raw: ImuSample
    calibration_id: str
    alignment_id: str
    acceleration_m_s2: Vector3
    angular_velocity_rad_s: Vector3
    quality_flags: tuple[str, ...] | None
