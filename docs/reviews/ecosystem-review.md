---
title: "Ecosystem review"
date: 2026-12-20
updated: 2026-12-24
tags: [maintenance, review]
---

> [!info] Regenerated daily
> A scheduled agent rewrites this page every day at about 03:00 Berlin time
> from the GitHub API, PyPI and the component repositories, and opens or updates
> a pull request against `prototype`. Edit the sources it reads, not this page;
> the weekly `ecosystem-health` issue and [[maintenance/recurring-tasks|Recurring tasks]]
> remain the to-do lists. Git history keeps earlier reviews.

## Summary (2026-12-24)

The 23 Dec promotion passed in all six components that use it, including
lx-annotate. Two releases are still stuck, and the endoreg-db nightly and two
publishing setups remain broken.

1. **endoreg-db 2.0.3 cannot reach `main` by itself.** #350 is merged into
   `prototype` and its normal checks passed. A manual CI run on the same commit
   also started the nightly job, which failed. Promotion skips a commit with
   any failed check. A new green commit on `prototype` unblocks it. To prevent
   a repeat, add `state-nightly` to `ignore-checks` in the promotion workflow.
2. **lx-annotate 1.9.8 will not be published to PyPI.** A second attempt on
   23 Dec failed as well: PyPI has no publisher for the workflow that the tag
   uses. Two green pull requests replace it. #130 releases 1.9.9 through a new
   `publish.yml`, and #129 brings the same workflow to `prototype`. The newest
   version on PyPI is still 1.9.7.
3. **lx-anonymizer is blocked by missing macOS runners.** GitHub gave no
   macOS arm64 runner to the re-run on `prototype` or to #56. The job is a
   required check, so neither promotion nor #56 can continue without it.
4. **The python-jose advisory is still open downstream.** lx-annotate and lx-ai
   install the package through endoreg-db 2.0.2. They need 2.0.3 on PyPI.

## Components

| Component | Latest release (PyPI) | Hub pin | CI on `main` | Daily promotion (23 Dec) | Open PRs (Dependabot) | Branches |
|---|---|---|---|---|---|---|
| lx-data-models | 0.9.4 (CI, 18 Dec) | v0.9.4 | green | green | 0 (0) | 14 |
| lx-anonymizer | 1.1.7 (manual, 18 Dec) | v1.1.7 | Release workflow red | green, newest commit skipped | 2 (1) | 23 |
| lx-report-generator | 0.1.3 (CI, 23 Dec) | v0.1.2, behind | green | green | 0 (0) | 7 |
| lx-terminology-editor | none | untagged commit | no CI | n/a (default branch `init`) | 2 (1) | 8 |
| endoreg-db | 2.0.2 (CI, 21 Dec) | v2.0.1, behind | nightly red | green, 2.0.3 skipped | 11 (8) | 24 |
| lx-ai | 0.1.5 as `lx-ai-module` (manual, 11 Dec) | v0.1.4 | red (old `main`) | not active yet | 5 (1) | 15 |
| lx-annotate | 1.9.7 (manual, 21 Dec); tag v1.9.8 not published | v1.9.6, behind | last run red (18 Dec); not re-run since the fix | green | 4 (0) | 22 |
| luxnix | tag v2026.12.17 | v2026.12.17 | green | green | 0 (0) | 20 |

"Manual" means that PyPI holds no provenance from a CI publish run. A green
promotion means that the job succeeded; it can still skip commits that are not
fully tested. The Dependabot pull requests target `prototype`, except lx-ai #4
(`main`) and lx-terminology-editor #5 (`init`). lx-report-parser was not
reachable from the review session.

## Changes since the previous review (23 Dec)

