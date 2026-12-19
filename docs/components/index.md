---
title: Components
generated: true
---

Each component is its own repository with its own releases. The hub pins a set of
releases that are known to work together. For a sortable view, open
[[component-table.base|the component table]].

| component | layer | languages | summary |
|---|---|---|---|
| [[components/lx-data-models\|lx-data-models]] | foundation | python, rust | Typed clinical data models, terminology knowledge bases and interoperability contracts (FHIR) shared by every other component. |
| [[components/lx-anonymizer\|lx-anonymizer]] | services | python, rust | De-identification of reports, endoscopy video and DICOM, with OCR/LLM-assisted PHI detection. |
| [[components/lx-report-generator\|lx-report-generator]] | services | rust | Rust PDF renderer that produces structured clinical reports from typed payloads. |
| [[components/lx-report-parser\|lx-report-parser]] | services | python, rust | LLM-backed parser that extracts lx-data-models concepts from free-text reports. |
| [[components/lx-terminology-editor\|lx-terminology-editor]] | services | python, javascript | Editor for terminology knowledge-base modules built on lx-data-models. |
| [[components/endoreg-db\|endoreg-db]] | platform | python, rust | Django data layer and API of the endoscopy registry; imports, stores and processes examinations, media and model outputs. |
| [[components/lx-ai\|lx-ai]] | applications | python | Training and inference of AI models on data managed by endoreg-db. |
| [[components/lx-annotate\|lx-annotate]] | applications | python, typescript | Reporting and annotation platform (Django + Vue) for reviewing and correcting model output. |
| [[components/luxnix\|luxnix]] | infrastructure | nix, python | NixOS fleet configuration and deployment of the ecosystem on clinic hardware. |

## Dependencies

Arrows point from a component to what it depends on.

```mermaid
flowchart BT
  subgraph foundation
    lx_data_models["lx-data-models"]
  end
  subgraph services
    lx_anonymizer["lx-anonymizer"]
    lx_report_generator["lx-report-generator"]
    lx_report_parser["lx-report-parser"]
    lx_terminology_editor["lx-terminology-editor"]
  end
  subgraph platform
    endoreg_db["endoreg-db"]
  end
  subgraph applications
    lx_ai["lx-ai"]
    lx_annotate["lx-annotate"]
  end
  subgraph infrastructure
    luxnix["luxnix"]
  end
  lx_anonymizer --> lx_data_models
  lx_report_parser --> lx_data_models
  lx_terminology_editor --> lx_data_models
  endoreg_db --> lx_data_models
  endoreg_db --> lx_anonymizer
  endoreg_db --> lx_report_generator
  lx_ai --> endoreg_db
  lx_ai --> lx_data_models
  lx_annotate --> endoreg_db
  lx_annotate --> lx_anonymizer
  lx_annotate --> lx_data_models
  luxnix --> lx_annotate
```
