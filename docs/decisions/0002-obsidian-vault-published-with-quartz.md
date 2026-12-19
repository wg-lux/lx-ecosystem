---
title: "0002 Documentation as an Obsidian vault, published with Quartz"
status: accepted
date: 2026-12-19
deciders: []
tags:
  - decision
supersedes: MkDocs Material (initial skeleton)
---

## Context

The team already works in Obsidian. The initial skeleton used MkDocs Material,
which reaches end of life on 2027-05-05 and does not understand Obsidian syntax
(wikilinks, embeds, callouts, Bases).

## Decision

`docs/` is an Obsidian vault. Shared settings (link format, core plugins,
Templater configuration) are committed in `docs/.obsidian/`; personal workspace
state is not. The vault is published to GitHub Pages with Quartz 5 through the
official `quartz-community/action`, pinned to a Quartz release. Quartz renders
wikilinks, embeds, callouts, Bases, Canvas, backlinks and the graph view.

Internal team notes (meetings, planning, infrastructure) go into a separate
**private vault**, because this repository is public.

## Alternatives considered

| Option | Pros | Cons |
|---|---|---|
| Keep MkDocs | no migration now | end of life 2027-05; no wikilinks, embeds or Bases |
| Zensical | MkDocs successor | early (0.1.x), not Obsidian-oriented |
| Obsidian Publish | native | paid, outside the repository and CI |

## Consequences

- Pages use a `title` property instead of an H1, and `[[wikilinks]]`.
- `lx-eco check` fails CI on broken links and missing required properties.
- Dynamic Bases views also render on the site; Dataview queries would not, so
  the vault uses Bases.