- **lx-annotate.** #127 merged `main` back after 1.9.8, and the promotion is
  green again. Also merged: tracker references (#128), the Vite Vue plugin 6
  (#112) and Node 25 for the frontend image (#106). #124 was closed because
  1.9.8 already contained its npm updates. New: #129 and #130 for publishing.
- **endoreg-db.** #350 (release 2.0.3) is merged into `prototype`. It is not
  tagged. The full test run failed on the commit before it (#348) with database
  errors, and passed on the 2.0.3 commit.
- **lx-report-generator.** 0.1.3 was released through CI. It adds a licence file
  and dependency updates.
- **luxnix.** The promotion carried the 22 Dec changes to `main`, including the
  lx-annotate 1.9.7 wheel. A pull request for an adaptive memory balancer (#248)
  targeted `main` and was closed without merging.
- **lx-dtypes 0.9.4.** New pull requests raise the minimum version in
  lx-anonymizer (#56) and lx-ai (#20).
- **lx-terminology-editor.** New: #6 adds CI tests and a publish job, #5 updates
  `sqlparse`. Both are green.
- **Totals without lx-ai.** Open pull requests fell from 20 to 19. Branches rose
  from 117 to 118. 39 branches including lx-ai belong to Dependabot, but only 11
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
  The default wheel is 1.9.7 on both `main` and `prototype`.

## CI/CD

- **endoreg-db nightly.** The 23 Dec run on `main` is red. `cargo audit` now
  reports two advisories, both in pyo3 0.22.6, which needs 0.29 or later. The
  serde_json advisories are gone. `cargo deny` has no config file and rejects
  the licences. Clippy stopped at two deprecated rustls calls in the hub
  gateway. It may report more once they are fixed.
- **endoreg-db pull requests.** #342, #344, #345, #346 and #332 are green.
  #351 (121 updates) fails with 193 type errors, #336 with 34 and the draft
  #349 with one. #347 does not compile. #329 and #331 also fail; #344 covers
  the same updates.
- **lx-annotate.** CI/CD and the wheel workflow are green on `prototype`. The
  last CI/CD run on `main` is from 18 Dec and is red. Today's promotion should
  carry #106, #112 and #128 to `main` (unverified).
- **luxnix.** All workflows are green on `main` and `prototype`. The `winapps`
  input still depends on one external server.
- **lx-anonymizer.** The other four CI jobs pass on `prototype` and on #56. #44
  (ndarray 0.17) does not compile.
- **lx-ai.** #19 and #20 are green. The last security run on `prototype`
  (21 Dec) failed on the python-jose advisory
  ([GHSA-3qf3-8w2g-rqmx](https://github.com/advisories/GHSA-3qf3-8w2g-rqmx)).
  `main` fails its old lint workflow.
- **Trusted publishing.** According to #129, PyPI already knows `publish.yml`
  for lx-annotate (unverified until 1.9.9 is published). The lx-anonymizer
  publisher is still missing; its last release run failed on 18 Dec.
- **Dependabot.** The last `uv` update jobs failed in endoreg-db, lx-annotate
  and lx-ai (22 and 23 Dec). The hub jobs have not run since they failed on
  21 Dec. They cannot clone the pinned lx-ai commit, which contains a submodule
  entry without a URL.

## Documentation

- 146 Markdown and YAML files on `main` still point to `/home/admin/...` paths
  (lx-annotate 47, luxnix 47, endoreg-db 34, lx-anonymizer 14,
  lx-data-models 4), plus one in lx-ai. Host details belong in the private docs
  vault ([[decisions/0004-host-details-in-private-vault|ADR 0004]]).
- 208 feature-tracking files on `main`: lx-annotate 82, endoreg-db 81,
  luxnix 30, lx-anonymizer 15.
- The shared docs check is now on `main` in every component except lx-ai and
  lx-terminology-editor.
- Only lx-data-models has a SECURITY.md on `main`. lx-ai has SECURITY.md and
  BRANCHING.md on `prototype` only.
- lx-terminology-editor still has no licence, SECURITY.md or dependabot.yml. Its
  build output is removed on `prototype`, but not on `init` or `main`.

## Next steps

| # | Step | Where | Done when |
|---|---|---|---|
| 1 | Merge a green pull request (for example #342) and add `state-nightly` to `ignore-checks` | endoreg-db | promotion moves 2.0.3 to `main` |
| 2 | Tag 2.0.3; then update the pin and locks | endoreg-db, then lx-annotate and lx-ai | no lock contains python-jose; lx-ai security workflow green |
| 3 | Merge #129 and #130, tag 1.9.9, then merge `main` back with a merge commit | lx-annotate | 1.9.9 is on PyPI with CI provenance; `prototype` is 0 commits behind |
| 4 | Re-run the macOS arm64 job; if it keeps failing, make it optional for pull requests | lx-anonymizer | CI green on `prototype`; #56 merged |
| 5 | Register the trusted publisher on PyPI | PyPI, lx-anonymizer | next release has CI provenance |
| 6 | Update pyo3, add `deny.toml`, fix Clippy | endoreg-db | `state-nightly` green |
| 7 | Merge the green Python update #125 | lx-annotate | merged; CI green on `prototype` |
| 8 | Review #20 and #6 | lx-ai, lx-terminology-editor | both merged |
| 9 | Update the lx-annotate flake input; move the wheel to 1.9.9 once it is on PyPI | luxnix | lock and wheel match the newest lx-annotate release |
| 10 | Mirror the `winapps` input or make it optional | luxnix | evaluation passes without the external server |
| 11 | Move the hub pins of endoreg-db, lx-annotate and lx-report-generator to their newest tags; move the lx-ai pin once a tag without the broken submodule entry exists | hub, lx-ai | no pin is behind; hub Dependabot jobs pass |
| 12 | Protect the branches and start daily promotion | lx-ai | `main` contains `prototype` |
| 13 | Pin torch and torchvision to endoreg-db's versions | lx-annotate | `uv lock --check` passes |
| 14 | Replace `/home/admin` paths | all | count is 0; docs check set to `internal: error` |
| 15 | Add dependabot.yml, SECURITY.md and a licence; promote the build-output removal; decide on branch protection | lx-terminology-editor (SECURITY.md in most components) | `lx-eco report` lists no such action items |
| 16 | Delete Dependabot branches without an open pull request | all | only branches with open pull requests remain |
| 17 | ~~Merge #127 with a merge commit~~ **Done 23 Dec** | lx-annotate | `prototype` is 0 commits behind; promotion is green |
| 18 | ~~Merge the npm updates of #124~~ **Done 23 Dec** (already in 1.9.8; #124 closed) | lx-annotate | npm updates on `prototype` |
