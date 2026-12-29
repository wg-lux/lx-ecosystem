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

## Summary (2026-12-29)

No pull request was merged and nothing was released in any component from
25 to 28 Dec. The change is the weekly Dependabot run on Monday, 28 Dec. It
opened 29 pull requests and closed 3 old ones. The daily promotion passed in all
six components that use it.

1. **endoreg-db CI is still red because review dates have passed.** Both quality
   baselines contain accepted findings that were due for review by 23 and 24 Dec.
   Every new run fails, on `main` and on pull requests, until a maintainer
   reviews the entries.
2. **Failed Dependabot jobs now also block the promotion.** GitHub attaches the
   result of a Dependabot job to the newest `prototype` commit as a check. The
   promotion skips a commit with any failed check. Since 28 Dec this affects
   lx-anonymizer and endoreg-db. Both were already skipped for other reasons, so
   fixing only those is no longer enough for the same commit.
3. **endoreg-db 2.0.3 is still stuck on `prototype`.** The baseline review
   (point 1) creates a new commit, and that commit can be promoted.
4. **lx-annotate 1.9.8 is not on PyPI.** #129 and #130 (release 1.9.9) replace
   it. Both are green and wait for a merge. The newest version on PyPI is 1.9.7.
5. **lx-anonymizer still needs a macOS run.** Runners are available again, but
   not reliably: on 28 Dec the macOS arm64 job passed on four pull requests and
   was cancelled on three. The job on #56 has not been re-run since 23 Dec.
6. **The python-jose advisory is still open downstream.** lx-annotate and lx-ai
   install the package through endoreg-db 2.0.2. They need 2.0.3 on PyPI.

## Components

| Component | Latest release (PyPI) | Hub pin | CI on `main` | Daily promotion (28 Dec) | Open PRs (Dependabot) | Branches |
|---|---|---|---|---|---|---|
| lx-data-models | 0.9.4 (CI, 18 Dec) | v0.9.4 | green | green | 0 (0) | 14 |
| lx-anonymizer | 1.1.7 (manual, 18 Dec) | v1.1.7 | Release workflow red | green, newest commit skipped | 9 (8) | 30 |
| lx-report-generator | 0.1.3 (CI, 23 Dec) | v0.1.2, behind | green | green | 2 (2) | 9 |
| lx-terminology-editor | none | untagged commit | no CI | n/a (default branch `init`) | 2 (1) | 8 |
| endoreg-db | 2.0.2 (CI, 21 Dec) | v2.0.1, behind | red since 24 Dec; nightly red | green, 2.0.3 skipped | 11 (8) | 24 |
| lx-ai | 0.1.5 as `lx-ai-module` (manual, 11 Dec) | v0.1.4 | red (old `main`) | not active yet | 5 (1) | 15 |
| lx-annotate | 1.9.7 (manual, 21 Dec); tag v1.9.8 not published | v1.9.6, behind | current commit green on `prototype`; last run on `main` red (18 Dec) | green | 16 (12) | 34 |
| luxnix | tag v2026.12.17 | v2026.12.17 | green | green | 7 (7) | 27 |

"Manual" means that PyPI holds no provenance from a CI publish run. A green
promotion means that the job succeeded; it can still skip commits that are not
fully tested. The Dependabot pull requests target `prototype`, except lx-ai #4
(`main`) and lx-terminology-editor #5 (`init`). lx-report-parser was not
reachable from the review session.

## Changes since the previous review (25 Dec)

- **Dependabot.** New pull requests: lx-annotate 12, luxnix 7, lx-anonymizer 7
  and endoreg-db 3. In endoreg-db, #352, #353 and #354 replace #345, #346 and
  #351. 15 of the 29 are green (see CI/CD).
- **lx-anonymizer and endoreg-db.** The newest `prototype` commit has a second
  failed check, from the Dependabot job for Python packages.
- **No other change.** `main` and `prototype` point to the same commits as on
  25 Dec in every component. There are no new releases or tags, and no
  maintainer pull request was updated.
- **Totals without lx-ai.** Open pull requests rose from 21 to 47 and branches
  from 120 to 146. 68 branches including lx-ai belong to Dependabot, and 39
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

- **endoreg-db baselines.** `scripts/check_dead_code.py` and
  `scripts/check_quality_boundaries.py` fail once a `review_after` date is in the
  past. The counts and fingerprints of the quality-boundary baseline still match,
  so only the review is missing. The next dates in the dead-code baseline are
  22 Jan 2027.
- **endoreg-db nightly.** The 28 Dec run on `main` is red for the same reasons
  as before. `cargo audit` reports two advisories in pyo3 0.22.6, which needs
  0.29 or later. `cargo deny` has no config file and rejects the licences.
  Clippy stops at two deprecated rustls calls in the hub gateway. It may report
  more once they are fixed.
- **endoreg-db pull requests.** #352 and #353 fail on the expired baselines.
  #354 (127 updates) stops earlier, with 193 type errors. The last results of
  #342, #344 and #332 are green, but they are from 21 Dec and a new run would
  fail on the baselines. #336 fails with 34 type errors and the draft #349 with
  one. #347 does not compile. #329 and #331 also fail; #344 covers the same
  updates.
- **lx-annotate.** The current commit has no failed CI job. Its jobs ran on
  `prototype`; the last CI/CD run started on `main` is from 18 Dec and is red.
