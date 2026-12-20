---
title: "Quality management"
---

Quality management for the ecosystem rests on four mechanisms, each defined once
in the hub and applied to every component:

| Mechanism | Defined in | Details |
|---|---|---|
| Shared standards (branching, security policy, workflow callers, Dependabot config) | `standards/`, `scripts/lx_eco.py` | [[quality\|Quality and CI]] |
| Reusable CI and security workflows | `.github/workflows/reusable-*.yml` | [[quality\|Quality and CI]], [[security\|Security]] |
| Daily promotion of `prototype` to `main` (no releases) | `reusable-promote.yml`, `standards/workflows/promote.yml` | [[promotion\|Daily promotion to main]] |
| Automated dependency updates | generated `dependabot.yml`, lockfile maintenance | [[maintenance/dependencies\|Dependencies]] |
| Ecosystem project board (planning across repositories) | `project.yml`, `lx-eco project` | [[project-board\|Ecosystem project board]] |
| Weekly health report | `health.yml`, `lx-eco report` | [[recurring-tasks\|Recurring tasks]] |
| Component documentation in the vault | `lx-eco docs`, `docs-refresh.yml` | [[component-docs\|Component documentation]] |
| Documentation rules and canonical topics | this vault, `reusable-docs.yml` | [[documentation-governance\|Documentation governance]] |

Ecosystem releases bind it together: a release is only cut when every pin is a
tagged component release and the health report shows no critical or high
alerts. See [[releases|Releases]].

## Current state (2026-12-19)

The first run of the tooling found:

- No component has `security.yml` yet, and only lx-data-models has a
  `SECURITY.md`.
- `BRANCHING.md` is identical in five components. luxnix has a diverged copy;
  lx-ai, lx-annotate and lx-report-parser have none.
- lx-anonymizer, lx-ai and lx-annotate have commits on `main` after their
  latest release tag, which BRANCHING.md does not allow.
- lx-report-generator, lx-report-parser and lx-terminology-editor have no
  license.
- Organization defaults: Dependabot alerts and secret scanning are off for new
  repositories, and 2FA is not required.
