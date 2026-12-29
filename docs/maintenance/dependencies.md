---
title: "Dependencies"
---

## Dependabot policy

`lx-eco dependabot` generates each component's `.github/dependabot.yml` from the
files it finds: `uv.lock` → uv, `Cargo.lock` → cargo, `package-lock.json` → npm,
`Dockerfile` → docker, workflows → github-actions, `.gitmodules` → gitsubmodule.
Vendored folders (`node_modules`, `target`, ...) and nested submodules are skipped.
A `.gitmodules` entry counts only while the repository still has its gitlink; a
leftover entry whose gitlink was removed makes Dependabot fail with "not found",
so remove it from `.gitmodules` instead.

All generated configurations share one policy:

| Setting | Value | Why |
|---|---|---|
| target branch | `prototype` | BRANCHING.md; fixes reach `main` through the daily promotion |
| dependencies | direct and indirect (`allow: dependency-type: all`) for uv, cargo, npm | most advisories hit indirect dependencies; these updates replace Dependabot security updates |
| schedule | weekly, Monday 05:00 Europe/Berlin | one predictable review slot |
| cooldown | 7 days | do not adopt a release in its first week (supply-chain attacks are usually caught by then); this also delays security fixes by up to a week |
| groups | minor + patch together, majors separately; all actions together | fewer PRs, majors get attention |
| PR limit | 5 per ecosystem | |
| labels | `dependencies` | project board filtering |

### Holding a dependency back

When another component decides a version, Dependabot would propose an update that
can only fail. List such a package under `dependabot_hold` of the component in
`ecosystem.yml`, with its ecosystem and a reason, then run
`lx-eco dependabot --write <name>`. The generated file gets an `ignore` entry with
the reason as a comment. A held package gets no version updates at all, including
fixes, so bump it by hand together with the component that decides its version.

Currently held: `torchaudio` in lx-annotate, which must equal the torch release
that endoreg-db pins.

### Why security updates are off

GitHub opens Dependabot *security* updates against the default branch and
ignores `target-branch`. Merging them would put commits on `main` that
`prototype` lacks and stop the fast-forward promotion. Dependabot alerts stay
on; `lx-eco settings --apply` turns security updates off, and the weekly
version updates above carry the fixes through `prototype`. For an urgent
advisory, bump the package on `prototype` by hand, or use a `hotfix/*` branch
as described in BRANCHING.md.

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
