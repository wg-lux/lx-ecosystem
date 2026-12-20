---
title: "Ecosystem review"
date: 2026-12-20
updated: 2026-12-20
tags: [maintenance, review]
---

> [!info] Regenerated daily
> A scheduled agent rewrites this page every day at about 03:00 Berlin time
> from the GitHub API, PyPI and the component repositories, and opens or updates
> a pull request against `prototype`. Edit the sources it reads, not this page;
> the weekly `ecosystem-health` issue and [[maintenance/recurring-tasks|Recurring tasks]]
> remain the to-do lists. Git history keeps earlier reviews.

## Summary (2026-12-20)

The release process got much better this week. lx-dtypes 0.9.4 and endoreg-db 2.0.1 were published by CI
from tags, every component pin in the hub is a tagged release, and daily
promotion runs in all seven components. Three problems need attention now, and one fix needs confirming.
Nothing on any `main` branch changed since the 01:17 UTC review; the news is a set of
fix pull requests against `prototype` (see the changes section).

1. **Daily promotion is unverified in endoreg-db, luxnix and lx-report-generator.**
   Their last runs (19 Dec, 23:12 UTC) failed with "permissions requested are not
   granted to this installation", before the promotion app's permissions were
   fixed that evening. Re-run dry runs passed in the other four components with
   the same app; the next scheduled run (04:17 UTC) confirms these three.
2. **CI on `main` is red in four components:** lx-annotate (backend test
   `test_gates_run_full_graph`, `KeyError: 'pytest'`), luxnix (Python quality
   contracts), endoreg-db (nightly lane: locked-dependency inspection and strict
   Clippy) and lx-anonymizer (release workflow, failed trusted-publishing exchange).
3. **60 open Dependabot security pull requests target `main`.** They were all
   opened on 19 Dec (luxnix 14, lx-annotate 16, lx-anonymizer 16, lx-data-models
   11, lx-report-generator 2, lx-terminology-editor 1). Security updates always
   go to the default branch, so merging them makes `main` diverge from
   `prototype` and breaks the fast-forward promotion. The torch, transformers,
   pyo3 and setuptools updates also fail CI. Replacement pull requests against
   `prototype` are now open in six components and the hub (bundled fixes
   plus weekly grouped updates); once they merge, the security PRs can be closed.
   Two release pull requests also target `main`: endoreg-db #323 (2.0.2) and
   lx-annotate #91 (1.9.7, draft). The hub BRANCHING.md allows this, but only with a
   merge commit followed right away by merging `main` back into `prototype`;
   otherwise the next promotion stops.
4. **lx-annotate and lx-anonymizer still publish outside CI.** lx-annotate
   1.9.4–1.9.6 have tags but no publish run, and the lx-anonymizer 1.1.7 publish
   job failed even though the version is on PyPI.

## Components

| Component | Latest release (PyPI) | Hub pin | CI on `main` | Daily promotion | Open PRs (Dependabot) | Branches |
|---|---|---|---|---|---|---|
| lx-data-models | 0.9.4 (CI, 18 Dec) | v0.9.4 | green | green | 12 (11) | 17 |
| lx-anonymizer | 1.1.7 (manual, 18 Dec) | v1.1.7 | release workflow red | green | 17 (16) | 28 |
| lx-report-generator | 0.1.2 (CI, 17 Dec) | v0.1.2 | green | unverified (fixed after last run) | 3 (2) | 7 |
| lx-terminology-editor | none | untagged commit | no tests | n/a | 1 (1) | 5 |
| endoreg-db | 2.0.1 (CI, 18 Dec) | v2.0.1 | nightly red | unverified (fixed after last run) | 3 (0) | 7 |
| lx-annotate | 1.9.6 (manual, 18 Dec) | v1.9.6 | **red** | green | 19 (16) | 24 |
| luxnix | tag v2026.12.17 | v2026.12.17 | **red** (Nix quality) | unverified (fixed after last run) | 17 (14) | 25 |

lx-ai and lx-report-parser were not reachable from the review session and are
not covered.

## Changes since the previous review (20 Dec, 01:17 UTC)

- No new releases, tags or pushes to `main`; all CI and promotion results are
  the same runs as in the previous review. The first scheduled promotion after
  the app permission fix runs at 04:17 UTC.
- Bundle pull requests with the open security fixes and weekly grouped
  Dependabot updates on `prototype`: lx-data-models #52, lx-report-generator #16,
  lx-annotate #102 and luxnix #216. lx-anonymizer #41 and endoreg-db #326 add
  the weekly grouped config only.
- Hub #15 makes `lx-eco settings --apply` switch Dependabot security updates
  off, so new security fixes arrive through the weekly updates on `prototype`.
- endoreg-db #325 adopts the hub BRANCHING.md; lx-annotate #101 adds its
  BRANCHING.md and fixes the pre-commit gate test.
- Most components gained two branches, the heads of these pull requests;
  lx-terminology-editor gained one.
- The health report now also flags that lx-terminology-editor has no branch
  protection on `main` or `prototype` (its default branch is `init`).

## Dependencies

