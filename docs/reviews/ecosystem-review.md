---
title: "Ecosystem review"
date: 2026-12-20
updated: 2026-12-29
tags: [maintenance, review]
---

> [!info] Regenerated daily
> A scheduled agent rewrites this page every day at about 03:00 Berlin time
> from the GitHub API, PyPI and the component repositories, and opens or updates
> a pull request against `prototype`. Edit the sources it reads, not this page;
> the weekly `ecosystem-health` issue and [[maintenance/recurring-tasks|Recurring tasks]]
> remain the to-do lists. Git history keeps earlier reviews.

## Summary (2026-12-29, afternoon)

This page was updated a second time on 29 Dec, because several of the steps from
the morning review were finished during the day.

1. **lx-annotate 1.9.9 is released.** It is the first version that CI published
   to PyPI. `main` is merged back, and luxnix `prototype` installs the new
   wheel. No host has activated it yet.
2. **endoreg-db can move again.** #355 renewed the expired review dates and is
   merged. Its CI run on `prototype` was still running at the time of this
   review. If it passes, the next promotion can move 2.0.3 to `main`. The run on
   `main` stays red until then.
3. **Failed Dependabot jobs still block the promotion.** GitHub attaches the
   result of a Dependabot job to the newest `prototype` commit as a check, and
   the promotion skips a commit with any failed check. Hub #30 fixes this. The
   components then need the new workflow commit.
4. **lx-anonymizer waits for macOS runners.** The macOS arm64 job was re-run on
   #56, #59 and #61 and was still waiting for a runner.
5. **The weekly Dependabot pull requests need a decision.** 39 are open in all
   components. 18 have only green checks, some of them major version updates.
6. **The python-jose advisory is still open downstream.** lx-annotate and lx-ai
   install the package through endoreg-db 2.0.2. They need 2.0.3 on PyPI.

## Components

| Component | Latest release (PyPI) | Hub pin | CI on `main` | Daily promotion (29 Dec) | Open PRs (Dependabot) | Branches |
|---|---|---|---|---|---|---|
| lx-data-models | 0.9.4 (CI, 18 Dec) | v0.9.4 | green | green | 0 (0) | 14 |
| lx-anonymizer | 1.1.7 (manual, 18 Dec) | v1.1.7 | Release workflow red | green, newest commit skipped | 9 (8) | 30 |
| lx-report-generator | 0.1.3 (CI, 23 Dec) | v0.1.2, behind | green | green | 2 (2) | 9 |
| lx-terminology-editor | none | untagged commit | no CI | n/a (default branch `init`) | 2 (1) | 8 |
| endoreg-db | 2.0.2 (CI, 21 Dec) | v2.0.1, behind | red since 24 Dec (fix on `prototype`); nightly red | green, 2.0.3 skipped | 12 (8) | 25 |
| lx-ai | 0.1.5 as `lx-ai-module` (manual, 11 Dec) | v0.1.4 | red (old `main`) | not active yet | 5 (1) | 15 |
| lx-annotate | 1.9.9 (CI, 29 Dec) | v1.9.6, behind | current commit green on its pull request; last run on `main` red (18 Dec) | green | 13 (12) | 33 |
| luxnix | tag v2026.12.17 | v2026.12.17 | green | green | 7 (7) | 28 |

"Manual" means that PyPI holds no provenance from a CI publish run. A green
promotion means that the job succeeded; it can still skip commits that are not
fully tested. The Dependabot pull requests target `prototype`, except lx-ai #4
(`main`) and lx-terminology-editor #5 (`init`). lx-report-parser was not
reachable from the review session.

## Changes since the morning review (29 Dec)

- **lx-annotate.** #125, #129 and #130 are merged, 1.9.9 is tagged and
  published, and #144 merged `main` back. Dependabot replaced #138 with #143.
- **endoreg-db.** #355 is merged. #356 is open and fixes the nightly job: it
  updates pyo3 to 0.29, adds a licence policy and fixes the Clippy findings.
