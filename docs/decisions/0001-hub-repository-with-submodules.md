---
title: "0001 Hub repository with pinned submodules"
status: accepted
date: 2026-12-19
deciders: []
tags:
  - decision
---

## Context

The ecosystem consists of independently released repositories. Users need one
entry point, workshops and publications need a reproducible set of versions,
and developers and AI agents need access to the whole codebase.

## Decision

`wg-lux/lx-ecosystem` is the hub. Components are git submodules under
`components/`, tracking `main` and pinned to release tags. `ecosystem.yml` is
the single source of truth; a hub release (`vYYYY.MM.N`) is a tested
combination of component releases.

For AI-assisted development, the multi-repository **Graphify workspace** is
used rather than a graph of the hub repository: submodules are commit pointers,
so a hub graph would not contain component code. The hub is added to the
workspace for its documentation and standards.

## Alternatives considered

| Option | Pros | Cons |
|---|---|---|
| Monorepo | atomic cross-component changes | breaks per-package releases and history; very large |
| Hub with links only | trivial | no reproducible version set, no single checkout |
| Single Graphify graph of the hub | one graph | contains no component code |

## Consequences

- Pin updates come from Dependabot (`gitsubmodule`) and must point to tags; see
  [[releases]].
- Components must keep `main` release-only, as BRANCHING.md requires.
- Hub CI checks out components non-recursively, so one component's nested
  submodule problems cannot break the hub.
