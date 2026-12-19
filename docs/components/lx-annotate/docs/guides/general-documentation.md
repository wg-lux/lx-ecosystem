---
title: Explore LX-Annotate
component: lx-annotate
source: https://github.com/wg-lux/lx-annotate/blob/82eb0d6fc36b339cb9dc6f8792da8b855f054f85/docs/guides/general-documentation.md
generated: true
---

LX-Annotate supports clinical media review, annotation, and reporting.
You can help by explaining a workflow, improving a guide, reproducing a bug,
adding a test, or changing code. Choose a path that fits your interests.

## Choose a Reading Path

### Clinical Workflows

1. [[components/lx-annotate/docs/guides/anonymization-validation-correction-workflow|Review anonymization and request corrections]].
2. [[components/lx-annotate/docs/guides/segment-annotation-workflow|Review and validate video segments]].
3. [[components/lx-annotate/docs/guides/reporting-template-requirements-page|Document findings and create reports]].
4. [[components/lx-annotate/docs/guides/ai-training-data-export|Export annotations for AI training]].

Anonymization approval and segment validation are separate steps.
The workflow guides explain when each step is complete.

### Development

1. Follow the [[components/lx-annotate/docs/SETUP_GUIDE|local setup]].
2. Read the [[components/lx-annotate/docs/guides/core-concept-contract|architecture and API contract]].
3. Use [structure.yml](https://github.com/wg-lux/lx-annotate/blob/82eb0d6fc36b339cb9dc6f8792da8b855f054f85/structure.yml) to find the module you want to change.
4. Check the [[components/lx-annotate/docs/api/index|API reference]] and the module's tests.

`lx-annotate` connects the Django application and Vue interface.
`endoreg_db` owns shared clinical models, ingestion, and encrypted storage.
`lx_dtypes` owns knowledge-base and lookup schemas. Shared guidance covers
[dates and times](https://github.com/wg-lux/lx-data-models/blob/main/docs/guides/dates-and-times.md)
and [Pydantic models](https://github.com/wg-lux/lx-data-models/blob/main/docs/guides/pydantic-cheatsheet.md).
For more detail, see the [[components/lx-annotate/docs/guides/dtypes-findings-migration|findings migration plan]],
[[components/lx-annotate/docs/guides/core-concept-readiness-verdict|readiness review]], and
[[components/lx-annotate/docs/guides/core-concept-type-matrix|type matrix]].

### Operations

Choose a [[components/lx-annotate/docs/guides/deployment-strategy#headless-startup|headless startup path]].
For a container archive, follow the
[image workflow](https://github.com/wg-lux/lx-annotate/blob/main/container/README.md).
For systemd hosts, follow the [[components/lx-annotate/docs/guides/wheel-deployment|wheel deployment guide]] and
[[components/lx-annotate/docs/guides/asset-deployment|frontend asset guide]].
For transfers, see [[components/lx-annotate/docs/guides/hub-export-workflow|hub export]] and
[[components/lx-annotate/docs/guides/hub-storage-load-balancing|hub storage management]].

## Roadmap

The feature YAML files hold requirements, assessments, and verification evidence.
Use them to choose work and check what remains open. The sequence below is a
contribution guide; release dates depend on verification and maintainer review.

| Focus | Next work | Requirements and evidence |
| --- | --- | --- |
| Reliable clinical workflows | Verify draft recovery and template identity. Review video workflow states and annotation gates. | [Reporting](https://github.com/wg-lux/lx-annotate/blob/82eb0d6fc36b339cb9dc6f8792da8b855f054f85/feature-tracking/ReportingClinicalReadiness.yml), [video lifecycle](https://github.com/wg-lux/lx-annotate/blob/82eb0d6fc36b339cb9dc6f8792da8b855f054f85/feature-tracking/VideoLifecycleFrontendReadiness.yml) |
| Consistent API contracts | Check request paths, payloads, and response handling across the UI and backend. Add regressions for mismatches. | [API contracts](https://github.com/wg-lux/lx-annotate/blob/82eb0d6fc36b339cb9dc6f8792da8b855f054f85/feature-tracking/FrontendBackendApiContracts.yml) |
| Application acceptance | Complete accessibility reviews, performance budgets, privacy-safe monitoring, and operator walkthroughs. | [Application readiness](https://github.com/wg-lux/lx-annotate/blob/82eb0d6fc36b339cb9dc6f8792da8b855f054f85/feature-tracking/ProfessionalApplicationReadiness.yml) |

### Make a First Contribution

1. Choose a workflow or an open criterion in the linked YAML files.
2. Describe the problem and expected result in an issue or pull request.
   For bugs, include reproduction steps using synthetic data.
3. Read the relevant code, contracts, and tests. Keep the change focused.
4. Run the relevant checks and `python scripts/lint_structure.py`.
   Report results and remaining gaps.

For documentation changes, use English, short sentences, and descriptive links.
Explain the next action. Keep security and clinical requirements precise.
Keep patient data and secrets out of issues, examples, and test evidence.

See the [tracking guide](https://github.com/wg-lux/lx-annotate/blob/main/feature-tracking/README.md) for assessment commands
and the [[components/lx-annotate/docs/agent_context|agent context guide]] for manifest maintenance.
Release approval requires verified evidence for every required criterion.

## Try the Reporting Workflow

1. Open `/reporting` in your local instance.
2. Create or open a case.
3. Select a template and requirement sets.
4. Record findings and classifications.
5. Review the report and finalize its artifacts.

If templates are missing, check the selected module and examination type.
If requirement sets are empty, check the `patient_examination_id` and active
lookup token. The [[components/lx-annotate/docs/guides/reporting-template-requirements-page|reporting guide]]
explains each step.

## Build the Documentation

From the repository root, run:

```bash
uv run --extra docs make -C docs html
```

Open `docs/_build/html/index.html` to review the generated pages.
To include them in the frontend, copy the build output:

```bash
mkdir -p static/docs
rsync -a --delete docs/_build/html/ static/docs/
mkdir -p staticfiles/docs
rsync -a --delete docs/_build/html/ staticfiles/docs/
```
