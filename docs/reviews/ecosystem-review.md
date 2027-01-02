---
title: "Ecosystem review"
date: 2026-12-20
updated: 2027-01-02
tags: [maintenance, review]
---

> [!info] Regenerated daily
> A scheduled agent rewrites this page every day at about 03:00 Berlin time
> from the GitHub API, PyPI and the component repositories, and opens or updates
> a pull request against `prototype`. Edit the sources it reads, not this page;
> the weekly `ecosystem-health` issue and [[maintenance/recurring-tasks|Recurring tasks]]
> remain the to-do lists. Git history keeps earlier reviews.

## Summary (2027-01-02)

All promotions and nightly checks are green. No release was published since the
last review. Most of the new work is in endoreg-db.

1. **The endoreg-db nightly job passes with the new encryption libraries.** The
   1 Jan run was the first one on the current `main`.
2. **The hub's first monthly lockfile job ran out of time.** It compiled devenv
   from source and stopped after 30 minutes, so it opened no pull request. The
   next scheduled run is on 1 February and can fail in the same way without a
   fix.
3. **endoreg-db #377 makes the Django 6.1 update possible.** It fixes the nine
   tests that failed in #371. Its checks had not finished at review time.
4. **lx-anonymizer does not work with RapidOCR 3.9 or later.** #69 describes and
   fixes this. Normal frame recognition falls back to Tesseract. endoreg-db and
   lx-annotate lock the older 3.8.3 and are not affected.
5. **Two fixes still wait for a release.** lx-annotate without python-jose is on
   `main` but not on PyPI. The next endoreg-db release changes the encryption
   libraries. First test that it opens files encrypted with the current version.

## Components

| Component | Latest release (PyPI) | Hub pin | CI on `main` | Daily promotion (1 Jan) | Open PRs (Dependabot) | Branches |
|---|---|---|---|---|---|---|
| lx-data-models | 0.9.4 (CI, 18 Dec) | v0.9.4 | green | green | 0 (0) | 14 |
| lx-anonymizer | 1.1.7 (manual, 18 Dec) | v1.1.7 | current commit green; Release workflow red (18 Dec) | green | 3 (2) | 28 |
| lx-report-generator | 0.1.3 (CI, 23 Dec) | v0.1.2, behind | green | green | 3 (3) | 11 |
| lx-terminology-editor | none | untagged commit | no CI (green on `prototype`) | n/a (default branch `init`) | 0 (0) | 7 |
| endoreg-db | 2.0.3 (CI, 30 Dec) | v2.0.1, behind | green, including the nightly job | green | 14 (11) | 33 |
| lx-ai | 0.1.5 as `lx-ai-module` (manual, 11 Dec) | untagged commit | red (old `main`) | not active yet | 1 (0) | 14 |
| lx-annotate | 1.9.9 (CI, 29 Dec) | v1.9.6, behind | required checks green; last run started on `main` red (18 Dec) | green | 3 (2) | 29 |
| luxnix | tag v2026.12.17 | v2026.12.17 | green | green | 0 (0) | 26 |

"Manual" means that PyPI holds no provenance from a CI publish run. A green
promotion means that the job succeeded; it can still skip commits that are not
fully tested. All open Dependabot pull requests target `prototype`.
lx-report-parser was not reachable from the review session.

## Changes since the previous review (1 Jan)

- **Promotion.** The jobs ran at about 13:45 to 14:00 Berlin time and all
  succeeded. No component had anything to promote. endoreg-db `prototype` is now
  ahead of `main` again, because #376 was merged after the run.
- **endoreg-db.** #376 is merged. It adopts the first batch of the ruff 0.17
  default rules. #377 (Django 6.1) and #378 (the next ruff batch) are new. #374
  is green after a new run.
- **lx-anonymizer.** #69 is new and green.
- **Hub.** The lockfile maintenance job was cancelled by its time limit.
- **No change** in luxnix, lx-annotate, lx-data-models, lx-terminology-editor,
  lx-report-generator and lx-ai.
- **Totals without lx-ai.** Open pull requests rose from 21 to 23. Branches rose
  from 146 to 148. 67 branches including lx-ai belong to Dependabot, and only 18
  of them have an open pull request.