- **luxnix.** #256 separates the hub-site settings from the GPU client group.
  #257 moves host logs to the private vault. The promotion moved both to `main`.
  #258 sets the default lx-annotate wheel to 1.9.9 and is on `prototype`.
- **Hub.** #29 stops the docs check from flagging repository paths such as
  `modules/home/`.
- **No change** in lx-data-models, lx-anonymizer, lx-report-generator,
  lx-terminology-editor and lx-ai.
- **Totals without lx-ai.** Open pull requests fell from 47 to 45, and branches
  rose from 146 to 147. 68 branches including lx-ai belong to Dependabot, and 39
  Dependabot pull requests are open.

## Dependencies

| Consumer (`main`) | lx-dtypes | lx-anonymizer | endoreg-db | torch | transformers |
|---|---|---|---|---|---|
| lx-annotate 1.9.9 | `==0.9.4` | `[gpu]==1.1.7` | `[gpu,training]==2.0.2` | `>=2.0.0` (torchaudio `==2.11.0`) | `==4.45.0` |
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
  The default wheel is 1.9.9 on `prototype` and 1.9.7 on `main`.

## CI/CD

- **endoreg-db baselines.** The checks fail once a `review_after` date is in the
  past. #355 moved the expired dates to 29 Jan 2027. Other dead-code entries
  are due by 22 Jan 2027, so CI turns red again after that day without a review.
- **endoreg-db nightly.** The 29 Dec run on `main` is red. The job does not run
  on pull requests, so the first real test of #356 is the scheduled run after it
  reaches `main`. Do not start it by hand on `prototype`: a failed result there
  makes the promotion skip the commit.
- **endoreg-db pull requests.** #352 and #353 failed on the expired baselines and
  need a new run on the current `prototype`. #354 (127 updates) stops with 193
  type errors. The last results of #342, #344 and #332 are green, but they are
  from 21 Dec. #336 fails with 34 type errors and the draft #349 with one. #347
  does not compile, and #356 replaces it. #329 and #331 also fail; #344 covers
  the same updates.
- **lx-annotate.** `prototype` is green, including the Nix image. The last CI/CD
  run started on `main` itself is from 18 Dec and is red.
- **lx-annotate Dependabot pull requests.** Green: #131, #132, #139, #140, #141
  and #142. #133 to #136 fail only in the Nix image job, because the
  `npmDepsHash` value must be updated with the npm lock file. #137 (vue-router 5)
  cannot be installed, because it expects vite 7 or later. #143 (26 Python
  updates) fails because it moves torchaudio to 2.11.1. The release test expects
  2.11.0, which is the version that works with torch 2.11.0.
- **luxnix.** All workflows are green on `main`. Of the open pull requests, #249,
  #251, #252, #254 and #255 are green. #250 fails because the test run cannot
  load a pytest plugin of the new `platformdirs`, and because ruff no longer
  matches the locked quality policy. #253 fails because mypy no longer matches
  that policy. The `winapps` input still depends on one external server.
- **lx-anonymizer.** #58, #60, #62 and #63 are green. #57, #59 and #61 miss only
  the macOS arm64 job, like #56. #44 (ndarray 0.17) does not compile.