- **lx-annotate Dependabot pull requests.** Green: #131, #132, #139, #140, #141
  and #142. #133 to #136 fail only in the Nix image job, because the
  `npmDepsHash` value must be updated with the npm lock file. #137 (vue-router 5)
  cannot be installed, because it expects vite 7 or later. #138 (30 Python
  updates) fails with 332 lint errors from new default rules in ruff 0.17. It
  also moves torchaudio to 2.11.1, which does not load with torch 2.11.0. Prefer
  #125, which handles both points.
- **luxnix.** All workflows are green on `main`. Of the new pull requests, #249,
  #251, #252, #254 and #255 are green. #250 fails because the test run cannot
  load a pytest plugin of the new `platformdirs`, and because ruff no longer
  matches the locked quality policy. #253 fails because mypy no longer matches
  that policy. The `winapps` input still depends on one external server.
- **lx-anonymizer.** #58, #60, #62 and #63 are green. #57, #59 and #61 miss only
  the cancelled macOS arm64 job, like #56. #44 (ndarray 0.17) does not compile.
- **lx-ai.** #19 and #20 are green. The last security run on `prototype`
  (21 Dec) failed on the python-jose advisory
  ([GHSA-3qf3-8w2g-rqmx](https://github.com/advisories/GHSA-3qf3-8w2g-rqmx)).
  `main` fails its old lint workflow.
- **Trusted publishing.** According to #129, PyPI already knows `publish.yml`
  for lx-annotate (unverified until 1.9.9 is published). The lx-anonymizer
  publisher is still missing; its last release run failed on 18 Dec.
- **Dependabot jobs.** On 28 Dec the Python (`uv`) jobs failed in endoreg-db,
  lx-annotate, lx-anonymizer, lx-data-models and lx-ai, mostly because some new
  versions conflict with pinned packages. They still open pull requests for the
  other packages. In lx-annotate the npm job failed too. All three hub jobs
  failed again. They cannot clone the pinned lx-ai commit, which contains a
  submodule entry without a URL.
- **Promotion and Dependabot.** `reusable-promote.yml` has an `ignore-checks`
  input, but no component sets it for `Dependabot`. A default in the hub workflow
  fixes this for all components once they use the new commit. lx-annotate and
  lx-data-models have the same failed check, but `main` and `prototype` are
  identical there, so nothing is blocked today.
- **Pin updates without content.** luxnix #249, lx-annotate #132, lx-anonymizer
  #57, part of endoreg-db #352 and lx-report-generator #20 only update the pinned
  commit of the hub's promotion workflow. The workflow file did not change
  between the old and the new commit. Merge them after the `Dependabot` default
  is in the hub, so that one round of updates carries the fix.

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
| 1 | Review the expired entries in `quality/dead_code_baseline.yml` and `quality/quality_boundary_baseline.yml`; remove dead code or set new review dates | endoreg-db | `checks` is green on `prototype` |
| 2 | Ignore the `Dependabot` check by default in `reusable-promote.yml`; then update the pinned commit in the components | hub, then all with promotion | a failed Dependabot job no longer makes the promotion skip a commit |
| 3 | Add `state-nightly` to `ignore-checks` in the promotion workflow, in the same pull request as step 1 | endoreg-db | promotion moves 2.0.3 to `main` |
| 4 | Tag 2.0.3; then update the pin and locks | endoreg-db, then lx-annotate and lx-ai | no lock contains python-jose; lx-ai security workflow green |
| 5 | Merge #129 and #130, tag 1.9.9, then merge `main` back with a merge commit | lx-annotate | 1.9.9 is on PyPI with CI provenance; `prototype` is 0 commits behind |
| 6 | Re-run the macOS arm64 job on #56 and merge it; if the job keeps being cancelled, make it optional for pull requests | lx-anonymizer | #56 merged; promotion moves `prototype` to `main` |
| 7 | Register the trusted publisher on PyPI | PyPI, lx-anonymizer | next release has CI provenance |
| 8 | Update pyo3, add `deny.toml`, fix Clippy | endoreg-db | `state-nightly` green |
| 9 | Merge the green Python update #125, then close or rebase #138; keep torchaudio out of the Dependabot group | lx-annotate | #125 merged; CI green on `prototype` |
| 10 | Go through the new Dependabot pull requests: merge the green ones, update `npmDepsHash` for #133 to #136, close #137 until vite 7 is in use | lx-annotate, luxnix, lx-anonymizer, endoreg-db | each one is merged or closed |
| 11 | Review #20 and #6 | lx-ai, lx-terminology-editor | both merged |
| 12 | Review the Dependabot pull requests #20 and #21 | lx-report-generator | both merged or closed |
| 13 | Update the lx-annotate flake input; move the wheel to 1.9.9 once it is on PyPI | luxnix | lock and wheel match the newest lx-annotate release |
| 14 | Mirror the `winapps` input or make it optional | luxnix | evaluation passes without the external server |
| 15 | Move the hub pins of endoreg-db, lx-annotate and lx-report-generator to their newest tags; move the lx-ai pin once a tag without the broken submodule entry exists | hub, lx-ai | no pin is behind; hub Dependabot jobs pass |
| 16 | Protect the branches and start daily promotion | lx-ai | `main` contains `prototype` |
| 17 | Pin torch and torchvision to endoreg-db's versions | lx-annotate | `uv lock --check` passes |
| 18 | Replace `/home/admin` paths | all | count is 0; docs check set to `internal: error` |
| 19 | Add dependabot.yml, SECURITY.md and a licence; promote the build-output removal; decide on branch protection | lx-terminology-editor (SECURITY.md in most components) | `lx-eco report` lists no such action items |
| 20 | Delete Dependabot branches without an open pull request | all | only branches with open pull requests remain |