## Dependencies

| Consumer (`main`) | lx-dtypes | lx-anonymizer | endoreg-db | torch | transformers |
|---|---|---|---|---|---|
| lx-annotate 1.9.9 | `==0.9.4` | `[gpu]==1.1.7` | `[gpu,training]==2.0.3` (the 1.9.9 release has `==2.0.2`) | `>=2.0.0` (torchaudio `==2.11.0`) | `==4.45.0` |
| endoreg-db 2.0.3 | `==0.9.4` | `==1.1.7` | n/a | `==2.11.0` | `==4.45.0` |
| lx-anonymizer 1.1.7 | `>=0.9.4` | n/a | n/a | `>=2.5.1` (extras) | `==4.45.0` (extras) |
| lx-ai (`prototype`) | `==0.9.4` | n/a | `==2.0.2` | `==2.11.0` | n/a |
| lx-terminology-editor | `>=0.9.0` (`>=0.9.4` on `prototype`) | n/a | n/a | n/a | n/a |

- The pins of lx-dtypes and lx-anonymizer agree. lx-ai is one endoreg-db release
  behind.
- lx-ai `main` still pins endoreg-db 0.9.0.0 and torch 2.5.1. Only `prototype`
  is current.
- lx-annotate allows `torch>=2.0.0` and `torchvision>=0.15.0`, while endoreg-db
  pins `torch==2.11.0` and `torchvision==0.26.0`. Pin the same versions.
- `transformers` is held at 4.45.0. Plan the move to version 5 as its own change.
- luxnix's flake still locks lx-annotate at a 12 November commit (`edf4e1c`).
  The default wheel is 1.9.9 on `main` and `prototype`.

## CI/CD

- **endoreg-db nightly.** `state-nightly` is green on `main`. Do not start it by
  hand on `prototype`: a failed result there makes the promotion skip the commit.
- **endoreg-db baselines.** The checks fail once a `review_after` date is in the
  past. Two dead-code entries are due on 22 Jan 2027 and the others on
  29 Jan 2027. CI turns red again after these days without a review.
- **endoreg-db pull requests.** #377 replaces #371 and contains the same updates
  except RapidOCR, which stays at 3.8.3. Close #371 after #377 is merged. The
  checks of #377 and #378 were still running at review time. Ten Dependabot pull
  requests are green and have no conflicts. The draft #349 has not changed since
  22 Dec, still fails and now conflicts with `prototype`.
- **Hugging Face downloads.** Some endoreg-db tests request a model from Hugging
  Face. #374 failed with "too many requests" and passed on the next run. This can
  hit any pull request.
- **Promotion workflow updates.** endoreg-db #365 and lx-report-generator #23
  only move the pinned hub commit. The pinned workflow file is the same in both
  commits. Every merge into the hub can trigger such updates.
- **lx-annotate.** `main` is green, including the wheel test and the Nix image.
  #159 (cryptography 51) is green. #137 (vue-router 5) cannot be installed,
  because it expects vite 7 or later. The draft #126 fails in the frontend tests
  and the wheel build, and depends on endoreg-db #349.
- **luxnix.** All workflows are green on `main` and `prototype`. The `winapps`
  input still depends on one external server. Issue #264 (activation script) is
  open.
- **lx-anonymizer.** #60 and #63 are green but need a test on real media. #69
  sets the RapidOCR model type, which version 3.9 and later need. The lock has
  3.10.1 and the package allows `>=3.8.1`. CI does not install RapidOCR, so it
  cannot find this kind of error.
- **Hub lockfile maintenance.** The job installs devenv, but Nix ignores the
  devenv binary cache because the runner does not trust it. Accept the cache in
  the workflow, then start the job by hand.
