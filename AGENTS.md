# Cadenza contributor rules

- Limit work to research on a single lumbar six-axis IMU, Loop 1 and the
  assessment portion of Loop 2. Exclude stimulation commands, treatment
  adaptation and clinical efficacy or safety claims.
- Pipeline A must use only data available at decision time. This includes
  calibration, normalization, alignment and quality checks. Exclude centered
  filters, backward passes, full-record statistics and retrospective feedback.
  Require prefix replay tests for every causal processing change.
- Preserve raw inputs and original causal outputs independently. Pipeline B
  may use later samples and must write separate versioned outputs.
- Never fix toe-off at 60% or contralateral events at 50%. Allow unknown
  sides and missing events. Treat limb identity and spatial measures as
  hypotheses requiring independent validation.
- Distinguish observed, estimated and predicted events. Preserve source
  timestamps, clocks, units, frames, provenance, uncertainty, gaps and
  missing values. Report computation time, detection latency and prediction
  error separately.
- Keep references isolated from algorithm inputs, tuning and preprocessing.
  Never invent ground truth or results. Label test fixtures as such and
  never present infrastructure tests as scientific validation.
- Use the project virtual environment and run `.venv/bin/python -m pytest`.
  Keep changes small and typed. Explain new dependencies before installing.
  Update contracts, tests and docs together.
- Keep datasets in ignored data/ and secrets in ignored local settings.
  Never commit environments, credentials, participant data or embedded
  notebook data. Inspect staged changes and never force-add ignored inputs.
