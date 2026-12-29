---
title: "Architecture"
---

## Layers

Components are arranged in layers. A component may depend only on components in
its own or a lower layer; `lx-eco check` enforces this from `ecosystem.yml`.

| Layer | Role | Components |
|---|---|---|
| foundation | Shared data contracts | lx-data-models |
| services | Reusable building blocks | lx-anonymizer, lx-report-generator, lx-report-parser, lx-terminology-editor |
| platform | Core data layer and API | endoreg-db |
| applications | What end users run | lx-ai, lx-annotate |
| infrastructure | Deployment | luxnix |

The [[components/index|component overview]] shows the dependency graph
generated from `ecosystem.yml`. The [[use-cases|use-case map]] shows which components
carry each step of the clinical workflow.

## Principles

- **One data model.** `lx-data-models` (`lx-dtypes`) defines the clinical
  concepts and terminologies. Every other component imports them rather than
  defining its own.
- **Independent releases, pinned together.** Components release on their own
  schedule (see BRANCHING.md). Consumers pin published versions, never branches.
  The hub records which releases work together.
- **Privacy by design.** Sensitive data is de-identified by `lx-anonymizer`
  before it leaves the clinical environment.
- **Reproducible environments.** Nix/devenv for development and luxnix for
  deployment.

## Open questions

- `endoreg-db` depends on the `lx-ai-core` package, whose repository is not part
  of `ecosystem.yml` yet. Clarify where it is developed and add it.
- The pinned `lx-report-parser` records `lx-data-models` as a git submodule
  without a `.gitmodules` entry, so recursive clones of the hub fail.
  [lx-report-parser#2](https://github.com/wg-lux/lx-report-parser/pull/2) adds
  the entry; move the pin once it is merged.
- `lx-ai` is pinned to an untagged `prototype` commit, because its latest tag
  (`v0.1.4`) has the same defect. Pin the next release tag once it exists.
