---
title: "Documentation governance"
---

The hub is the single home for documentation rules across all components
([[0005-documentation-governance-in-hub\|ADR 0005]]). Each component keeps its
own pages next to its code ([[component-docs\|Component documentation]]); this
page says which page is the source for a shared topic, what every component
provides, and how pages are reviewed and retired.

## Entry points

Every component provides:

| File | Role |
|---|---|
| `README.md` | What the component is, install, quick start, link to `docs/` |
| `AGENTS.md` | Contribution and safety rules, required reading and checks; `CLAUDE.md` contains only `@AGENTS.md` |
| `docs/` | Guides, reference and runbooks, checked by the shared [[quality\|Docs check workflow]] |
| `BRANCHING.md` | Copy of `standards/BRANCHING.md`, rolled out by `lx-eco standards --write` |

## Writing rules

- Write in English. Keep exact commands, identifiers, clinical terms and quoted
  values as they are.
- Use these words for the state of a feature, and only these:
  - **Implemented**: the behaviour is in the repository.
  - **Verified**: a feature tracker records reproducible evidence and an assessor.
  - **Deployed**: an operator confirmed the behaviour in a named environment.
- Put readiness and progress in the component's feature tracker, not in pages.
  Pages explain how to use and operate the software and link to the tracker.
- Keep host-specific details out ([[0004-host-details-in-private-vault\|ADR 0004]]).
- Keep pages focused: the Docs check warns above 2,500 words. Split a long page
  by task, or move reference material to its own page.

## Canonical topics

When a topic spans components, one page is the source. The other pages describe
only their component's part and link to the source instead of repeating it.
Change the source first, then the related pages, ideally in the same week.

| Topic | Source | Related pages |
|---|---|---|
| Assisted reporting workflow and requirement sets | lx-annotate [reporting-template-requirements-page.md](https://github.com/wg-lux/lx-annotate/blob/prototype/docs/guides/reporting-template-requirements-page.md) | |
| Date and time conventions | lx-data-models [dates-and-times.md](https://github.com/wg-lux/lx-data-models/blob/prototype/docs/guides/dates-and-times.md) | |
| Pydantic patterns | lx-data-models [pydantic-cheatsheet.md](https://github.com/wg-lux/lx-data-models/blob/prototype/docs/guides/pydantic-cheatsheet.md) | |
| Video import concurrency | endoreg-db [video_import_concurrency_contract.md](https://github.com/wg-lux/endoreg-db/blob/prototype/docs/video_import_concurrency_contract.md) | lx-anonymizer [VIDEO_IMPORT_CONCURRENCY_CONTRACT.md](https://github.com/wg-lux/lx-anonymizer/blob/prototype/docs/VIDEO_IMPORT_CONCURRENCY_CONTRACT.md) |
| Knowledge-base package kinds | lx-data-models [package-kinds.md](https://github.com/wg-lux/lx-data-models/blob/prototype/docs/guides/package-kinds.md) | endoreg-db [package_kinds_host_guide.md](https://github.com/wg-lux/endoreg-db/blob/prototype/docs/package_kinds_host_guide.md), lx-annotate [package-kinds.md](https://github.com/wg-lux/lx-annotate/blob/prototype/docs/guides/package-kinds.md) |
| Secret rotation | luxnix [secret-rotation.md](https://github.com/wg-lux/luxnix/blob/prototype/docs/secret-rotation.md) | endoreg-db [secret_rotation.md](https://github.com/wg-lux/endoreg-db/blob/prototype/docs/secret_rotation.md), lx-annotate [secret-rotation.md](https://github.com/wg-lux/lx-annotate/blob/prototype/docs/guides/secret-rotation.md) |
| Deploying lx-annotate | lx-annotate [wheel-deployment.md](https://github.com/wg-lux/lx-annotate/blob/prototype/docs/guides/wheel-deployment.md) | lx-annotate [deployment-strategy.md](https://github.com/wg-lux/lx-annotate/blob/prototype/docs/guides/deployment-strategy.md), luxnix [deployment-guide.md](https://github.com/wg-lux/luxnix/blob/prototype/docs/deployment-guide.md) |
| Security and privacy threat model | lx-annotate [lx-annotate-threat-model.md](https://github.com/wg-lux/lx-annotate/blob/prototype/docs/lx-annotate-threat-model.md) | endoreg-db [endoreg-db-threat-model.md](https://github.com/wg-lux/endoreg-db/blob/prototype/docs/endoreg-db-threat-model.md), [patient_matching_threat_model.md](https://github.com/wg-lux/endoreg-db/blob/prototype/docs/patient_matching_threat_model.md) |

The first four topics come from the former endoreg-db policy
(`quality/documentation_governance.yml`). The last four were found duplicated
in the documentation review of 2026-12-20; their related
pages still repeat parts of the source and need trimming.

To add a topic, open a pull request against this table. Name the source page
and its component; the component's maintainers own the source page.

## Reviewing and retiring pages

When you review a page, choose one: keep, improve, merge into another page,
replace, move to the private vault, or delete. Before you remove or move a
page, update the pages that link to it and name its successor in the pull
request. Move plans and progress notes into the feature tracker or an issue;
keep architecture, operating guidance and audit evidence in the docs.

The Docs check finds broken links, so a removal that leaves a dangling link
fails the pull request.
