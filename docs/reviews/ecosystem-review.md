---
title: "Ecosystem review"
date: 2026-12-20
updated: 2026-12-22
tags: [maintenance, review]
---

> [!info] Regenerated daily
> A scheduled agent rewrites this page every day at about 03:00 Berlin time
> from the GitHub API, PyPI and the component repositories, and opens or updates
> a pull request against `prototype`. Edit the sources it reads, not this page;
> the weekly `ecosystem-health` issue and [[maintenance/recurring-tasks|Recurring tasks]]
> remain the to-do lists. Git history keeps earlier reviews.

## Summary (2026-12-22)

endoreg-db 2.0.2 and lx-annotate 1.9.7 were released on 21 Dec. Every `prototype`
branch passes its CI, except one security check in lx-ai. Four things need
attention.

1. **The next lx-annotate promotion will fail.** The 1.9.7 release pull request
   (#91) was merged into `main`, but `main` was not merged back. `prototype` is
   8 commits behind, and the promotion job stops in that state. Merge `main`
   into `prototype` with a merge commit.
2. **endoreg-db promotion failed on 21 Dec for the same reason.** The merge-back
   (#341) landed 16 minutes after the failed run. `prototype` is now 23 commits
   ahead and 0 behind, so the next run should pass (unverified).
3. **A critical advisory affects python-jose 3.5.0.** The new security check in
   lx-ai fails on it ([GHSA-3qf3-8w2g-rqmx](https://github.com/advisories/GHSA-3qf3-8w2g-rqmx)).
   endoreg-db and lx-annotate lock the same version. Whether their code uses
   the affected path has not been checked.
4. **lx-annotate and lx-anonymizer still publish outside CI.** lx-annotate now
   has a publish job. It failed for v1.9.7 because PyPI does not know the
   workflow as a trusted publisher. luxnix still deploys the 1.9.4 wheel.

## Components

| Component | Latest release (PyPI) | Hub pin | CI on `main` | Daily promotion (21 Dec) | Open PRs (Dependabot) | Branches |
|---|---|---|---|---|---|---|
| lx-data-models | 0.9.4 (CI, 18 Dec) | v0.9.4 | green | green | 0 (0) | 13 |
| lx-anonymizer | 1.1.7 (manual, 18 Dec) | v1.1.7 | Release workflow red | green | 2 (1) | 21 |
| lx-report-generator | 0.1.2 (CI, 17 Dec) | v0.1.2 | green | green | 0 (0) | 6 |
| lx-terminology-editor | none | untagged commit | no CI | n/a (default branch `init`) | 0 (0) | 5 |
| endoreg-db | 2.0.2 (CI, 21 Dec) | v2.0.1, behind | nightly red | **red** (fix merged, unverified) | 8 (5) | 18 |
| lx-ai | 0.1.5 as `lx-ai-module` (manual, 11 Dec) | v0.1.4 | red (old `main`) | not active yet | 3 (1) | 12 |
| lx-annotate | 1.9.7 (manual, 21 Dec) | v1.9.6, behind | last run red; not re-run since the fix | green, **next run will fail** | 14 (12) | 21 |
| luxnix | tag v2026.12.17 | v2026.12.17 | red (one shard timed out) | green | 3 (1) | 18 |

"Manual" means that PyPI holds no provenance from a CI publish run. All open
Dependabot pull requests target `prototype`, except lx-ai #4, which targets
`main`. lx-ai is covered for the first time. lx-report-parser was not reachable
from the review session.

## Changes since the previous review (21 Dec)

- **Releases.** endoreg-db 2.0.2 (#323) was published by CI. lx-annotate 1.9.7
  (#91) requires it and was uploaded to PyPI outside CI. lx-annotate 1.9.8
  (#119) is already open against `main`. Its backend tests and wheel build fail
  on 332 lint errors.
- **lx-annotate `main` moved.** The 21 Dec promotion carried the
  `KeyError: 'pytest'` fix to `main`, before #91 was merged.
- **lx-ai joined the shared workflow.** #16 and #17 brought the shared CI, the
  governance files and endoreg-db 2.0.2 to `prototype`. `main` is 88 commits
  behind and has no promotion workflow yet.
- **Dependabot clean-up.** Green updates were merged in endoreg-db,
  lx-anonymizer, lx-report-generator and luxnix. lx-annotate #84 and #100 were
  closed, so no Dependabot pull request targets its `main`. A first weekly
  batch opened 12 new ones there (#106 to #117).
- **Shared docs check.** It is merged in lx-data-models, lx-report-generator,
  lx-terminology-editor and luxnix. It is open in lx-anonymizer (#55),
  endoreg-db (#343) and lx-annotate (#118).
- **luxnix.** Merged: one worktree per agent session (#231), inventory groups
  only from `hosts.ini` (#234) and a guard for the wildcard certificate renewal
  (#236). New: #244 (AI cluster API, has merge conflicts) and #245 (Hub Export,
  moves the lx-annotate wheel to 1.9.7).
- **endoreg-db.** Merged: internal error details are no longer returned to
  clients (#340). New: #342 (grouped Python updates) and #344 (crypto libraries
  with known-answer tests).
- **Totals without lx-ai.** Open pull requests fell from 31 to 27. Branches
  rose from 89 to 102, mostly from new Dependabot branches in lx-annotate.

## Dependencies

| Consumer (`main`) | lx-dtypes | lx-anonymizer | endoreg-db | torch | transformers |
|---|---|---|---|---|---|
| lx-annotate 1.9.7 | `==0.9.4` | `[gpu]==1.1.7` | `[gpu,training]==2.0.2` | `>=2.0.0` (torchaudio `==2.11.0`) | `==4.45.0` |
| endoreg-db 2.0.2 | `==0.9.4` | `==1.1.7` | n/a | `==2.11.0` | `==4.45.0` |
| lx-anonymizer 1.1.7 | `>=0.9.3` | n/a | n/a | `>=2.5.1` (extras) | `==4.45.0` (extras) |
| lx-ai (`prototype`) | `>=0.7.6` | n/a | `==2.0.2` | `==2.11.0` | n/a |
| lx-terminology-editor | `>=0.9.0` | n/a | n/a | n/a | n/a |

- Internal pins agree. The lx-dtypes ranges have no upper bound.
- lx-ai `main` still pins endoreg-db 0.9.0.0 and torch 2.5.1. Only `prototype`
  is current.
- lx-annotate allows `torch>=2.0.0` and `torchvision>=0.15.0`, while endoreg-db
  pins `torch==2.11.0` and `torchvision==0.26.0`. Pin the same versions.
- `transformers` is held at 4.45.0. Plan the move to version 5 as its own change.
- luxnix's flake locks lx-annotate at a 12 November commit (`edf4e1c`). The
  default wheel is 1.9.4, three releases behind PyPI. luxnix #245 updates the
  wheel.

## CI/CD

- **lx-annotate.** The last CI/CD run on `main` is from 18 Dec and is red. The
  1.9.7 release branch passed CI/CD and the wheel workflow on the same file
  tree that `main` has now. For the tag, the wheel build, the install test and
  the GitHub release passed. Only the PyPI publish step failed.
- **luxnix Nix quality.** The scheduled run on `main` passed on 21 Dec, so the
  `winapps` download problem did not return. The later push run failed because
  evaluation shard 2 of 4 was cancelled after 45 minutes, the job's time limit.
  The other shards passed, and `prototype` is green.
- **endoreg-db nightly.** The `state-nightly` job on `main` still fails.
  `cargo audit` reports five advisories: two in pyo3 0.22.6 and three in
  serde_json 1.0.151. `prototype` has serde_json 1.0.157, which fixes those
  three. pyo3 needs 0.29 or later. `cargo deny` still has no config file, and
  Clippy reports 336 errors, of which 319 are the same useless conversion.
- **lx-ai.** CI is green on `prototype`. The security workflow fails only on
  the python-jose advisory. `main` fails its old lint workflow.
- **Trusted publishing.** PyPI rejects the publish jobs of lx-anonymizer and
  lx-annotate. Register both workflows on PyPI.
- **Dependabot update jobs.** `uv` jobs failed on 21 Dec in lx-data-models,
  lx-anonymizer, endoreg-db, lx-annotate and lx-ai. All three hub jobs failed
  while cloning, because the pinned lx-ai commit contains a submodule entry
  without a URL. lx-ai `prototype` no longer has it, so a new lx-ai pin fixes this.

## Documentation

- 146 Markdown and YAML files on `main` still point to `/home/admin/...` paths
  (lx-annotate 47, luxnix 47, endoreg-db 34, lx-anonymizer 14,
  lx-data-models 4), plus one in lx-ai. Host details belong in the private docs
  vault ([[decisions/0004-host-details-in-private-vault|ADR 0004]]).
- 209 feature-tracking files on `main`: endoreg-db 82, lx-annotate 82,
  luxnix 30, lx-anonymizer 15.
- lx-annotate's BRANCHING.md and dependabot.yml are now on `main`.
- Only lx-data-models has a SECURITY.md on `main`. lx-ai has SECURITY.md and
  BRANCHING.md on `prototype` only.
- lx-terminology-editor still has no licence, SECURITY.md, dependabot.yml or CI
  tests. Its build output is removed on `prototype`, but not on `init` or `main`.

## Next steps

| # | Step | Where | Done when |
|---|---|---|---|
| 1 | Merge `main` back into `prototype` with a merge commit | lx-annotate | `prototype` is 0 commits behind; promotion is green |
| 2 | Check that the next promotion passes after #341 | endoreg-db | scheduled promotion green |
| 3 | Check whether the python-jose advisory applies; update or replace the package | lx-ai, endoreg-db, lx-annotate | lx-ai security workflow green |
| 4 | Register trusted publishers on PyPI | PyPI, lx-anonymizer, lx-annotate | next releases show CI provenance |
| 5 | Fix the lint errors in #119, then release 1.9.8 and merge back | lx-annotate | tag v1.9.8 exists; `prototype` contains `main` |
| 6 | Update pyo3, add `deny.toml`, fix Clippy | endoreg-db | `state-nightly` green |
| 7 | Bring evaluation shards under the time limit; mirror or make optional the `winapps` input | luxnix | Nix quality green on `main` |
| 8 | Merge #245 for the wheel; update the lx-annotate flake input | luxnix | lock and wheel match the newest lx-annotate release |
| 9 | Move the hub pins to v2.0.2 and v1.9.7; move the lx-ai pin once a tag without the broken submodule entry exists | hub, lx-ai | no pin is behind; hub Dependabot jobs pass |
| 10 | Protect the branches and start daily promotion | lx-ai | `main` contains `prototype` |
| 11 | Pin torch and torchvision to endoreg-db's versions | lx-annotate | `uv lock --check` passes |
| 12 | Merge the open docs check pull requests, then replace `/home/admin` paths | lx-anonymizer, endoreg-db, lx-annotate, then all | count is 0; docs check set to `internal: error` |
| 13 | Add dependabot.yml, SECURITY.md and a licence; promote the build-output removal; decide on branch protection | lx-terminology-editor (SECURITY.md in most components) | `lx-eco report` lists no such action items |
| 14 | ~~Move the test fix to lx-annotate `main`~~ **Done 21 Dec** | lx-annotate | `main` contains #101 |
| 15 | ~~Close lx-annotate #100; release endoreg-db 2.0.2 and lx-annotate 1.9.7~~ **Done 21 Dec** | endoreg-db, lx-annotate | tags v2.0.2 and v1.9.7 exist |
