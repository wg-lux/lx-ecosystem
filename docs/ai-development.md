---
title: "AI-assisted development"
---

The hub is designed so that an AI coding agent (Claude Code, Codex, ...) gets the
whole ecosystem from one checkout, plus structural knowledge from a code graph.

## Two complementary views

| | Hub checkout (`components/`) | Graphify workspace |
|---|---|---|
| What | Files of every component at the pinned release | Symbol/call/dependency graph across all components |
| Freshness | Hub pin (a release) | Latest indexed commit of each repository's default branch |
| Good for | Reading and editing files, running tests | "Where is X defined", "who calls Y across repos", change impact |
| Needs | `git submodule update --init` | Nothing locally; Graphify MCP connection |

Agents read `AGENTS.md` (Claude Code via `CLAUDE.md`), which maps the hub,
explains when to use which view, and states the rules (for example, never commit
component changes through the hub).

## Graphify: one workspace, not one hub graph

The hub contains its components only as submodule pointers. A graph built from
the hub repository alone would contain the documentation and tooling, but not
the component code. The existing **Base Ecosystem** workspace is the right
structure: each repository is indexed and re-indexed on push independently, and
the workspace merges them into one graph with cross-repository links.

Keep the workspace membership equal to `ecosystem.yml`, plus the hub itself so
that documentation, standards and planning are searchable next to the code:

| Action | Repositories |
|---|---|
| keep | lx-data-models, lx-anonymizer, lx-report-generator, lx-terminology-editor, endoreg-db, lx-ai, lx-annotate, luxnix |
| add | lx-report-parser, lx-ecosystem |
| remove (superseded) | agl-anonymizer, agl-monitor, agl-monitor-flake, agl-rule-engine |
| decide | lx-file-server (see `candidates` in `ecosystem.yml`) |

Membership is managed in the Graphify web app under *Repositories*.

## Suggested workflow for a cross-component change

1. Ask the graph: `query_graph` / `graphify_impact` for the symbols involved,
   across the workspace.
2. Check the impacted components out:
   `git submodule update --init components/<a> components/<b>`.
3. Make the change in the lowest layer first, release it, then update consumers
   (BRANCHING.md: release dependencies before the packages that use them).
4. Record durable decisions as Graphify memory (`remember`) or in the docs, so
   that the next agent session starts with them.
