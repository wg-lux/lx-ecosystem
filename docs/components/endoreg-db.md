---
title: endoreg-db
description: Django data layer and API of the endoscopy registry; imports, stores and processes examinations, media and model outputs.
tags:
- component
- layer/platform
layer: platform
package: endoreg-db
languages:
- python
- rust
depends_on:
- '[[components/lx-data-models|lx-data-models]]'
- '[[components/lx-anonymizer|lx-anonymizer]]'
- '[[components/lx-report-generator|lx-report-generator]]'
used_by:
- '[[components/lx-ai|lx-ai]]'
- '[[components/lx-annotate|lx-annotate]]'
docs_pages: 78
repository: https://github.com/wg-lux/endoreg-db
hub_pin: v2.0.1
generated: true
---

> [!info] Generated page
> Built by `lx-eco docs` from `ecosystem.yml` and the README of [wg-lux/endoreg-db](https://github.com/wg-lux/endoreg-db) at the hub pin (v2.0.1). Edit those sources, not this page.

Django data layer and API of the endoscopy registry; imports, stores and processes examinations, media and model outputs.

- **Depends on:** [[components/lx-data-models|lx-data-models]] · [[components/lx-anonymizer|lx-anonymizer]] · [[components/lx-report-generator|lx-report-generator]]
- **Used by:** [[components/lx-ai|lx-ai]] · [[components/lx-annotate|lx-annotate]]
- **Issues:** [endoreg-db/issues](https://github.com/wg-lux/endoreg-db/issues)

[![Built with devenv](https://devenv.sh/assets/devenv-badge.svg)](https://devenv.sh)

## EndoReg-DB

EndoReg-DB helps endoscopy teams turn reports and recordings into records
they can review, annotate and reuse for research. Applications can import
a report, link findings to an examination and stream anonymized video for
review through a shared Django backend.

Start with the [project overview](https://github.com/wg-lux/endoreg-db/blob/main/docs/project_overview.md). Then follow the
[contributor roadmap](https://github.com/wg-lux/endoreg-db/blob/main/docs/README.md#contributor-roadmap) to explore the system,
set it up locally, and choose a contribution.

### Quick start

Use Linux x86-64 with Nix and `devenv` installed. The [CI setup](https://github.com/wg-lux/endoreg-db/blob/main/.github/workflows/ci.yml)
shows how to install the pinned `devenv` revision. [devenv.nix](https://github.com/wg-lux/endoreg-db/blob/main/devenv.nix)
supplies Python 3.12, `uv`, Rust and the pinned report embedding model.

From the repository root, sync dependencies and enter the development shell.

```bash
devenv tasks run agent:sync
devenv shell
```

Wait for the new prompt, then run these checks inside the shell.

```bash
devenv tasks run test:fast
DJANGO_SETTINGS_MODULE=endoreg_db.config.settings.dev python manage.py check
```

If `psycopg` reports `libpq library not found`, retry inside `devenv shell`
to load the native library paths that the virtual environment alone lacks.

Shell entry and reload activate the existing virtual environment. Run
`agent:sync` again after dependency changes. The fast lane also runs
`test:sync`, so start either task only when no other tests or workers are
using that environment.

The fast lane skips video, AI, pipeline and other expensive tests. The tests start
their own temporary PostgreSQL server, so you do not need a database or a `.env`
file to run them. `manage.py` has no default settings module, so set
`DJANGO_SETTINGS_MODULE` for every management command. Inside the development
shell, `python` is the interpreter of that virtual environment.

For local development, create an empty PostgreSQL database named `endoreg_dev`
on `127.0.0.1:5432` or set the [development connection variables](https://github.com/wg-lux/endoreg-db/blob/main/setup/CONFIGURATION_GUIDE.md#running-management-commands-against-a-database).
Then run `DJANGO_SETTINGS_MODULE=endoreg_db.config.settings.dev python manage.py migrate`.

Git hooks use `prek`: run `prek install -f` inside the development shell to
replace both configured hooks (`pre-commit` and `commit-msg`), including legacy
Python pre-commit shims. Then run `devenv tasks run agent:pre-commit` for the full
default suite. Devenv sets its cache to `.devenv/state/prek`. After changing
the shell configuration, exit and re-enter `devenv shell` or run `direnv reload`
if you use direnv. `devenv tasks run agent:format` runs the configured formatter.

`setup_endoreg_db` loads the pinned application catalogue and runs setup checks.
For site provisioning, clinical package selection, and editable dropdowns, follow
the [data loading guide](https://github.com/wg-lux/endoreg-db/blob/main/docs/wiki/dataloader_yaml_authoring.md). It also explains
when to run `load_base_db_data` separately. The
[configuration guide](https://github.com/wg-lux/endoreg-db/blob/main/setup/CONFIGURATION_GUIDE.md) covers environment variables,
deployment roles, and protected storage.

### PyPI distributions

The release matrix targets CPython 3.12 wheels for Linux x86-64 and ARM64
(manylinux2014), macOS Intel and Apple Silicon, and one source distribution.
Check the file list for the specific version on PyPI. For 1.9.7 through 2.0.0 only the
Linux x86-64 wheel and source archive were published. Windows is unsupported. [scripts/release_wheel.sh](https://github.com/wg-lux/endoreg-db/blob/main/scripts/release_wheel.sh)
builds each target, checks metadata with Twine, and smoke-tests the installed
native extension. It runs the same way locally and in the
[publish workflow](https://github.com/wg-lux/endoreg-db/blob/main/.github/workflows/publish.yml):

```sh
scripts/release_wheel.sh build linux-x86_64 dist   # also linux-aarch64, sdist
scripts/release_wheel.sh check dist
scripts/release_wheel.sh smoke dist/*manylinux*_x86_64.whl
scripts/release_wheel.sh rehearse dist/*manylinux*_x86_64.whl
scripts/release_wheel.sh rehearse dist/*manylinux*_x86_64.whl clinical
scripts/release_wheel.sh matrix dist  # after collecting all five artifacts
```

Run these commands from the release checkout as an unprivileged user with uv and PostgreSQL server tools on
PATH. They create private socket-only clusters and disposable runtime roots.
The hub check installs the wheel without extras, migrates an empty database,
loads reference data and checks Django and Celery. A separate database starts
at the 1.9.7 schema (0127) with a synthetic reference receipt and checks tag
projection after migration. The clinical run also requires FFmpeg, FFprobe,
libmagic, Tesseract with German and English data, and network access to fetch
processing dependencies and recognition models. CPU inference must complete
without the PDF detector switching to OCR-only redaction. The check retrieves
both anonymized artifacts through protected storage. Synthetic inputs do not establish clinical accuracy.

#### Upgrade notes for the next release after 2.0.0

- Install `endoreg-db` for the hub. PostgreSQL support is included. Workers
  previously using the default install must now select `endoreg-db[cpu]` or
  `endoreg-db[gpu]` for processing. These select the ONNX runtime. For CPU-only
  PyTorch use the CPU wheel index for torch and torchvision. Do not mix ONNX
  runtimes. Add `training` for Lightning, e.g. `endoreg-db[gpu,training]` to
  restore the former full stack. Keep existing storage keys and deployment roles.
- This packaging change adds no migrations. Upgrades from 1.9.7 traverse
  0128–0138. Stop ingestion and drain workers, back up PostgreSQL and encrypted
  storage together, then run migrations and verify reference data before
  restarting workers and the API with matching versions.
- If verification fails, keep writes stopped. Restore the prior environment and
  matching database and storage snapshot. Reversing 0128 alone cannot undo
  its data projection. Rehearse on an isolated copy before production.
- For each release record the version, supported platforms, dependency and
  configuration changes, migration range, service restart order, verification
  results and rollback procedure in the release notes.

Linux builds need podman or docker. Smoke-testing the ARM64 wheel on an
x86-64 host needs QEMU user emulation; on NixOS, set
`boot.binfmt.emulatedSystems = [ "aarch64-linux" ];`. macOS wheels build only
on a macOS host of the matching architecture. Full Linux ARM64 deployment still requires building pinned dependencies that currently ship
only x86-64 wheels, including the report PDF renderer. Protected file recovery
uses Linux filesystem interfaces.

Verify each target locally and report any unavailable hosts as blockers. Publish a GitHub
release tagged `v<version>` matching `pyproject.toml` to upload the complete
set through PyPI Trusted Publishing. Configure the `publish.yml` workflow with
the `pypi` environment on the PyPI project. See the [wheel release
criteria](https://github.com/wg-lux/endoreg-db/blob/main/feature-tracking/MultiplatformPyPIWheels.yml).

### Explore and contribute

Start with a task someone struggles to finish. For example, can a reviewer
play a recording after a worker restarts without asking an operator to retry
the import? [Choose an outcome](https://github.com/wg-lux/endoreg-db/blob/main/feature-tracking/README.md#choose-an-outcome)
and show how your change improves it.

| Your goal | Start here |
| --- | --- |
| Understand the project | [Capabilities and deployment roles](https://github.com/wg-lux/endoreg-db/blob/main/docs/project_overview.md) |
| Make a first contribution | [Contributor roadmap](https://github.com/wg-lux/endoreg-db/blob/main/docs/README.md#contributor-roadmap) |
| Explore development areas | [Project development](https://github.com/wg-lux/endoreg-db/blob/main/docs/README.md#project-development) |
| Integrate an application | [API, access, and security](https://github.com/wg-lux/endoreg-db/blob/main/docs/README.md#api-access-and-security) |
| Run a deployment | [Deployment and operations](https://github.com/wg-lux/endoreg-db/blob/main/docs/README.md#deployment-and-operations) |
| Try the data models | [Django shell examples](https://github.com/wg-lux/endoreg-db/blob/main/docs/developer_examples.md) |
| Check feature progress | [Feature tracker](https://github.com/wg-lux/endoreg-db/blob/main/feature-tracking/README.md) |

### Development

Run the fast test lane:

```bash
devenv tasks run test:fast
```

Read [AGENTS.md](https://github.com/wg-lux/endoreg-db/blob/main/AGENTS.md) for contribution rules and required checks. The
[documentation index](https://github.com/wg-lux/endoreg-db/blob/main/docs/README.md) links to guides, contracts, and runbooks.

Changes are integrated on `prototype` and released from `main`. See the
[branching strategy](https://github.com/wg-lux/endoreg-db/blob/main/BRANCHING.md) before opening a pull request.

### Data handling

Local watchers and authenticated APIs use shared import services. Applications
access media through center-scoped APIs. Deployments provide encrypted storage
as required by their storage profile.

Read the [privacy guide](https://github.com/wg-lux/endoreg-db/blob/main/setup/HOW_WE_KEEP_DATA_PRIVATE.md) and
[video storage contract](https://github.com/wg-lux/endoreg-db/blob/main/docs/video_storage_normalization.md) before changing
these workflows. See [backup and recovery](https://github.com/wg-lux/endoreg-db/blob/main/docs/backup_recovery.md) for recovery
procedures.

### Repository map

| Path | Contents |
| --- | --- |
| `endoreg_db/` | Application, services, models, commands, and seed data |
| `docs/` | Architecture, APIs, guides, and runbooks |
| `setup/` | Configuration, privacy, and AI setup |
| `feature-tracking/` | Feature scope, acceptance criteria, and verification evidence |
| `tests/` | Automated tests grouped by application area |
| `scripts/` | Repository tools and checks; GPU diagnostics are in `diagnostics/` |
| `workflow/` | Reusable workflow profiles |

Further reading: [AI model setup](https://github.com/wg-lux/endoreg-db/blob/main/setup/AI_MODEL_SETUP.md),
[companion tools](https://github.com/wg-lux/endoreg-db/blob/main/docs/companion_tools.md), and [license](https://github.com/wg-lux/endoreg-db/blob/main/LICENSE).

## Documentation

78 pages imported from `docs/` of endoreg-db at the hub pin.

- [[components/endoreg-db/docs/ai_model_configuration|AI Model Configuration]]
- [[components/endoreg-db/docs/ai_dataset_attachment_contract|AI dataset attachment contract]]
- [[components/endoreg-db/docs/api_route_test_matrix|API Route Test Matrix]]
- [[components/endoreg-db/docs/activation_science|Activation energy and timing analysis]]
- [[components/endoreg-db/docs/annotation_export_guide|Annotation Export Guide]]
- [[components/endoreg-db/docs/annotation_source_scope_training|Annotation Source Scope For Image Multilabel Training]]
- [[components/endoreg-db/docs/anonymization_contract|Anonymization and Release Contract]]
- [[components/endoreg-db/docs/storage_lifecycle|Application Storage and Cleanup]]
- [[components/endoreg-db/docs/patient_matching_2pc_assessment|Approach A: private comparison of existing patient HMACs]]
- [[components/endoreg-db/docs/assisted_reporting_api_integration|Assisted reporting API integration]]
- [[components/endoreg-db/docs/audit_ledger_operations|Audit ledger operations]]
- [[components/endoreg-db/docs/case_graph_persistence|Case Graph Persistence]]
- [[components/endoreg-db/docs/center_access_operations|Center access and central-hub video visibility]]
- [[components/endoreg-db/docs/code_quality|Code Quality and Maintainability Boundaries]]
- [[components/endoreg-db/docs/colonoscopy-requirements-plan|Colonoscopy Requirements Context]]
- [[components/endoreg-db/docs/companion_tools|Companion tools in the development checkout]]
- [[components/endoreg-db/docs/configurable_ai_setup|Configurable AI Setup]]
- [[components/endoreg-db/docs/documentation_governance|Cross-Repository Documentation Governance]]
- [[components/endoreg-db/docs/dicom_interoperability|DICOM interoperability: integration contract and runbook]]
- [[components/endoreg-db/docs/backup_recovery|Database backup and recovery]]
- [[components/endoreg-db/docs/deployment_note_hub_contract|Deployment Note: Hub Contract Changes for Downstream Consumers]]
- [[components/endoreg-db/docs/electrosurgical_video_alignment|Electrosurgical measurements on the video timeline]]
- [[components/endoreg-db/docs/dependencies|EndoReg DB dependency inventory]]
- [[components/endoreg-db/docs/README|EndoReg-DB Documentation]]
- [[components/endoreg-db/docs/developer_examples|Explore model relationships in the Django shell]]
- [[components/endoreg-db/docs/fhir_r4_export|FHIR R4 Export: Integration Contract and Operations]]
- [[components/endoreg-db/docs/report_finding_extraction|Finding presence from imported report text]]
- [[components/endoreg-db/docs/video_pts_fps_callsite_inventory|Frame rate, presentation timestamps and frame provenance]]
- [[components/endoreg-db/docs/lxdm_contract_inventory|Generated LXDM contract-to-consumer inventory]]
- [[components/endoreg-db/docs/agent_context|Hierarchical agent context]]
- [[components/endoreg-db/docs/hub_transfer_storage_freeing|Hub Transfer Storage Freeing: Design and Implementation Plan]]
- [[components/endoreg-db/docs/hub_ingest_operations|Hub ingest operations]]
- [[components/endoreg-db/docs/hub_intake_gateway|Hub media intake gateway]]
- [[components/endoreg-db/docs/human_validation_workflow|Human Validation Between Import and Export]]
- [[components/endoreg-db/docs/report_import_concurrency_implementation|Implementation Guide for Stable Concurrent Report Imports]]
- [[components/endoreg-db/docs/study_table_import|Importing Study Tables with YAML Mappings]]
- [[components/endoreg-db/docs/key_rotation|Key rotation without losing existing data]]
- [[components/endoreg-db/docs/lxdm_contract_usage_audit|LXDM Contract Usage Audit]]
- [[components/endoreg-db/docs/dtypes_lookup_module_entrypoint|LXDM host integration and persistence contract]]
- [[components/endoreg-db/docs/endoreg-db-threat-model|Linkage and Identification]]
- [[components/endoreg-db/docs/local_study_server_deployment|Local Study Server Deployment]]
- [[components/endoreg-db/docs/identity_ring_enrollment|Local identity keyrings]]
- [[components/endoreg-db/docs/maintainer_media_recovery|Maintainer Media Recovery: Design and Implementation Plan]]
- [[components/endoreg-db/docs/medical_ledger_contract|Medical ledger integration contract]]
- [[components/endoreg-db/docs/model_layer_map_for_agents|Model Layer Map For Agents]]
- [[components/endoreg-db/docs/rust_backend|Native Rust backend]]
- [[components/endoreg-db/docs/secret_rotation|Online rotation of media, identity and Django signing secrets]]
- [[components/endoreg-db/docs/hub_transfer_state_machine|Outbound Hub Transfer State Machine]]
- [[components/endoreg-db/docs/package_kinds_host_guide|Package kinds in endoreg-db]]
- [[components/endoreg-db/docs/source_patient_matching|Patient identity and private cross-center matching]]
- [[components/endoreg-db/docs/patient_matching_threat_model|Patient linkage under complete key compromise]]
- [[components/endoreg-db/docs/persistence_model_ownership|Persistence ownership]]
- [[components/endoreg-db/docs/annotation_comparisons|Personal Annotation Comparisons]]
- [[components/endoreg-db/docs/training-streams|Processed frame streams for lx-ai-core training]]
- [[components/endoreg-db/docs/profiling|Profile local import and streaming work]]
- [[components/endoreg-db/docs/project_overview|Project overview]]
- [[components/endoreg-db/docs/annotation_training_selection|Reviewed training annotation selection]]
- [[components/endoreg-db/docs/sensitive_meta_lifecycle|Sensitive metadata lifecycle for video imports]]
- [[components/endoreg-db/docs/image_hash_publication|Sensitivity of file hash checks to pixel changes]]
- [[components/endoreg-db/docs/state_mutation_ownership|State Mutation Ownership]]
- [[components/endoreg-db/docs/supported_formats_csv|Supported Tabular Import Formats]]
- [[components/endoreg-db/docs/hub_transfer_typed_contract|Typed Hub Transfer Contract 5.0]]
- [[components/endoreg-db/docs/video_frame_extraction_contract|Video Frame Extraction Contract]]
- [[components/endoreg-db/docs/video_hls_permissions_and_streaming|Video HTTP Live Streaming Permissions and Streaming Contract]]
- [[components/endoreg-db/docs/video_import_concurrency_contract|Video Import Concurrency Contract]]
- [[components/endoreg-db/docs/video_storage_normalization|Video Storage Normalization]]
- [[components/endoreg-db/docs/video_temporal_inference|Video Temporal Inference]]
- [[components/endoreg-db/docs/video_reimport_budget|Video re-import processing budget]]
- [[components/endoreg-db/docs/endoreg_db_state_management|endoreg_db — State Management]]
- **guides/**
  - [[components/endoreg-db/docs/guides/k_pseudonymity_release|Controlled `(k, l, t)` Release View]]
- **ops/**
  - **nixos/**
    - [[components/endoreg-db/docs/ops/nixos/video_format_reconciliation|Video Format Reconciliation Services]]
- **wiki/**
  - [[components/endoreg-db/docs/wiki/reference_catalog_migration|Current reference catalogue reconciliation]]
  - [[components/endoreg-db/docs/wiki/dataloader_yaml_authoring|Dataloader YAML Authoring Guide]]
  - [[components/endoreg-db/docs/wiki/frame_annotation_current_support|Frame Annotation: Current Supported Integration]]
  - [[components/endoreg-db/docs/wiki/hub_ingest_current_state|Hub Functionality Current State]]
  - [[components/endoreg-db/docs/wiki/new_setup_overview|New Setup Overview]]
  - [[components/endoreg-db/docs/wiki/new_setup_general_purpose|New Setup: General Purpose]]
  - [[components/endoreg-db/docs/wiki/README|Wiki workflow guides]]
