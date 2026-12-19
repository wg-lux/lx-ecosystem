---
title: "Dependencies"
---

## Dependabot policy

`lx-eco dependabot` generates each component's `.github/dependabot.yml` from the
files it finds: `uv.lock` → uv, `Cargo.lock` → cargo, `package-lock.json` → npm,
`Dockerfile` → docker, workflows → github-actions, `.gitmodules` → gitsubmodule.
Vendored folders (`node_modules`, `target`, ...) and nested submodules are skipped.

All generated configurations share one policy:

| Setting | Value | Why |
|---|---|---|
| target branch | `prototype` | BRANCHING.md; security updates still go to the default branch |
| schedule | weekly, Monday 05:00 Europe/Berlin | one predictable review slot |
| cooldown | 7 days | do not adopt a release in its first week (supply-chain attacks are usually caught by then); security updates are not delayed |
| groups | minor + patch together, majors separately; all actions together | fewer PRs, majors get attention |
| PR limit | 5 per ecosystem | |
| labels | `dependencies` | project board filtering |

Components with a hand-written configuration (currently lx-data-models,
lx-report-generator, endoreg-db, luxnix) are only reported as different. Review
the diff (`lx-eco dependabot --diff <name>`) before replacing them.

## What Dependabot does not cover

| Lockfile | Mechanism |
|---|---|
| `flake.lock`, `devenv.lock` | `reusable-lockfile-maintenance.yml`, monthly PR |
| hub submodule pins | Dependabot `gitsubmodule` in the hub (tracks each component's `main`) |

## Hub pins

Submodules track `main`, which by BRANCHING.md holds only released code, so
Dependabot's submodule PRs propose new releases. When a component has commits on
`main` after its latest tag, the PR proposes an untagged commit. `lx-eco status`
marks this as `untagged pin`, and the release checklist rejects it.

## Checking by hand

```bash
lx-eco status                     # hub pins vs latest releases
lx-eco outdated endoreg-db        # outdated direct dependencies in a checkout
```
