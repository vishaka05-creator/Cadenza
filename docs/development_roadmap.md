# Eight development modules

The following milestones are planned. Current tests cover contracts only.

1. **Ingestion** — Specify device format, clocks, sample rate and buffer
   capacity. Test loss, duplicate timestamps, rollover and replay ordering.
2. **Preprocessing** — Define sensor and anatomical axes, calibration protocol
   and quality flags. Check units, transform direction and prefix invariance.
3. **Locomotion** — Define walking, stationary, other and unknown transitions.
   Test starts, stops and poor-quality input without future context.
4. **Events** — Develop causal bilateral contact and toe-off estimates and
   separate retrospective refinement. Evaluate timing and side errors independently.
5. **Phase** — Specify bilateral support, continuous phase, confidence and
   recovery after missed events. Test wraparound and asymmetric timing.
6. **Metrics** — Define temporal, spatial, asymmetry, stability and variability
   measures with units, assumptions, uncertainty and missingness rules.
7. **Rolling** — Specify window size, stride, minimum usable cycles and gap
   handling. Test boundary inclusion and incomplete windows.
8. **Validation** — Plan independent references and participant splits before
   algorithm work. Freeze matching and scoring rules, then evaluate held-out
   runs with separate computation, detection and forecast measurements.
