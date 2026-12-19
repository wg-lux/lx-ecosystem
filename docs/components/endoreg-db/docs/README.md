---
title: EndoReg-DB Documentation
component: endoreg-db
source: https://github.com/wg-lux/endoreg-db/blob/44fdcf774e5f69fe3b3c4005f201c84f064c524b/docs/README.md
generated: true
---

Start with your task below. Guides describe operation; the
[feature tracker](https://github.com/wg-lux/endoreg-db/blob/44fdcf774e5f69fe3b3c4005f201c84f064c524b/feature-tracking/README.md) records readiness and evidence.

## Upgrading or recovering encrypted media

| Your task | Start here |
| --- | --- |
| Use the application during maintenance | Ask the operator when imports and editing can resume. Report missing or unreadable media; do not delete or reimport it as a repair. |
| Understand what changed | [Current changelog](https://github.com/wg-lux/endoreg-db/blob/44fdcf774e5f69fe3b3c4005f201c84f064c524b/changelog.md): effects on existing and partially migrated machines. |
| Upgrade v1 files or resume a partial migration | [[components/endoreg-db/docs/secret_rotation#v1-machines-and-interrupted-media-migrations\|Operator procedure]]: prerequisites, preview, apply and verification. |
| Interpret a migration result | [[components/endoreg-db/docs/secret_rotation#read-the-media-migration-result\|Result guide]]: counts and next actions. |
| Review or implement the format | [[components/endoreg-db/docs/secret_rotation#format-versions\|Format contract]] and [review evidence](https://github.com/wg-lux/endoreg-db/blob/44fdcf774e5f69fe3b3c4005f201c84f064c524b/feature-tracking/reports/lxenc_v2_review.md). |

## Research use

| Your task | Start here |
| --- | --- |
| Build a study cohort from study tables | [[components/endoreg-db/docs/study_table_import\|Study table import]] |
| Release a de-identified table | [[components/endoreg-db/docs/guides/k_pseudonymity_release\|Controlled k-anonymity release view]] |
| Export annotations or frames | [[components/endoreg-db/docs/annotation_export_guide\|Annotation export]], [[components/endoreg-db/docs/training-streams\|processed frame streams]] |
| Assemble training datasets | [[components/endoreg-db/docs/annotation_training_selection\|Reviewed annotation selection]], [[components/endoreg-db/docs/ai_dataset_attachment_contract\|AI dataset attachment]] |
| Export examinations as Fast Healthcare Interoperability Resources (FHIR) | [[components/endoreg-db/docs/fhir_r4_export\|FHIR R4 export]] |
| Learn what is anonymized | [Data privacy guide](https://github.com/wg-lux/endoreg-db/blob/44fdcf774e5f69fe3b3c4005f201c84f064c524b/setup/HOW_WE_KEEP_DATA_PRIVATE.md) |

## Deployment and Operations

| Task | Runbook |
| --- | --- |
| Configure or deploy a node | [Configuration](https://github.com/wg-lux/endoreg-db/blob/44fdcf774e5f69fe3b3c4005f201c84f064c524b/setup/CONFIGURATION_GUIDE.md), [[components/endoreg-db/docs/local_study_server_deployment\|study server]] |
| Diagnose imports or transfers | [[components/endoreg-db/docs/hub_ingest_operations#diagnostics-and-restart\|Hub operations]], [[components/endoreg-db/docs/hub_ingest_operations#incident-workflow\|incident workflow]] |
| Fix login or center access | [[components/endoreg-db/docs/center_access_operations#diagnosis\|Center access]] |
| Check audit integrity | [[components/endoreg-db/docs/audit_ledger_operations#operation-and-alerting\|Audit ledger]] |
| Recover a database and media | [[components/endoreg-db/docs/backup_recovery\|Backup requirements]], [[components/endoreg-db/docs/hub_ingest_operations#backup-and-restore\|hub restore]] |
| Inspect storage or interrupted video work | [[components/endoreg-db/docs/video_storage_normalization#storage-inventory\|Storage inventory]], [[components/endoreg-db/docs/video_storage_normalization#abort-and-recovery\|recovery]] |
| Reconcile video formats | [[components/endoreg-db/docs/ops/nixos/video_format_reconciliation\|Reconciliation service]] |
| Inspect hub behavior | [[components/endoreg-db/docs/wiki/hub_ingest_current_state\|Hub ingest reference]] |

## Contributor roadmap

1. Read the [[components/endoreg-db/docs/project_overview|project overview]] and [privacy guide](https://github.com/wg-lux/endoreg-db/blob/44fdcf774e5f69fe3b3c4005f201c84f064c524b/setup/HOW_WE_KEEP_DATA_PRIVATE.md).
2. Follow the [quick start](https://github.com/wg-lux/endoreg-db/blob/44fdcf774e5f69fe3b3c4005f201c84f064c524b/README.md#quick-start); run `devenv tasks run test:fast`.
3. Try the [[components/endoreg-db/docs/developer_examples|Django shell examples]] and choose a workflow below.
4. Read its feature criteria, implementation and tests before editing.
5. Follow [AGENTS.md](https://github.com/wg-lux/endoreg-db/blob/44fdcf774e5f69fe3b3c4005f201c84f064c524b/AGENTS.md) for coordination and verification.

## Project development

| Area | Focus | Tracked work |
| --- | --- | --- |
| Reliable imports | Input validation, duplicate detection, retries, and recovery | [Import pipeline](https://github.com/wg-lux/endoreg-db/blob/44fdcf774e5f69fe3b3c4005f201c84f064c524b/feature-tracking/ImportPipelineRobustness.yml) |
| Media lifecycle | Bounded video storage, streaming, cleanup, and timeline integrity | [Video storage](https://github.com/wg-lux/endoreg-db/blob/44fdcf774e5f69fe3b3c4005f201c84f064c524b/feature-tracking/VideoStorageNormalization.yml) |
| Clinical reporting | Report import, editing, persistence, and assisted reporting | [Reporting](https://github.com/wg-lux/endoreg-db/blob/44fdcf774e5f69fe3b3c4005f201c84f064c524b/feature-tracking/Reporting.yml), [API integration](https://github.com/wg-lux/endoreg-db/blob/44fdcf774e5f69fe3b3c4005f201c84f064c524b/feature-tracking/AssistedReportingApiIntegration.yml) |
| Shared clinical definitions | Typed, repeatable loading of terminology and YAML data | [Data loading](https://github.com/wg-lux/endoreg-db/blob/44fdcf774e5f69fe3b3c4005f201c84f064c524b/feature-tracking/DataLoading.yml) |
| APIs and privacy | Stable endpoints, access control, anonymization, and review | [API contracts](https://github.com/wg-lux/endoreg-db/blob/44fdcf774e5f69fe3b3c4005f201c84f064c524b/feature-tracking/ApiContracts.yml), [anonymization](https://github.com/wg-lux/endoreg-db/blob/44fdcf774e5f69fe3b3c4005f201c84f064c524b/feature-tracking/Anonymization.yml) |
| Maintainability | Clear ownership, focused helpers, useful tests, and documentation | [Code quality](https://github.com/wg-lux/endoreg-db/blob/44fdcf774e5f69fe3b3c4005f201c84f064c524b/feature-tracking/CodeQuality.yml), [documentation](https://github.com/wg-lux/endoreg-db/blob/44fdcf774e5f69fe3b3c4005f201c84f064c524b/feature-tracking/Documentation.yml) |

## Browse by task

- [Install, configure, or deploy](#deployment-and-operations)
- [Understand data models](#architecture-and-domain-contracts)
- [Use APIs or manage access](#api-access-and-security)
- [Load data or configure reports and AI](#data-loading-and-reporting)
- [Work with media and annotations](#media-and-annotation)
- [Use data for research](#research-use)
- [Explore design history](#design-references)

## Architecture and Domain Contracts

- [[components/endoreg-db/docs/rust_backend|Native Rust backend]]
- [[components/endoreg-db/docs/case_graph_persistence|Case graph persistence]]
- [[components/endoreg-db/docs/medical_ledger_contract|Medical ledger integration]]
- [[components/endoreg-db/docs/dtypes_lookup_module_entrypoint|LXDM host integration and persistence]]
- [[components/endoreg-db/docs/package_kinds_host_guide|Package kinds in the host]]
- [[components/endoreg-db/docs/lxdm_contract_usage_audit|LXDM contract usage audit]]
- [[components/endoreg-db/docs/dicom_interoperability|DICOM interoperability]]
- [[components/endoreg-db/docs/fhir_r4_export|FHIR R4 export]]
- [[components/endoreg-db/docs/guides/k_pseudonymity_release|Controlled k-anonymity release view]]
- [[components/endoreg-db/docs/code_quality|Code quality and maintainability boundaries]]

## API, Access, and Security

- [Data privacy and storage overview](https://github.com/wg-lux/endoreg-db/blob/44fdcf774e5f69fe3b3c4005f201c84f064c524b/setup/HOW_WE_KEEP_DATA_PRIVATE.md)
- [[components/endoreg-db/docs/sensitive_meta_lifecycle|Sensitive metadata lifecycle (implementation reference)]]
- [[components/endoreg-db/docs/key_rotation|Key rotation and recovery]]
- [[components/endoreg-db/docs/secret_rotation|Online secret rotation contracts]]
- [[components/endoreg-db/docs/api_route_test_matrix|API route test matrix]]
- [[components/endoreg-db/docs/center_access_operations|Center access operations]]
- [[components/endoreg-db/docs/anonymization_contract|Anonymization and release contract]]
- [[components/endoreg-db/docs/assisted_reporting_api_integration|Assisted-reporting API integration]]
- [[components/endoreg-db/docs/deployment_note_hub_contract|Hub contract deployment note]]
- [[components/endoreg-db/docs/hub_transfer_typed_contract|Hub transfer typed contract]]
- [[components/endoreg-db/docs/audit_ledger_operations|Audit ledger operations]]

## Data Loading and Reporting

- [Configuration guide](https://github.com/wg-lux/endoreg-db/blob/44fdcf774e5f69fe3b3c4005f201c84f064c524b/setup/CONFIGURATION_GUIDE.md)
- [AI model setup](https://github.com/wg-lux/endoreg-db/blob/44fdcf774e5f69fe3b3c4005f201c84f064c524b/setup/AI_MODEL_SETUP.md)
- [[components/endoreg-db/docs/wiki/dataloader_yaml_authoring|Dataloader YAML authoring]]
- [[components/endoreg-db/docs/wiki/reference_catalog_migration|Legacy reference catalogue reconciliation]]
- [[components/endoreg-db/docs/supported_formats_csv|Supported tabular import formats]]
- [[components/endoreg-db/docs/report_import_concurrency_implementation|Stable concurrent report imports]]
- [[components/endoreg-db/docs/ai_model_configuration|AI model configuration]]
- [[components/endoreg-db/docs/configurable_ai_setup|Configurable AI setup]]

## Media and Annotation

Start with [[components/endoreg-db/docs/storage_lifecycle|application storage and cleanup]] for the
current repository-wide storage model. Read [[components/endoreg-db/docs/video_storage_normalization|video storage normalization]] before changing video import,
storage, transcoding, publication, or cleanup behavior.

- [[components/endoreg-db/docs/video_import_concurrency_contract|Video import concurrency]]
- [[components/endoreg-db/docs/video_pts_fps_callsite_inventory|Video timestamp and frame-rate call-site inventory]]
- [[components/endoreg-db/docs/video_hls_permissions_and_streaming|HLS permissions and streaming]]
- [[components/endoreg-db/docs/video_frame_extraction_contract|Video frame extraction]]
- [[components/endoreg-db/docs/video_temporal_inference|Video temporal inference]]
- [[components/endoreg-db/docs/ops/nixos/video_format_reconciliation|Video format reconciliation services]]
- [[components/endoreg-db/docs/wiki/frame_annotation_current_support|Frame annotation support]]
- [[components/endoreg-db/docs/annotation_export_guide|Annotation export]]
- [[components/endoreg-db/docs/annotation_source_scope_training|Annotation source scope for training]]
- [[components/endoreg-db/docs/annotation_training_selection|Reviewed training annotation selection]]
- [[components/endoreg-db/docs/training-streams|Processed training frame streams]]
- [[components/endoreg-db/docs/video_reimport_budget|Video reimport processing budget]]

## Reference and Supporting Material

- [[components/endoreg-db/docs/profiling|Profiling imports and reimports]]
- [[components/endoreg-db/docs/supported_formats_csv|Supported tabular import formats]]
- [[components/endoreg-db/docs/wiki/new_setup_overview|Dataloader setup overview]]
- [[components/endoreg-db/docs/wiki/new_setup_general_purpose|General data-loading operating model]]
- [Sphinx API reference entry point](source/index.rst)

## Generated References

- [[components/endoreg-db/docs/lxdm_contract_inventory|LXDM contract-to-consumer inventory]] is generated
  by `scripts/audit_lxdm_contract_usage.py`; regenerate it instead of editing it
  manually.
- `source/*.rst` contains the Sphinx API-reference entry points. Build output is
  disposable and is not a documentation source.

## Design References

These pages explain earlier designs and decisions. Their linked feature YAML
records current scope and evidence.

- [[components/endoreg-db/docs/colonoscopy-requirements-plan|Historical colonoscopy requirements context]] →
  [`Colonoscopy.yml`](https://github.com/wg-lux/endoreg-db/blob/44fdcf774e5f69fe3b3c4005f201c84f064c524b/feature-tracking/Colonoscopy.yml)
- [[components/endoreg-db/docs/report_import_concurrency_implementation|Report import design]] →
  [Reporting.yml](https://github.com/wg-lux/endoreg-db/blob/44fdcf774e5f69fe3b3c4005f201c84f064c524b/feature-tracking/Reporting.yml)

## Authoring Rules

Write short English Markdown guides for human readers. Lead with the task,
required conditions, steps, expected result, and recovery action. Link to the
owning contract instead of repeating it. Preserve exact commands and identifiers.
Keep readiness assessments in feature YAML and follow
[[components/endoreg-db/docs/documentation_governance|documentation governance]] for review and publication.
