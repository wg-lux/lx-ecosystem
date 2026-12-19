---
title: "Decisions"
---

Architecture decision records (ADRs) for the ecosystem as a whole. Decisions
that only affect one component belong in that component's repository.

Create a new note in this folder: Templater fills in the
decision template (`templates/decision.md`) automatically. Name it
`NNNN-short-title`, with the next free number.

[[decision-log.base|The decision log]] lists them by status and date.

| Status | Meaning |
|---|---|
| `proposed` | Open for discussion: comment on the pull request |
| `accepted` | In force |
| `rejected` | Considered and not adopted; kept for the record |
| `deprecated` | No longer relevant |
| `superseded` | Replaced; `superseded_by` links the successor |
