---
title: "Ecosystem review"
date: 2026-12-20
updated: 2026-12-25
tags: [maintenance, review]
---

> [!info] Regenerated daily
> A scheduled agent rewrites this page every day at about 03:00 Berlin time
> from the GitHub API, PyPI and the component repositories, and opens or updates
> a pull request against `prototype`. Edit the sources it reads, not this page;
> the weekly `ecosystem-health` issue and [[maintenance/recurring-tasks|Recurring tasks]]
> remain the to-do lists. Git history keeps earlier reviews.

## Summary (2026-12-25)

No pull request was merged in any component on 24 Dec. The 24 Dec promotion
passed in all six components that use it. The new problem is endoreg-db: its
main CI job now fails on every commit, although the code did not change.

1. **endoreg-db CI is red because review dates have passed.** The dead-code
   baseline has 16 accepted findings that were due for review by 23 Dec, so the
   scheduled run on `main` failed on 24 Dec. Both entries of the
   quality-boundary baseline were due by 24 Dec and fail from today as well. The
   same files are on `prototype`. Every new run fails until a maintainer
   reviews the entries, so older green results on open pull requests no longer
   count.
2. **endoreg-db 2.0.3 is still stuck on `prototype`.** Promotion skips its
   commit because of a failed nightly job. The baseline review (point 1) must be
   merged first. That commit then also unblocks the promotion. To prevent a
   repeat, add `state-nightly` to `ignore-checks` in the promotion workflow.
3. **lx-annotate 1.9.8 is not on PyPI.** #129 and #130 (release 1.9.9) replace
   it. Both are green and wait for a merge. The newest version on PyPI is 1.9.7.
4. **lx-anonymizer is blocked by missing macOS runners.** The required macOS
   arm64 job was cancelled on `prototype` and on #56 on 23 Dec and has not been
   re-run. Promotion and #56 cannot continue without it.
5. **The python-jose advisory is still open downstream.** lx-annotate and lx-ai
   install the package through endoreg-db 2.0.2. They need 2.0.3 on PyPI.

## Components

| Component | Latest release (PyPI) | Hub pin | CI on `main` | Daily promotion (24 Dec) | Open PRs (Dependabot) | Branches |
|---|---|---|---|---|---|---|
| lx-data-models | 0.9.4 (CI, 18 Dec) | v0.9.4 | green | green | 0 (0) | 14 |
| lx-anonymizer | 1.1.7 (manual, 18 Dec) | v1.1.7 | Release workflow red | green, newest commit skipped | 2 (1) | 23 |
| lx-report-generator | 0.1.3 (CI, 23 Dec) | v0.1.2, behind | green | green | 2 (2) | 9 |
| lx-terminology-editor | none | untagged commit | no CI | n/a (default branch `init`) | 2 (1) | 8 |
| endoreg-db | 2.0.2 (CI, 21 Dec) | v2.0.1, behind | red since 24 Dec; nightly red | green, 2.0.3 skipped | 11 (8) | 24 |
| lx-ai | 0.1.5 as `lx-ai-module` (manual, 11 Dec) | v0.1.4 | red (old `main`) | not active yet | 5 (1) | 15 |
| lx-annotate | 1.9.7 (manual, 21 Dec); tag v1.9.8 not published | v1.9.6, behind | current commit green on `prototype`; last run on `main` red (18 Dec) | green | 4 (0) | 22 |
| luxnix | tag v2026.12.17 | v2026.12.17 | green | green | 0 (0) | 20 |

"Manual" means that PyPI holds no provenance from a CI publish run. A green
promotion means that the job succeeded; it can still skip commits that are not
fully tested. The Dependabot pull requests target `prototype`, except lx-ai #4
(`main`) and lx-terminology-editor #5 (`init`). lx-report-parser was not
reachable from the review session.

## Changes since the previous review (24 Dec)

- **endoreg-db.** The `checks` job on `main` passed on 23 Dec and failed on
  24 Dec, because of the review dates above. The job stops at this check, so the
  test suite did not run. A local run of both checks on `prototype` today fails
  in the same way.
