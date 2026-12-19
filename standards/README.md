# Standards

Canonical files that every component carries. Edit them here, never in a
component.

| File | Copied to | Notes |
|---|---|---|
| `BRANCHING.md` | `BRANCHING.md` | Also copied to the hub root; `lx_eco.py check` keeps them equal. |
| `SECURITY.md` | `SECURITY.md` | Template: `{{name}}`, `{{package}}`, `{{org}}`, `{{hub}}`. |
| `workflows/branch-policy.yml` | `.github/workflows/branch-policy.yml` | Calls `reusable-branch-policy.yml`. |
| `workflows/security.yml` | `.github/workflows/security.yml` | Calls `reusable-security.yml`. |
| `workflows/promote.yml` | `.github/workflows/promote.yml` | Calls `reusable-promote.yml` pinned by commit SHA (not `@main`); daily fast-forward of `main`. Needs the promotion app, see `docs/maintenance/promotion.md`. |
| _(generated)_ | `.github/dependabot.yml` | Rendered per component by `lx_eco.py dependabot` from the files it finds. |

## Rolling out a change

```bash
git submodule update --init components/<name>      # or all components
uv run scripts/lx_eco.py standards --diff           # what would change
uv run scripts/lx_eco.py standards --write          # write into the checkouts
uv run scripts/lx_eco.py dependabot --diff --write
```

Then commit in each component on a `chore/standards` branch and open a pull
request against `prototype`, as for any other change (see `BRANCHING.md`).

A component can opt out of a file with `skip_standards: [<destination>]` in
`ecosystem.yml`. Record the reason in a comment there.

## Effects on branch protection

Switching to the shared `branch-policy.yml` changes the check name to
`branch-policy / Allowed source branch for main`. Update the required status
checks of `main` at the same time.
