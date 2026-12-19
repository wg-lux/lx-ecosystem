---
title: lx-data-models
description: Typed clinical data models, terminology knowledge bases and interoperability contracts (FHIR) shared by every other component.
tags:
- component
- layer/foundation
layer: foundation
package: lx-dtypes
languages:
- python
- rust
depends_on: []
used_by:
- '[[components/lx-anonymizer|lx-anonymizer]]'
- '[[components/lx-report-parser|lx-report-parser]]'
- '[[components/lx-terminology-editor|lx-terminology-editor]]'
- '[[components/endoreg-db|endoreg-db]]'
- '[[components/lx-ai|lx-ai]]'
- '[[components/lx-annotate|lx-annotate]]'
docs_pages: 38
repository: https://github.com/wg-lux/lx-data-models
hub_pin: v0.9.4
generated: true
---

> [!info] Generated page
> Built by `lx-eco docs` from `ecosystem.yml` and the README of [wg-lux/lx-data-models](https://github.com/wg-lux/lx-data-models) at the hub pin (v0.9.4). Edit those sources, not this page.

Typed clinical data models, terminology knowledge bases and interoperability contracts (FHIR) shared by every other component.

- **Depends on:** none
- **Used by:** [[components/lx-anonymizer|lx-anonymizer]] · [[components/lx-report-parser|lx-report-parser]] · [[components/lx-terminology-editor|lx-terminology-editor]] · [[components/endoreg-db|endoreg-db]] · [[components/lx-ai|lx-ai]] · [[components/lx-annotate|lx-annotate]]
- **Issues:** [lx-data-models/issues](https://github.com/wg-lux/lx-data-models/issues)

## lx-data-models

[![PyPI](https://img.shields.io/pypi/v/lx-dtypes.svg)](https://pypi.org/project/lx-dtypes/)
[![Python](https://img.shields.io/pypi/pyversions/lx-dtypes.svg)](https://pypi.org/project/lx-dtypes/)
[![CI](https://github.com/wg-lux/lx-data-models/actions/workflows/ci.yml/badge.svg)](https://github.com/wg-lux/lx-data-models/actions/workflows/ci.yml)
[![Documentation](https://github.com/wg-lux/lx-data-models/actions/workflows/docs.yml/badge.svg)](https://github.com/wg-lux/lx-data-models/actions/workflows/docs.yml)
[![codecov](https://codecov.io/github/wg-lux/lx-data-models/graph/badge.svg?token=132HVE8KSF)](https://codecov.io/github/wg-lux/lx-data-models)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](https://github.com/wg-lux/lx-data-models/blob/main/LICENSE)

`lx-dtypes` provides typed models for clinical research data. It checks data
against study rules and versioned medical terminology. Applications can collect
validation findings during data capture and validate records before storage or
exchange. The package also supports FHIR conversion and Django integration.

> [!IMPORTANT]
> This project is research software. It is not a medical device and must not be
> used as the sole basis for clinical decisions.

### Highlights

- Reusable models for terminology, patient records, reports, and host integration.
- Shared model policies and an explicit contract/evaluation boundary.
- Versioned YAML knowledge bases with deterministic loading.
- Report-template checks for structure, coverage, and captured data.
- FHIR clinical data and terminology conversion.
- Type, test, and documentation checks in CI.

The package is in **alpha**. We aim to keep public imports stable. Releases
before `1.0` may include documented breaking changes.

### Installation

Use CPython 3.12. If you're working on the repository, start with the
[development setup](https://github.com/wg-lux/lx-data-models/blob/main/CONTRIBUTING.md#getting-started). To try the published
package on Linux or macOS, create a virtual environment in a new directory.

Check the [PyPI files](https://pypi.org/project/lx-dtypes/#files) for a wheel
that matches your platform. For example, [0.9.3](https://pypi.org/project/lx-dtypes/0.9.3/#files)
has a manylinux x86-64 wheel and a source archive. When pip builds from source,
install Rust, Cargo and a C linker first.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install lx-dtypes
```

### Quick start

Create a local package of definitions from a working example:

```sh
lx-dtypes-package init my_terminology
## Edit my_terminology/data/records.yml in a text editor.
lx-dtypes-package check my_terminology
```

The check prints the package name and version followed by
`passed package validation.` To create a study preset with an example centre,
validate it and export a ZIP, run these commands in the same directory.

```sh
lx-dtypes-package init my_study --kind study
lx-dtypes-package check my_study --shipped
lx-dtypes-package export my_study my_study.zip --bundle-shipped
```

`--shipped` resolves dependencies from the installed catalog.
`--bundle-shipped` includes the required releases in the ZIP. See the
[first-package guide](https://github.com/wg-lux/lx-data-models/blob/main/docs/guides/dtypes-package-structure.md#start-here-your-first-study-package)
for editing and registration.

#### Validate a study setup in Python

Validate a study setup without raising for invalid input. A study setup is a
standalone YAML document that defines the datasets and cohorts of one research
project; see
[Dataset and live-cohort setup templates](https://github.com/wg-lux/lx-data-models/blob/main/docs/guides/knowledge-base-authoring.md#dataset-and-live-cohort-setup-templates).

```python
from lx_dtypes.models.contracts.study_setup import StudySetupDefinition
from lx_dtypes.evaluation import validate_contract

result = validate_contract(
    StudySetupDefinition, {"schema_version": "1.0"}, language="en"
)
for issue in result.report.issues:
    print(issue.code, issue.path, issue.message)
## contract.missing ('definition_id',) A required field is missing.
## contract.missing ('definition_version',) A required field is missing.

## result.value contains the typed model only when the contract is valid.
```

Validation messages are German by default; pass `language="en"` for English.
Issue codes and paths do not depend on the language. See
[message language](https://github.com/wg-lux/lx-data-models/blob/main/docs/guides/cross-layer-validation.md#advisory-validation-during-data-capture).

For ledger data, `assess_examination(knowledge_base, payload,
template_name="...")` checks terminology provenance and applies the selected
template's study rules. Findings are advisory; the host decides when to require
correction. See the [cross-layer validation guide](https://github.com/wg-lux/lx-data-models/blob/main/docs/guides/cross-layer-validation.md)
for error codes, evaluation status, and strict persistence boundaries.

#### Load a shipped knowledge base

```python
from lx_dtypes import load_knowledge_base

knowledge_base = load_knowledge_base("report_template_examples")

print(knowledge_base.config.knowledge_base_identity)
print(sorted(knowledge_base.report_template))
```

#### Optional host deployment

Registry-backed deployments require an exact module version. The
[knowledge-base authoring guide](https://github.com/wg-lux/lx-data-models/blob/main/docs/guides/knowledge-base-authoring.md)
explains versioning and deployment.

Provision the packaged catalog before starting a registry-backed host:

```bash
export LX_DTYPES_KB_REGISTRY=/var/lib/my-host/terminology/registry.json
lx-dtypes-kb-registry bootstrap
```

The command exits nonzero if the registry is invalid or a packaged identity
cannot load. Hosts must treat that failure as a startup blocker.

### Documentation

Follow the [reader roadmap](https://github.com/wg-lux/lx-data-models/blob/main/docs/index.md#reader-roadmap) from the model overview
to a working example, then choose terminology, reporting, or application
integration. You can start with the topic that fits your work.

From a [development checkout](https://github.com/wg-lux/lx-data-models/blob/main/CONTRIBUTING.md#documentation-workflow) with
the documentation dependencies installed, build the local site with
`uv run make -C docs html` and open `docs/_build/html/index.html`.

### Development

Questions, documentation fixes, synthetic examples, and code changes are useful
ways to contribute. Start with [CONTRIBUTING.md](https://github.com/wg-lux/lx-data-models/blob/main/CONTRIBUTING.md) for setup,
checks, and pull requests. See [CHANGELOG.md](https://github.com/wg-lux/lx-data-models/blob/main/CHANGELOG.md) for release notes
and [SECURITY.md](https://github.com/wg-lux/lx-data-models/blob/main/SECURITY.md) for vulnerability reporting. Maintainers can
follow the [release checklist](https://github.com/wg-lux/lx-data-models/blob/main/CONTRIBUTING.md#release-checklist) to run the
[publish workflow](https://github.com/wg-lux/lx-data-models/blob/main/.github/workflows/publish.yml).

For scoped repository navigation, start at [structure.yml](https://github.com/wg-lux/lx-data-models/blob/main/structure.yml) and
follow the [agent context guide](https://github.com/wg-lux/lx-data-models/blob/main/docs/agent_context.md).

### License and citation

Distributed under the [MIT License](https://github.com/wg-lux/lx-data-models/blob/main/LICENSE). If you use `lx-dtypes` in
published work, cite the project using [CITATION.cff](https://github.com/wg-lux/lx-data-models/blob/main/CITATION.cff).

## Documentation

38 pages imported from `docs/` of lx-data-models at the hub pin.

- [[components/lx-data-models/docs/index|lx-dtypes Documentation]]
- [[components/lx-data-models/docs/medication_plan_specification_summary|Bundeseinheitlicher Medikationsplan (BMP) — Technical Specification Summary]]
- [[components/lx-data-models/docs/dependencies|Distribution dependencies]]
- [[components/lx-data-models/docs/agent_context|Hierarchical agent context]]
- **api/**
  - [[components/lx-data-models/docs/api/index|API Reference]]
- **german-medication-plan/**
  - [[components/lx-data-models/docs/german-medication-plan/LICENSE|LICENSE]]
- **guides/**
  - [[components/lx-data-models/docs/guides/report-concept-coverage|Authoritative Finding and Concept Coverage]]
  - [[components/lx-data-models/docs/guides/report-template-authoring|Build a study report template]]
  - [[components/lx-data-models/docs/guides/fhir-clinical-testing|Clinical FHIR testing]]
  - [[components/lx-data-models/docs/guides/coloreg-resection-study|ColoReg Resection Comparison: Capture and Analysis]]
  - [[components/lx-data-models/docs/guides/concept-relationships|Concept Relationships]]
  - [[components/lx-data-models/docs/guides/study-inference|Configured study inference]]
  - [[components/lx-data-models/docs/guides/cross-layer-validation|Cross-Layer Validation Contract]]
  - [[components/lx-data-models/docs/guides/terminology-releases|Data package releases]]
  - [[components/lx-data-models/docs/guides/data-model-concept-map|Data-model concept map]]
  - [[components/lx-data-models/docs/guides/dates-and-times|Dates and Times]]
  - [[components/lx-data-models/docs/guides/django-host-integration|Django Host Integration Contract]]
  - [[components/lx-data-models/docs/guides/electrosurgical-video-alignment|Electrosurgical measurements, video alignment, and curve comparison]]
  - [[components/lx-data-models/docs/guides/fhir-lxdm-mapping-diagrams|FHIR resource graphs → LXDM clinical reporting elements]]
  - [[components/lx-data-models/docs/guides/report-template-findings-validator-migration|Findings Validator Operator Migration]]
  - [[components/lx-data-models/docs/guides/kb-yaml-linting|KB YAML Linting]]
  - [[components/lx-data-models/docs/guides/knowledge-base-authoring|Knowledge-Base Authoring]]
  - [[components/lx-data-models/docs/guides/knowledge-base-contract-migration|Knowledge-Base Contract Migration]]
  - [[components/lx-data-models/docs/guides/knowledge-base-graph-api|Knowledge-Base Graph API]]
  - [[components/lx-data-models/docs/guides/package_boundary|Package Boundary Guide]]
  - [[components/lx-data-models/docs/guides/package-kinds|Package kinds and package channels]]
  - [[components/lx-data-models/docs/guides/pydantic-cheatsheet|Pydantic V2 Cheat Sheet]]
  - [[components/lx-data-models/docs/guides/record-data-formats|Record import and export formats]]
  - [[components/lx-data-models/docs/guides/report-template-graph-validation|Report Template Graph Validation]]
  - [[components/lx-data-models/docs/guides/report-template-infrastructure|Report Template Infrastructure]]
  - [[components/lx-data-models/docs/guides/runtime-output-vs-canonical-ddict|Runtime Output vs Canonical `ddict`]]
  - [[components/lx-data-models/docs/guides/standardized-csv-export|Standardized CSV exports]]
  - [[components/lx-data-models/docs/guides/dtypes-package-structure|Structure of a valid lx-dtypes package]]
  - [[components/lx-data-models/docs/guides/study-metadata|Study documents and shared study metadata]]
  - [[components/lx-data-models/docs/guides/terminology|Terminology configuration and usage]]
  - [[components/lx-data-models/docs/guides/typing_conventions|Typing Conventions]]
  - [[components/lx-data-models/docs/guides/epa-fhir-compatibility|ePA FHIR compatibility]]
  - **fixtures/**
    - **report-template-chaos/**
      - [[components/lx-data-models/docs/guides/fixtures/report-template-chaos/README|Report Template Chaos Fixture]]
