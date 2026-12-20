---
title: "Recurring tasks"
---

Automation produces the work; people review it. Every task names who does it
and where the input comes from.

## Automated

| When | What | Where |
|---|---|---|
| every PR | CI, dependency review, secret scan, workflow lint | component PR checks |
| Monday 04:17 UTC | security workflow on default branches (new advisories) | each component |
| Monday 05:00 Berlin | Dependabot updates incl. vulnerability fixes (cooldown 7 days) | PRs against `prototype` |
| Monday 05:30 UTC | ecosystem health report | `ecosystem-health` issue in the hub |
| weekdays 06:45 Berlin | project board sync on the LuxNix controller: add open issues, prefill empty fields | [[project-board\|project board]] |
| 1st of month | flake.lock / devenv.lock update PR | hub, and components that adopt the workflow |
| continuous | Dependabot alerts, secret push protection | default branches |

## For maintainers

| Cadence | Task | Input | Time |
|---|---|---|---|
| weekly (Mon) | Work through the health issue: alerts, failing workflows, stale PRs | `ecosystem-health` issue | 30 min |
| weekly (Mon) | Review and merge Dependabot PRs into `prototype` | PR list filtered by `dependencies` | 30 min |
| weekly (Mon) | Triage new issues and plan the week; transfer code issues to components | [[project-board\|project board]], *Triage* and *This week* views | 20 min |
| monthly | Ecosystem release if pins changed ([[releases\|checklist]]) | `lx-eco status` | 1 h |
| monthly | Merge lockfile-maintenance PRs after CI | PRs | 15 min |
| quarterly | Review standards (`standards/`), reusable workflows and action versions; roll out drift | `lx-eco standards` | 2 h |
| quarterly | Review org members, outside collaborators, tokens, deploy keys, GitHub Apps | org settings | 30 min |
| quarterly | Repository triage: archive unused repos, update `candidates` in `ecosystem.yml`, Graphify membership | org repo list | 30 min |
| yearly | License and citation review; update CITATION.cff authors | | 1 h |
| per workshop | Pin a hub release, dry-run the material, collect feedback via the issue form | [[workshops/index\|Workshops]] | |

## Reminders

The health issue is regenerated every Monday, so the unchecked items in it are
the to-do list. For calendar reminders of the monthly and quarterly tasks,
create recurring issues (e.g. a scheduled workflow or GitHub Project iteration
fields), or use a scheduled agent that opens them.
