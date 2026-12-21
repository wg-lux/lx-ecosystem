---
title: "0005 Documentation governance lives in the hub"
status: accepted
date: 2026-12-20
deciders: [Maddonix]
tags:
  - decision
---

## Context

Two systems governed documentation. endoreg-db had a policy file
(`quality/documentation_governance.yml`), a checker script, a page and a
feature tracker entry (`Documentation.yml`) covering four repositories. The hub
had the [[component-docs\|component docs conventions]] and the guide backlog
(issue #5) covering all components. The two overlapped, used different terms,
and the endoreg-db checker relied on local checkout paths of the other
repositories, so it only ran on a maintainer's workstation.

## Decision

The hub is the single home. [[documentation-governance\|Documentation
governance]] holds the rules and the canonical-topic registry for all
components, and the shared [[quality\|Docs check workflow]] enforces what can be
checked automatically. endoreg-db removes its policy file, checker, page and
pre-commit hook, and retires its `Documentation` feature.

## Consequences

- One place to look, for every component, including those endoreg-db's policy
  did not cover (luxnix, lx-report-generator, lx-terminology-editor, lx-ai,
  lx-report-parser).
- The per-file inventory (owner, lifecycle, visibility for every page) is
  dropped. The registry covers only shared topics; review state is tracked in
  pull requests and issues.
- The canonical-topic registry is a table, not yet checked by CI. A later change
  can move it into a data file checked by `docs_check.py`.
