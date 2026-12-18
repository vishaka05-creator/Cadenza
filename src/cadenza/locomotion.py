"""Locomotion state vocabulary."""

from enum import StrEnum


class Locomotion(StrEnum):
    UNKNOWN = "unknown"
    STATIONARY = "stationary"
    WALKING = "walking"
    OTHER = "other"
