---
title: LX Anonymizer documentation
component: lx-anonymizer
source: https://github.com/wg-lux/lx-anonymizer/blob/00bbe74324c319c70ffcbb356c3f3496b63b4be8/docs/README.md
generated: true
---

`README.md` is the canonical entry point. It contains the supported installation
paths, the quickstart, the public CLI and Python APIs, and the safety boundary
between this package and its caller. This directory contains the longer-lived
guidance that is useful after the first successful run.

## Choose a guide

### Users and operators

- [Configuration reference](https://github.com/wg-lux/lx-anonymizer/blob/00bbe74324c319c70ffcbb356c3f3496b63b4be8/SETTINGS.md) — environment variables, model
  providers, OCR, detector, and video settings.
- [Development environment and Nix outputs](https://github.com/wg-lux/lx-anonymizer/blob/00bbe74324c319c70ffcbb356c3f3496b63b4be8/Devenv.md) — use the repository as
  a `devenv` or Flake input and understand the package variants.
- [Release guide](https://github.com/wg-lux/lx-anonymizer/blob/00bbe74324c319c70ffcbb356c3f3496b63b4be8/RELEASING.md) — maintainer checklist for validation,
  packaging, TestPyPI, and production publication.

### Contributors

- [Contributing](https://github.com/wg-lux/lx-anonymizer/blob/00bbe74324c319c70ffcbb356c3f3496b63b4be8/CONTRIBUTING.md) — local setup, checks, pull requests, and
  project communication.
- [[components/lx-anonymizer/docs/agent_context|Agent context]] — hierarchical manifests, traversal and drift checks.
- [[components/lx-anonymizer/docs/MODEL_CALLS_AND_DECISIONS|Model calls and decision flow]] — the OCR,
  metadata, detector, and anonymization decisions made by the active pipelines.
- [[components/lx-anonymizer/docs/VIDEO_IMPORT_CONCURRENCY_CONTRACT|Video import concurrency contract]] —
  the boundary between `lx-anonymizer` and `endoreg-db` for video attempts,
  temporary resources, cancellation, and cleanup.
- [[components/lx-anonymizer/docs/report_pipeline_concurrency_contract|Report pipeline concurrency contract]]
  — the corresponding report-processing contract.
- [[components/lx-anonymizer/docs/NVENC_ACCELERATION|NVENC acceleration]] — hardware encoding behavior and
  CPU fallback.

### Evaluation and model development

These documents record reproducible engineering work; they are not product
quality claims or substitutes for clinical validation.

- [[components/lx-anonymizer/docs/OCR_BACKEND_EVALUATION|OCR backend evaluation]] — how to run and interpret
  the backend matrix.
- [[components/lx-anonymizer/docs/midi-b-evaluation-2026-07-14|MIDI-B evaluation record]] — dated findings,
  limitations, and acceptance-gate recommendations.
- [[components/lx-anonymizer/docs/phi-region-detector-training|PHI-region detector training]] — dataset,
  synthetic-data, and training workflows.
- [PHI-region detector model README](https://github.com/wg-lux/lx-anonymizer/blob/00bbe74324c319c70ffcbb356c3f3496b63b4be8/models/phi-region-detector/README.md) —
  the model artifact and inference contract.

## Documentation conventions

- Keep user-facing behavior, supported commands, and public API examples in
  `README.md`.
- Keep durable operational contracts and developer procedures in this directory
  or in the linked repository-owned guide.
- Keep dated measurements and experiment results clearly marked as records;
  update them with a new dated record when the evidence changes.
- Do not document secrets, patient data, generated artifacts, or local absolute
  paths as required setup.

When code changes alter a command, public API, configuration variable, output
contract, or safety invariant, update the relevant guide in the same change.