- **lx-annotate.** The promotion moved `main` to the newest `prototype` commit.
  It carried #106, #112 and #128. The two branches are now identical.
- **lx-report-generator.** Dependabot opened two pull requests, both green: #20
  updates the pinned commit of the hub's promotion workflow, and #21 updates
  `windows-sys` from 0.61 to 0.101. The Python update job failed because its
  container image was missing on the runner, not because of the repository.
- **No change** in luxnix, lx-data-models, lx-anonymizer, lx-terminology-editor
  and lx-ai. There are no new releases or tags.
- **Totals without lx-ai.** Open pull requests rose from 19 to 21 and branches
  from 118 to 120. 42 branches including lx-ai belong to Dependabot, but only 13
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
- **endoreg-db nightly.** The 24 Dec run on `main` is red for the same reasons
  as before. `cargo audit` reports two advisories in pyo3 0.22.6, which needs
  0.29 or later. `cargo deny` has no config file and rejects the licences.
  Clippy stops at two deprecated rustls calls in the hub gateway. It may report
  more once they are fixed.
- **endoreg-db pull requests.** No pull request has run since 23 Dec. The last
  results of #342, #344, #345, #346 and #332 are green, but a new run would fail
  on the baselines. #351 (121 updates) fails with 193 type errors, #336 with 34
  and the draft #349 with one. #347 does not compile. #329 and #331 also fail;
  #344 covers the same updates.
- **lx-annotate.** All jobs that ran on the current commit are green. They ran on
  `prototype`; the last CI/CD run started on `main` is from 18 Dec and is red.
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
  entry without a URL. The hub's own daily review commits make the pinned
  workflow commit look outdated, so pull requests like lx-report-generator #20
  can return although the promotion workflow itself did not change.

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
| 2 | Add `state-nightly` to `ignore-checks` in the promotion workflow, in the same pull request | endoreg-db | promotion moves 2.0.3 to `main` |
| 3 | Tag 2.0.3; then update the pin and locks | endoreg-db, then lx-annotate and lx-ai | no lock contains python-jose; lx-ai security workflow green |
| 4 | Merge #129 and #130, tag 1.9.9, then merge `main` back with a merge commit | lx-annotate | 1.9.9 is on PyPI with CI provenance; `prototype` is 0 commits behind |
| 5 | Re-run the macOS arm64 job; if it keeps failing, make it optional for pull requests | lx-anonymizer | CI green on `prototype`; #56 merged |
| 6 | Register the trusted publisher on PyPI | PyPI, lx-anonymizer | next release has CI provenance |
| 7 | Update pyo3, add `deny.toml`, fix Clippy | endoreg-db | `state-nightly` green |
| 8 | Merge the green Python update #125 | lx-annotate | merged; CI green on `prototype` |
| 9 | Review #20 and #6 | lx-ai, lx-terminology-editor | both merged |
| 10 | Review the Dependabot pull requests #20 and #21 | lx-report-generator | both merged or closed |
| 11 | Update the lx-annotate flake input; move the wheel to 1.9.9 once it is on PyPI | luxnix | lock and wheel match the newest lx-annotate release |
| 12 | Mirror the `winapps` input or make it optional | luxnix | evaluation passes without the external server |
| 13 | Move the hub pins of endoreg-db, lx-annotate and lx-report-generator to their newest tags; move the lx-ai pin once a tag without the broken submodule entry exists | hub, lx-ai | no pin is behind; hub Dependabot jobs pass |
| 14 | Protect the branches and start daily promotion | lx-ai | `main` contains `prototype` |
| 15 | Pin torch and torchvision to endoreg-db's versions | lx-annotate | `uv lock --check` passes |
| 16 | Replace `/home/admin` paths | all | count is 0; docs check set to `internal: error` |
| 17 | Add dependabot.yml, SECURITY.md and a licence; promote the build-output removal; decide on branch protection | lx-terminology-editor (SECURITY.md in most components) | `lx-eco report` lists no such action items |
| 18 | Delete Dependabot branches without an open pull request | all | only branches with open pull requests remain |