- **lx-ai.** #19 and #20 are green. The last security run on `prototype`
  (21 Dec) failed on the python-jose advisory
  ([GHSA-3qf3-8w2g-rqmx](https://github.com/advisories/GHSA-3qf3-8w2g-rqmx)).
  `main` fails its old lint workflow.
- **Trusted publishing.** It works for lx-annotate since 1.9.9. The
  lx-anonymizer publisher is still missing; its last release run failed on
  18 Dec.
- **Dependabot jobs.** On 28 Dec the Python (`uv`) jobs failed in endoreg-db,
  lx-annotate, lx-anonymizer, lx-data-models and lx-ai, mostly because some new
  versions conflict with pinned packages. They still open pull requests for the
  other packages. In lx-annotate the npm job failed too. All three hub jobs
  failed again. They cannot clone the pinned lx-ai commit, which contains a
  submodule entry without a URL.
- **Promotion and Dependabot.** Hub #30 makes the promotion ignore Dependabot's
  own jobs. The components pin the workflow by commit, so each one needs a pull
  request with the new commit after the merge.
- **Pin updates without content.** luxnix #249, lx-annotate #132, lx-anonymizer
  #57, part of endoreg-db #352 and lx-report-generator #20 only update the pinned
  commit of the hub's promotion workflow. The workflow file did not change
  between the old and the new commit. The pull requests that carry the fix from
  hub #30 replace them.

## Documentation

- 119 Markdown and YAML files on `main` still point to `/home/admin/...` paths
  (lx-annotate 47, endoreg-db 34, luxnix 20, lx-anonymizer 14,
  lx-data-models 4), plus one in lx-ai. The luxnix count fell from 47. Host details belong in the private docs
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
| 1 | **Done (29 Dec):** review the expired baseline entries | endoreg-db | #355 merged |
| 2 | **Done (29 Dec):** release 1.9.9 and merge `main` back | lx-annotate | 1.9.9 is on PyPI with CI provenance |
| 3 | **Done (29 Dec):** merge the Python update #125 | lx-annotate | merged; CI green on `prototype` |
| 4 | Merge #30; then update the pinned workflow commit in the components | hub, then all with promotion | a failed Dependabot job no longer makes the promotion skip a commit |
| 5 | Check the CI run on `prototype` and the next promotion | endoreg-db | `main` contains 2.0.3 |
| 6 | Tag 2.0.3; then update the pin and locks | endoreg-db, then lx-annotate and lx-ai | no lock contains python-jose; lx-ai security workflow green |
| 7 | Merge #356 once it is green; close #347 | endoreg-db | `state-nightly` green on `main` |
| 8 | Merge #56 once the macOS arm64 job has passed; if the job keeps being cancelled, make it optional for pull requests | lx-anonymizer | #56 merged; promotion moves `prototype` to `main` |
| 9 | Register the trusted publisher on PyPI | PyPI, lx-anonymizer | next release has CI provenance |
| 10 | Go through the Dependabot pull requests: merge the green ones, update `npmDepsHash` for #133 to #136, close #137 until vite 7 is in use, keep torchaudio out of #143 | lx-annotate, luxnix, lx-anonymizer, endoreg-db | each one is merged or closed |
| 11 | Review #20 and #6 | lx-ai, lx-terminology-editor | both merged |
| 12 | Review the Dependabot pull request #21 | lx-report-generator | merged or closed |
| 13 | Activate 1.9.9 on the hosts; update the lx-annotate flake input | luxnix | hosts run 1.9.9; the lock matches the newest release |
| 14 | Review the dead-code entries that are due by 22 Jan | endoreg-db | no entry expires before the next review |
| 15 | Mirror the `winapps` input or make it optional | luxnix | evaluation passes without the external server |
| 16 | Move the hub pins of endoreg-db, lx-annotate and lx-report-generator to their newest tags; move the lx-ai pin once a tag without the broken submodule entry exists | hub, lx-ai | no pin is behind; hub Dependabot jobs pass |
| 17 | Protect the branches and start daily promotion | lx-ai | `main` contains `prototype` |
| 18 | Pin torch and torchvision to endoreg-db's versions | lx-annotate | `uv lock --check` passes |
| 19 | Replace `/home/admin` paths | all | count is 0; docs check set to `internal: error` |
| 20 | Add dependabot.yml, SECURITY.md and a licence; promote the build-output removal; decide on branch protection | lx-terminology-editor (SECURITY.md in most components) | `lx-eco report` lists no such action items |
| 21 | Delete Dependabot branches without an open pull request | all | only branches with open pull requests remain |
