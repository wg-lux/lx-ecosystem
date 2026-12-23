---
title: "Ecosystem review"
date: 2026-12-20
updated: 2026-12-23
tags: [maintenance, review]
---

> [!info] Regenerated daily
> A scheduled agent rewrites this page every day at about 03:00 Berlin time
> from the GitHub API, PyPI and the component repositories, and opens or updates
> a pull request against `prototype`. Edit the sources it reads, not this page;
> the weekly `ecosystem-health` issue and [[maintenance/recurring-tasks|Recurring tasks]]
> remain the to-do lists. Git history keeps earlier reviews.

## Summary (2026-12-23)

lx-annotate 1.9.8 was merged and tagged on 22 Dec, but it is not on PyPI yet.
The 22 Dec promotion passed in five of six components. Four things need
attention.

1. **The next lx-annotate promotion will fail unless #127 is merged first.**
   The 1.9.8 release (#119) went into `main` and was not merged back.
   `prototype` is 32 commits behind, and the promotion job stops in that state.
   #127 merges `main` back and is green. Merge it with a merge commit, not
   squash. The promotion on 22 Dec failed for the same reason after 1.9.7.
2. **lx-annotate 1.9.8 is missing from PyPI.** The publish job for the tag
   failed because PyPI does not know the workflow as a trusted publisher. The
   newest version on PyPI is 1.9.7. Register the publisher and re-run the job.
3. **The python-jose advisory is fixed only on endoreg-db `prototype`.**
   #348 removed the package there. No code in endoreg-db, lx-annotate or lx-ai
   imports it. lx-annotate and lx-ai still install it through endoreg-db 2.0.2.
   They need endoreg-db 2.0.3 (#350, checks still running) and new lock files.
4. **The endoreg-db nightly on `main` is still red.** Vulnerable Rust packages,
   a missing `cargo deny` configuration and Clippy errors cause this.

## Components

| Component | Latest release (PyPI) | Hub pin | CI on `main` | Daily promotion (22 Dec) | Open PRs (Dependabot) | Branches |
|---|---|---|---|---|---|---|
| lx-data-models | 0.9.4 (CI, 18 Dec) | v0.9.4 | green | green | 0 (0) | 14 |
| lx-anonymizer | 1.1.7 (manual, 18 Dec) | v1.1.7 | Release workflow red | green | 1 (1) | 22 |
| lx-report-generator | 0.1.2 (CI, 17 Dec) | v0.1.2 | green | green | 0 (0) | 7 |
| lx-terminology-editor | none | untagged commit | no CI | n/a (default branch `init`) | 0 (0) | 6 |
| endoreg-db | 2.0.2 (CI, 21 Dec) | v2.0.1, behind | nightly red | green | 12 (8) | 25 |
| lx-ai | 0.1.5 as `lx-ai-module` (manual, 11 Dec) | v0.1.4 | red (old `main`) | not active yet | 4 (1) | 14 |
| lx-annotate | 1.9.7 (manual, 21 Dec); tag v1.9.8 not published | v1.9.6, behind | last run red (18 Dec); not re-run since the fix | **red**, merge #127 | 7 (2) | 23 |
| luxnix | tag v2026.12.17 | v2026.12.17 | green | green | 0 (0) | 20 |

"Manual" means that PyPI holds no provenance from a CI publish run. All open
Dependabot pull requests target `prototype`, except lx-ai #4, which targets
`main`. lx-report-parser was not reachable from the review session.

## Changes since the previous review (22 Dec)

- **lx-annotate.** `main` was merged back after 1.9.7 (#120). Release 1.9.8
  (#119) then went into `main` with all checks green, so the lint errors are
  fixed. Also merged: approved AI training jobs from the model training page
  (#123) and five Dependabot updates. New: #127 (merge-back), #128 (tracker
  references), #124 and #125 (npm and Python updates, both green) and #126
  (active learning statistics, a draft with failing type checks).
- **endoreg-db.** The promotion passed on 22 Dec, so the merge-back (#341)
  worked. #348 replaced python-jose with PyJWT. New: #350 (release 2.0.3), #349
  (training statistics, a draft with a failing type check) and four Dependabot
  pull requests.
- **luxnix.** Merged into `prototype`: AI cluster API (#244), Hub Export with
  the lx-annotate 1.9.7 wheel (#245), a time limit for hanging Nix evaluations
  (#246) and grouped Python updates (#228). No pull request is open.
- **lx-ai.** New draft #19 prepares 0.1.6 for approved training jobs. All its
  checks pass.
- **Shared docs check.** It is now merged in all seven components other than
  lx-ai. On `main` it is still missing in lx-anonymizer, endoreg-db and
  lx-terminology-editor.
- **Totals without lx-ai.** Open pull requests fell from 27 to 20. Branches
  rose from 102 to 117. 39 of them are Dependabot branches, but only 11
  Dependabot pull requests are open.

## Dependencies

| Consumer (`main`) | lx-dtypes | lx-anonymizer | endoreg-db | torch | transformers |
|---|---|---|---|---|---|
| lx-annotate 1.9.8 | `==0.9.4` | `[gpu]==1.1.7` | `[gpu,training]==2.0.2` | `>=2.0.0` (torchaudio `==2.11.0`) | `==4.45.0` |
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
- luxnix's flake still locks lx-annotate at a 12 November commit (`edf4e1c`).
  The default wheel is 1.9.7 on `prototype` and 1.9.4 on `main`. The next
  promotion should carry 1.9.7 to `main` (unverified).

## CI/CD

- **lx-annotate.** The last CI/CD run on `main` is from 18 Dec and is red. The
  1.9.8 release branch passed CI/CD and the wheel workflow on the same file
  tree that `main` has now. For the tag, the wheel build, the install test and
  the GitHub release passed. Only the PyPI publish step failed.
- **luxnix.** All workflows are green on `main` and `prototype`. The evaluation
  shard that hit the 45-minute limit on 21 Dec passed on the next run. #246 now
  stops and restarts a hanging evaluation. The `winapps` input still depends on
  one external server.
- **endoreg-db nightly.** The run on 22 Dec tested `main` before that day's
  promotion. `cargo audit` reported five advisories: two in pyo3 0.22.6 and
  three in serde_json 1.0.151. `main` now has serde_json 1.0.157, which fixes
  those three (unverified until the next nightly). pyo3 needs 0.29 or later.
  `cargo deny` has no config file and rejects the licences. Clippy reports 336
  errors, of which 319 are the same useless conversion.
- **endoreg-db `prototype`.** CI for the python-jose removal was still running
  at the time of this review.
- **lx-anonymizer `prototype`.** The last CI run is marked as failed because
  GitHub had no free macOS arm64 runner. The job never started; the other four
  jobs passed. Re-run it, because promotion only takes green commits.
- **lx-ai.** The last security run on `prototype` failed on the python-jose
  advisory ([GHSA-3qf3-8w2g-rqmx](https://github.com/advisories/GHSA-3qf3-8w2g-rqmx)).
  `main` fails its old lint workflow.
- **Trusted publishing.** PyPI rejects the publish jobs of lx-anonymizer and
  lx-annotate. Register both workflows on PyPI.
- **Dependabot.** `uv` update jobs failed again in endoreg-db, lx-annotate and
  lx-ai. endoreg-db #351 (121 updates) fails with 193 type errors. The hub jobs
  have not run since they failed on 21 Dec. They cannot clone the pinned lx-ai
  commit, which contains a submodule entry without a URL.

## Documentation

- 146 Markdown and YAML files on `main` still point to `/home/admin/...` paths
  (lx-annotate 47, luxnix 47, endoreg-db 34, lx-anonymizer 14,
  lx-data-models 4), plus one in lx-ai. Host details belong in the private docs
  vault ([[decisions/0004-host-details-in-private-vault|ADR 0004]]).
- 208 feature-tracking files on `main`: lx-annotate 82, endoreg-db 81,
  luxnix 30, lx-anonymizer 15.
- Only lx-data-models has a SECURITY.md on `main`. lx-ai has SECURITY.md and
  BRANCHING.md on `prototype` only.
- lx-terminology-editor still has no licence, SECURITY.md, dependabot.yml or CI
  tests. Its build output is removed on `prototype`, but not on `init` or `main`.

## Next steps

| # | Step | Where | Done when |
|---|---|---|---|
| 1 | Merge #127 with a merge commit | lx-annotate | `prototype` is 0 commits behind; promotion is green |
| 2 | Register trusted publishers on PyPI, then re-run the v1.9.8 publish job | PyPI, lx-annotate, lx-anonymizer | 1.9.8 is on PyPI with CI provenance |
| 3 | Release endoreg-db 2.0.3 (#350) and merge back; then update the pin and locks | endoreg-db, then lx-annotate and lx-ai | no lock contains python-jose; lx-ai security workflow green |
| 4 | Re-run the failed macOS job | lx-anonymizer | CI green on `prototype` |
| 5 | Update pyo3, add `deny.toml`, fix Clippy | endoreg-db | `state-nightly` green |
| 6 | Merge the green update pull requests #124 and #125 | lx-annotate | both merged; CI green on `prototype` |
| 7 | Update the lx-annotate flake input; move the wheel to 1.9.8 once it is on PyPI | luxnix | lock and wheel match the newest lx-annotate release |
| 8 | Mirror the `winapps` input or make it optional | luxnix | evaluation passes without the external server |
| 9 | Move the hub pins to v2.0.2 and v1.9.8; move the lx-ai pin once a tag without the broken submodule entry exists | hub, lx-ai | no pin is behind; hub Dependabot jobs pass |
| 10 | Protect the branches and start daily promotion | lx-ai | `main` contains `prototype` |
| 11 | Pin torch and torchvision to endoreg-db's versions | lx-annotate | `uv lock --check` passes |
| 12 | Replace `/home/admin` paths | all | count is 0; docs check set to `internal: error` |
| 13 | Add dependabot.yml, SECURITY.md and a licence; promote the build-output removal; decide on branch protection | lx-terminology-editor (SECURITY.md in most components) | `lx-eco report` lists no such action items |
| 14 | Delete Dependabot branches without an open pull request | all | only branches with open pull requests remain |
| 15 | ~~Check that the promotion passes after #341~~ **Done 22 Dec** | endoreg-db | scheduled promotion green |
| 16 | ~~Fix the lint errors in #119 and tag 1.9.8~~ **Done 22 Dec** (PyPI: step 2) | lx-annotate | tag v1.9.8 exists |
| 17 | ~~Bring evaluation shards under the time limit~~ **Done 22 Dec** | luxnix | Nix quality green on `main` |
| 18 | ~~Merge #245 for the wheel~~ **Done 22 Dec** | luxnix | default wheel on `prototype` is 1.9.7 |
| 19 | ~~Merge the open docs check pull requests~~ **Done 22 Dec** | lx-anonymizer, endoreg-db, lx-annotate | #55, #343 and #118 merged |