- **lx-ai.** The draft #19 is green. `main` fails its old lint workflow. The
  advisory for python-jose is
  [GHSA-3qf3-8w2g-rqmx](https://github.com/advisories/GHSA-3qf3-8w2g-rqmx).
- **Trusted publishing.** The lx-anonymizer publisher on PyPI is still
  unverified. Its last release run failed on 18 Dec, and there was no release
  since then.
- **Dependabot jobs.** Python (`uv`) jobs failed on 31 Dec in endoreg-db and
  lx-report-generator. Some new versions conflict with pinned packages or with
  the supported Python versions: twine 7 needs Python 3.10, and
  lx-report-generator supports 3.8. The jobs still open pull requests for the
  other packages. The hub jobs are unverified until the next weekly run on
  Monday, 4 Jan.

## Documentation

- 119 Markdown and YAML files on `main` still point to `/home/admin/...` paths
  (lx-annotate 47, endoreg-db 34, luxnix 20, lx-anonymizer 14,
  lx-data-models 4), plus one in lx-ai. Host details belong in the private docs
  vault ([[decisions/0004-host-details-in-private-vault|ADR 0004]]).
- 208 feature-tracking files on `main`: lx-annotate 82, endoreg-db 81,
  luxnix 30, lx-anonymizer 15.
- The shared docs check is on `main` in every component except lx-ai and
  lx-terminology-editor. lx-terminology-editor has it on `prototype`.
- Only lx-data-models has a SECURITY.md on `main`. lx-ai has SECURITY.md and
  BRANCHING.md on `prototype` only.
- lx-terminology-editor still has no licence, SECURITY.md or dependabot.yml. Its
  build output is removed on `prototype`, but not on `init` or `main`.

## Next steps

| # | Step | Where | Done when |
|---|---|---|---|
| 1 | **Done (1 Jan):** check the nightly run on the new `main` | endoreg-db | `state-nightly` passed with the new encryption libraries |
| 2 | **Done (2 Jan):** review #376; run #374 again | endoreg-db | #376 merged, #374 green |
| 3 | Use the devenv binary cache in the lockfile job, then run it by hand | hub | the job opens a pull request |
| 4 | Merge #377 when it is green, then close #371 | endoreg-db | Django 6.1 is on `prototype` |
| 5 | Review #378 and the ten green Dependabot pull requests | endoreg-db | each one is merged or closed |
| 6 | Review #69 and include it in the next release | lx-anonymizer | a release starts RapidOCR 3.9 or later |
| 7 | Test opening files that were encrypted with 2.0.3 or older | endoreg-db | test passes before the next release reaches a real host |
| 8 | Cache the Hugging Face model in CI or replace the download in the tests | endoreg-db | tests pass without access to Hugging Face |
| 9 | Move to endoreg-db 2.0.3 | lx-ai | the lock has no python-jose |
| 10 | Release a version with endoreg-db 2.0.3 | lx-annotate | release on PyPI without python-jose |
| 11 | Review #159; close #137 until vite 7 is in use | lx-annotate | each one is merged or closed |
| 12 | Review #23 to #25 | lx-report-generator | each one is merged or closed |
| 13 | Test OpenCV 5 (#63) and PyMuPDF 2 (#60) on real media | lx-anonymizer | each one is merged or closed |
| 14 | Register the trusted publisher on PyPI | PyPI, lx-anonymizer | next release has CI provenance |
| 15 | Activate 1.9.9 on the hosts; update the lx-annotate flake input | luxnix | hosts run 1.9.9; the lock matches the newest release |
| 16 | Review the dead-code entries that are due by 22 Jan | endoreg-db | no entry expires before the next review |
| 17 | Mirror the `winapps` input or make it optional | luxnix | evaluation passes without the external server |
| 18 | Move the hub pins of endoreg-db, lx-annotate and lx-report-generator to their newest tags; tag lx-ai and pin the tag | hub, lx-ai | no pin is behind; hub Dependabot jobs pass |
| 19 | Protect the branches, update the pinned promotion workflow commit and start daily promotion | lx-ai | `main` contains `prototype` |
| 20 | Pin torch and torchvision to endoreg-db's versions | lx-annotate | `uv lock --check` passes |
| 21 | Replace `/home/admin` paths | all | count is 0; docs check set to `internal: error` |
| 22 | Add dependabot.yml, SECURITY.md and a licence; promote the build-output removal; decide on branch protection | lx-terminology-editor (SECURITY.md in most components) | `lx-eco report` lists no such action items |
| 23 | Delete Dependabot branches without an open pull request | all | only branches with open pull requests remain |
