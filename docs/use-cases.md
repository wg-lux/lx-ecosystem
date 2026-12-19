---
title: "Use cases"
description: What people use the lx ecosystem for, and which components carry each step.
tags:
  - overview
---

The components serve one main workflow: take endoscopy footage and reports from
the procedure to an anonymized clinical report whose findings trace back to the
evidence. Around that workflow sit supporting tasks such as authoring
terminology, training AI models and running the software on clinic hardware.

This page maps each use case to the components that carry it. For layers and
dependency rules, see [[architecture|Architecture]]; for the dependency graph and
component summaries, see the [[components/index|component overview]].

## Main workflow: from procedure to report

Each step names the components that do the work. `lx-annotate` is the
application clinicians open; it runs on the `endoreg-db` platform, which calls
the service components.

```mermaid
flowchart LR
  import["1. Import media<br/><i>lx-annotate, endoreg-db</i>"]
  anonymize["2. Anonymize<br/><i>lx-anonymizer</i>"]
  review["3. Review and annotate<br/><i>lx-annotate</i>"]
  structure["4. Structure the findings<br/><i>lx-data-models, endoreg-db</i>"]
  report["5. Report and reuse<br/><i>lx-report-generator, endoreg-db</i>"]
  import --> anonymize --> review --> structure --> report
```

| Step | What happens | Components |
|---|---|---|
| 1. Import media | Videos and PDF reports arrive through a file watcher and are imported into the registry. | [[components/lx-annotate\|lx-annotate]], [[components/endoreg-db\|endoreg-db]] |
| 2. Anonymize | Patient data is masked in video frames and report PDFs before media is used further. | [[components/lx-anonymizer\|lx-anonymizer]] |
| 3. Review and annotate | Clinicians review footage, correct AI suggestions and mark video segments. | [[components/lx-annotate\|lx-annotate]] |
| 4. Structure the findings | Findings are recorded as typed data and checked against versioned terminology. | [[components/lx-data-models\|lx-data-models]], [[components/endoreg-db\|endoreg-db]] |
| 5. Report and reuse | A PDF report is rendered for clinician approval; the structured data can be reused for research. | [[components/lx-report-generator\|lx-report-generator]], [[components/endoreg-db\|endoreg-db]] |

## Supporting use cases

| Use case | Who | Components |
|---|---|---|
| Author and share terminology packages | Terminology authors | [[components/lx-terminology-editor\|lx-terminology-editor]] writes YAML packages that [[components/lx-data-models\|lx-data-models]] validates and loads |
| Extract concepts from free-text reports | Researchers, integrators | [[components/lx-report-parser\|lx-report-parser]], using the concepts of [[components/lx-data-models\|lx-data-models]] |
| Train and evaluate AI models | Data scientists | [[components/lx-ai\|lx-ai]] on data managed by [[components/endoreg-db\|endoreg-db]] |
| Exchange data with other systems | Integrators | [[components/lx-data-models\|lx-data-models]] (FHIR conversion) |
| Run the software on clinic hardware | Administrators | [[components/luxnix\|luxnix]] deploys [[components/lx-annotate\|lx-annotate]] and its services on NixOS hosts |

## Components by layer

The same components, grouped by the layers in `ecosystem.yml`, with the use
cases each one serves.

| Layer | Component | Serves |
|---|---|---|
| applications | [[components/lx-annotate\|lx-annotate]] | Import, review and annotation, report drafting |
| applications | [[components/lx-ai\|lx-ai]] | Model training and evaluation |
| platform | [[components/endoreg-db\|endoreg-db]] | Import, storage, anonymized streaming, report data |
| services | [[components/lx-anonymizer\|lx-anonymizer]] | Anonymization of video, reports and DICOM |
| services | [[components/lx-report-generator\|lx-report-generator]] | PDF report rendering |
| services | [[components/lx-report-parser\|lx-report-parser]] | Concept extraction from free text |
| services | [[components/lx-terminology-editor\|lx-terminology-editor]] | Terminology authoring |
| foundation | [[components/lx-data-models\|lx-data-models]] | Shared data model and terminology for every step |
| infrastructure | [[components/luxnix\|luxnix]] | Deployment on clinic hardware |
