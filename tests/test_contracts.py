from dataclasses import FrozenInstanceError, replace

import pytest

from cadenza.events import GaitEvent, OutputContext
from cadenza.ingestion import ImuSample
from cadenza.locomotion import Locomotion
from cadenza.metrics import Metric
from cadenza.phase import GaitState, LimbState
from cadenza.preprocessing import AlignedSample
from cadenza.rolling import Window
from cadenza.validation import ReferenceEvent


def test_raw_sample_preserves_missing_axis():
    axes = (None, 0.0, None)
    raw = ImuSample("sensor", "clock", 0, None, axes, axes)
    sample = AlignedSample(raw, "cal", "frame", axes, axes, None)
    assert sample.raw is raw and sample.raw.acceleration_m_s2 == axes
    with pytest.raises(FrozenInstanceError):
        raw.timestamp_ns = 1


@pytest.fixture
def causal():
    return OutputContext("run", "clock", "causal", 10, 12, None)


def test_timing_contract(causal):
    with pytest.raises(ValueError, match="cutoff"):
        replace(causal, input_through_ns=13)
    event = GaitEvent(causal, "toe_off", "unknown", "predicted", 20, None, None)
    for evidence in ("estimated", "observed"):
        with pytest.raises(ValueError, match="predictions"):
            replace(event, evidence=evidence)
    assert not issubclass(ReferenceEvent, GaitEvent)


def test_pipeline_separation(causal):
    unknown = LimbState("unknown", None, None)
    state = GaitState(causal, Locomotion.UNKNOWN, unknown, unknown)
    retrospective = replace(causal, pipeline="retrospective")
    with pytest.raises(ValueError, match="causal"):
        replace(state, context=retrospective)
    metric = Metric(retrospective, Window(0, 10), "duration", "s", None, None, "gap")
    with pytest.raises(ValueError, match="retrospective"):
        replace(metric, context=causal)
    with pytest.raises(ValueError, match="reason"):
        replace(metric, missing_reason=None)
    assert state.context == causal


def test_ranges():
    with pytest.raises(ValueError, match="Phase"):
        LimbState("unknown", 1.0, None)
    with pytest.raises(ValueError, match="window"):
        Window(10, 10)
