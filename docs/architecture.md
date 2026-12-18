# Processing boundaries

These interfaces describe intended data flow. Only record definitions and
basic consistency checks exist today.

## Shared acquisition

Ingestion will archive original device records and expose ImuSample with
source and clock IDs, acquisition time in integer nanoseconds, optional
sequence number and sensor XYZ vectors in m/s² and rad/s. Preserve the native
timestamp and conversion details in the source archive. A bounded raw buffer
will serve both consumers with independent read positions. Flag gaps and
overruns without silently interpolating or retiming samples.

Preprocessing will produce AlignedSample retaining the raw record, calibration
and anatomical transform IDs, converted vectors and quality flags. None means
missing or unassessed. An empty flag tuple means assessed with no flags.
Shared transforms must be causal. Future-dependent corrections belong to B.

OutputContext identifies the pipeline, run, clock, latest input time, emission
time and optional computation duration. Each run ID should resolve to input
sources, code revision, configuration, calibration, frame convention and clock
mapping. Compare times only after explicit synchronization to one clock.
Keep original clock readings and synchronization uncertainty.

## Pipeline A · Loop 1

Consume the available aligned prefix in arrival order. Emit Locomotion,
GaitEvent records for initial contact and toe-off, and GaitState at the input
cutoff. Each side has independent stance, swing or unknown support, continuous
phase in [0, 1) and optional confidence in [0, 1]. Define zero at ipsilateral
initial contact. No fixed timing relates the two sides or determines toe-off.
Leave unresolved limb identity unknown. Confidence calibration is pending.

Observed means direct evidence of the event itself. Lumbar inference of foot
contact is estimated. A forecast is predicted and retains its original issue
time even after later confirmation. Timing uncertainty is optional in ns.
Store causal records append-only. A timestamp guard cannot prove causality.
Replay identical prefixes with different suffixes and check that earlier
decisions remain identical, excluding runtime measurements.

## Pipeline B · Loop 2 assessment

Read buffered samples and optionally a read-only causal snapshot. Refine
events with retrospective context, recording a separate run and input cutoff.
Write refined events and metrics separately without changing A or feeding it.
For each rolling window [start, end), report metric name, unit, value and
uncertainty in that unit, or a missing reason. Specify window length, stride,
coverage and exclusion rules before analysis. Target temporal, spatial,
asymmetry, stability and variability measures. Spatial estimates and side
assignments remain unvalidated hypotheses.

## Evaluation boundary

Only validation consumes ReferenceEvent annotations from independent sources.
Freeze outputs before matching. Document clock mapping, matching tolerances,
missed and extra events and reference uncertainty. Measure compute duration
with a monotonic timer. Detection latency is first detection emission minus
matched reference time. Signed prediction error is forecast event time minus
matched reference time. Report forecast lead time separately. Without a
synchronized match, leave reference-based quantities unavailable.
