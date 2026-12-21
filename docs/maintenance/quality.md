---
title: "Quality and CI"
---

## Reusable workflows

The hub publishes reusable workflows. Components call them with a few lines, so
improvements made in the hub reach every component on its next run.

| Workflow | Use for | Main steps |
|---|---|---|
| `reusable-security.yml` | **every component** (via `standards/workflows/security.yml`) | dependency review, OSV-Scanner, TruffleHog, zizmor, actionlint, CodeQL, Scorecard |
| `reusable-branch-policy.yml` | every component (via `standards/workflows/branch-policy.yml`) | PRs to `main` only from `prototype`, `release/*`, `hotfix/*`, `dependabot/*` |
| `reusable-promote.yml` | every component (via `standards/workflows/promote.yml`) | daily fast-forward of `main` to the newest green `prototype` commit; no builds, no releases; callers pin it by SHA ([[promotion\|Daily promotion]]) |
| `reusable-docs.yml` | every component (via `standards/workflows/docs-check.yml`) | relative links resolve, forbidden content (private agent links), host-specific details as warnings ([[0004-host-details-in-private-vault\|ADR 0004]]), long pages as warnings; runs `scripts/docs_check.py` |
| `reusable-devenv.yml` | components with `ci:*` devenv tasks | Nix + devenv cache, runs the tasks you name |
| `reusable-python.yml` | uv projects without devenv CI | `uv lock --check`, ruff, pyright, pytest |
| `reusable-rust.yml` | Rust crates | rustfmt, clippy `-D warnings`, tests, cargo-deny |
| `reusable-node.yml` | npm frontends | `npm ci --ignore-scripts`, lint/typecheck/test/build, `npm audit` |
| `reusable-lockfile-maintenance.yml` | repos with `flake.lock` / `devenv.lock` | monthly update PR |

Example: CI for a component that already defines devenv tasks.

```yaml
name: CI
on:
  pull_request:
  push:
    branches: [main, prototype]
permissions: {}
jobs:
  checks:
    uses: wg-lux/lx-ecosystem/.github/workflows/reusable-devenv.yml@main
    permissions:
      contents: read
    with:
      tasks: "ci:sync ci:checks ci:tests"
```

Components with specialised CI (endoreg-db's PostgreSQL and native-backend
tests, lx-data-models' wheel verification) keep their own `ci.yml`. The
reusable workflows are a baseline, not a replacement.

## Standards for every repository

| Standard | Enforced by |
|---|---|
| `BRANCHING.md`, `SECURITY.md`, workflow callers identical to `standards/` | `lx-eco standards`, weekly report |
| `dependabot.yml` generated from the files in the repository | `lx-eco dependabot`, weekly report |
| `main` and `prototype` protected (PR, passing checks, no force push) | weekly report |
| Third-party actions pinned by commit SHA | zizmor (`unpinned-uses`) |
| Workflows declare least-privilege `permissions` | zizmor |
| A license | weekly report |

## Rolling out a standard

```bash
git submodule update --init --depth 1
lx-eco standards --diff            # review
lx-eco standards --write
lx-eco dependabot --diff --write
```

Then, per component: branch `chore/standards` from `prototype`, commit, open a
PR. Moving to the shared branch policy renames the required check to
`branch-policy / Allowed source branch for main`, so update branch protection
in the same step.

## Required checks (recommended)

For `main` and `prototype` in every component: the component's CI jobs,
`security / dependency-review`, `security / secrets`, `security / workflows`,
and (on `main`) `branch-policy / Allowed source branch for main`.
