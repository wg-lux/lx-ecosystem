---
title: "Ecosystem releases"
---

Components release independently, following BRANCHING.md. The hub releases a
**tested combination** of component versions with calendar versioning:
`vYYYY.MM.N` (for example `v2026.12.0`, then `v2026.12.1` for a patch).

## When

- Before every workshop and publication (they reference a hub release).
- Monthly, if any pin changed.
- After a security fix in any component (patch release).

## Checklist

1. `prototype` contains the pin updates you want (merged Dependabot submodule
   PRs or `lx-eco sync`).
2. `lx-eco status --strict` passes: every pin is the latest **tagged** release,
   or a deliberate exception noted in the release notes.
3. `lx-eco audit --fail-on high` passes for all components.
4. Docs build (`ci:docs`), and workshop material for the release has been run
   through once.
5. Update `version` in `pyproject.toml` and `CITATION.cff` (plus `date-released`),
   and add release notes as `docs/releases/vYYYY.MM.N.md`
   listing every component version (copy the `lx-eco status` table).
6. Wait for the daily promotion (or run it by hand) until `main` contains the
   release commit, then tag the commit `main` points to as `vYYYY.MM.N`
   (check its version and release notes still match) and publish a GitHub
   release. Do not open a `prototype` → `main` merge-commit pull request: it
   leaves `main` with a commit `prototype` lacks and stops the promotion until
   `main` is merged back.
7. Zenodo archives the release and assigns a DOI (enable the GitHub integration
   for `wg-lux/lx-ecosystem` once). Add the DOI badge to the README.
