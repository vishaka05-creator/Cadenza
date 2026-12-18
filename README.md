# Cadenza
Cadenza IMU sensor backend project

Cadenza is a research-stage Python backend for gait assessment with one
lumbar-mounted six-axis IMU. This foundation defines data contracts only.
Loop 1 targets causal gait state and phase. The current portion of Loop 2
targets retrospective gait performance metrics. There are no gait algorithms,
validation results, stimulation commands or treatment adaptation.

## Development

Use Python 3.12 or newer. From the repository root, run the infrastructure
tests in the existing environment with `.venv/bin/python -m pytest`.
Pytest loads `src/` directly. The package uses the standard library.
The test extra declares pytest and packaging uses setuptools at build time.

Read [AGENTS.md](AGENTS.md), the [architecture](docs/architecture.md)
and the [eight-module roadmap](docs/development_roadmap.md) before extending
`src/cadenza/`. Keep shareable settings in `configs/`, exploratory work in
`notebooks/` and reviewed summaries in `reports/`. Clear notebook outputs
and review all artifacts for sensitive information before staging.

For a new checkout, run `mkdir -p data/raw data/processed data/reference`.
These local directories are ignored. Keep original recordings in raw,
derived files in processed and independent evaluation data in reference.