| Consumer | lx-dtypes | lx-anonymizer | endoreg-db | torch | transformers |
|---|---|---|---|---|---|
| lx-annotate 1.9.6 | `==0.9.4` | `[gpu]==1.1.7` | `[gpu,training]==2.0.1` | `>=2.0.0` (torchaudio `==2.11.0`) | `==4.45.0` |
| endoreg-db 2.0.1 | `==0.9.4` | `[gpu]==1.1.7` | n/a | `==2.11.0` | `==4.45.0` |
| lx-anonymizer 1.1.7 | `>=0.6.0` | n/a | n/a | via extras | via extras |
| lx-terminology-editor | `>=0.5.5` | n/a | n/a | n/a | n/a |

- Internal pins agree. lx-anonymizer and lx-terminology-editor still accept
  lx-dtypes versions that are three minor releases old, with no upper bound.
- lx-annotate allows `torch>=2.0.0` and `torchvision>=0.15.0`, while endoreg-db
  pins `torch==2.11.0`; pin both in lx-annotate to the same versions.
- `transformers` is held at 4.45.0 (current major is 5). The Dependabot PRs for
  it fail; treat the upgrade as a planned change, and tell Dependabot to ignore
  major versions of torch and transformers until then.
- luxnix's flake still locks lx-annotate at a 12 November commit, and through it
  endoreg-db `prototype` of 2 October and lx-data-models of 26 May. The running
  app comes from the wheel, but the NixOS module definitions still come from
  that old lock.

## CI/CD

- **Promotion app permissions.** The three failed promotion runs predate the
  permission fix on the promotion app. If tonight's run still fails in any of
  them, compare that repository's app installation with one that passes and
  re-run with `workflow_dispatch`.
- **lx-annotate backend tests.** `tests/system/test_structure_manifests.py::test_gates_run_full_graph`
  fails with `KeyError: 'pytest'` in both CI/CD and the wheel workflow; a manifest
  entry named `pytest` is missing or renamed.
- **luxnix Nix quality.** "Reject failures outside the known-failure baseline" and
  "Reject new Python quality debt" fail since the 19 Dec push; the baseline needs
  updating or the new debt fixing.
- **endoreg-db nightly.** The scheduled `state-nightly` job fails on locked
  dependency inspection and strict workspace Clippy; push CI is green.
- **Trusted publishing.** lx-anonymizer's publish job fails at the PyPI token
  exchange; register the workflow as a trusted publisher on PyPI. lx-annotate
  has no publish job at all.

## Documentation

- 146 Markdown and YAML files in five components still point to `/home/admin/...`
  paths (luxnix 46, lx-annotate 47, endoreg-db 34, lx-anonymizer 15,
  lx-data-models 4). They do not resolve in a clone, CI or this site.
- About 209 feature-tracking files are spread over endoreg-db (82), lx-annotate
  (82), luxnix (30) and lx-anonymizer (15).
- lx-terminology-editor still commits 404 files of build output (`node_modules/`,
  `build/`, `dist/`), has no licence, no SECURITY.md and no CI tests.
- Only lx-data-models has a SECURITY.md; lx-annotate has no BRANCHING.md
  (lx-annotate #101 adds one). Component BRANCHING.md copies still describe the
  old release pull request flow; endoreg-db #325 replaces its copy with the hub
  version.

## Next steps

| # | Step | Where | Done when |
|---|---|---|---|
| 1 | Confirm promotion after the app permission fix | endoreg-db, luxnix, lx-report-generator | scheduled promotion green in all seven |
| 2 | Fix `KeyError: 'pytest'` in the structure-manifest test | lx-annotate | CI/CD and wheel workflow green on `main` |
| 3 | Update the Nix quality baseline or fix the new debt | luxnix | Nix quality green on `main` |
| 4 | Merge the bundle PRs on `prototype` (lx-data-models #52, lx-report-generator #16, lx-annotate #102, luxnix #216, lx-anonymizer #41, endoreg-db #326, hub #15), then close the security PRs against `main`; turn security updates off | all components | no Dependabot PRs against `main`; promotion still fast-forwards |
| 5 | Register trusted publishers; add a tag-triggered publish job to lx-annotate | PyPI, lx-anonymizer, lx-annotate | next releases show "published by GitHub Actions" |
| 6 | Pin torch/torchvision in lx-annotate; raise lx-dtypes lower bounds | lx-annotate, lx-anonymizer, lx-terminology-editor | `uv lock --check` passes |
| 7 | Bump the lx-annotate flake input in luxnix to a release tag | luxnix | lock matches the deployed wheel version |
| 8 | Add dependabot.yml, SECURITY.md, licence; remove build output (lx-anonymizer #41 adds dependabot.yml) | lx-anonymizer, lx-terminology-editor | `lx-eco report` lists no such action items |
| 9 | Replace `/home/admin` paths with repository links | five components | count is 0 |
| 10 | Merge the release PRs with a merge commit, merge `main` back into `prototype`, then tag | endoreg-db #323, lx-annotate #91 | tags v2.0.2 and v1.9.7 exist; next promotion fast-forwards |
| 11 | Decide on branch protection for lx-terminology-editor (default branch `init`) | lx-terminology-editor | protected, or recorded as an exception in `ecosystem.yml` |
