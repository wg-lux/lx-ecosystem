---
title: "Ecosystem review"
date: 2026-12-20
updated: 2027-01-01
tags: [maintenance, review]
---

> [!info] Regenerated daily
> A scheduled agent rewrites this page every day at about 03:00 Berlin time
> from the GitHub API, PyPI and the component repositories, and opens or updates
> a pull request against `prototype`. Edit the sources it reads, not this page;
> the weekly `ecosystem-health` issue and [[maintenance/recurring-tasks|Recurring tasks]]
> remain the to-do lists. Git history keeps earlier reviews.

## Summary (2027-01-01)

Every `main` branch with daily promotion now equals its `prototype`. No release
was published since the last review.

1. **Promotion is complete.** On 31 Dec it moved `main` in endoreg-db,
   lx-annotate and lx-anonymizer. The other components had nothing to promote.
2. **The endoreg-db nightly job is green.** The 31 Dec run passed on the commit
   of release 2.0.3. The newer `main`, with the changed encryption libraries,
   has not had a nightly run yet.
3. **endoreg-db has 11 new Dependabot pull requests.** Nine are green. #371 fails
   because of Django 6.1. #374 fails because Hugging Face refused downloads, so
   it only needs a new run.
4. **Two fixes still wait for a release.** lx-annotate without python-jose is on
   `main` but not on PyPI. The next endoreg-db release changes the encryption
   libraries. First test that it opens files encrypted with the current version.
5. **lx-ai still locks python-jose.** It uses endoreg-db 2.0.2. Its security
   workflow is green on `prototype`, but runs after a push do not fail on known
   vulnerabilities.

## Components

| Component | Latest release (PyPI) | Hub pin | CI on `main` | Daily promotion (31 Dec) | Open PRs (Dependabot) | Branches |
|---|---|---|---|---|---|---|
| lx-data-models | 0.9.4 (CI, 18 Dec) | v0.9.4 | green | green | 0 (0) | 14 |
| lx-anonymizer | 1.1.7 (manual, 18 Dec) | v1.1.7 | current commit green; Release workflow red (18 Dec) | green | 2 (2) | 27 |
| lx-report-generator | 0.1.3 (CI, 23 Dec) | v0.1.2, behind | green | green | 3 (3) | 11 |
| lx-terminology-editor | none | untagged commit | no CI (green on `prototype`) | n/a (default branch `init`) | 0 (0) | 7 |
| endoreg-db | 2.0.3 (CI, 30 Dec) | v2.0.1, behind | green; nightly unverified on the newest commit | green | 13 (11) | 32 |
| lx-ai | 0.1.5 as `lx-ai-module` (manual, 11 Dec) | untagged commit | red (old `main`) | not active yet | 1 (0) | 14 |
| lx-annotate | 1.9.9 (CI, 29 Dec) | v1.9.6, behind | required checks green; last run started on `main` red (18 Dec) | green | 3 (2) | 29 |
| luxnix | tag v2026.12.17 | v2026.12.17 | green | green | 0 (0) | 26 |

"Manual" means that PyPI holds no provenance from a CI publish run. A green
promotion means that the job succeeded; it can still skip commits that are not
fully tested. All open Dependabot pull requests target `prototype`.
lx-report-parser was not reachable from the review session.

## Changes since the previous review (31 Dec)

- **Promotion.** The jobs ran at about 13:15 to 13:30 Berlin time and all
  succeeded.
- **endoreg-db.** Dependabot opened #365 to #375 and closed #364, which #371
  replaces. #336 is closed without a merge. #376 is new: it adopts the first
  batch of the ruff 0.17 default rules and is green.
- **lx-annotate.** #161 is merged. It combines the npm updates #151 to #154 and
  sets the new `npmDepsHash`. #157 (PyMuPDF 1.28) is merged too.
- **lx-anonymizer.** #44 (ndarray 0.17) is closed without a merge.
- **lx-terminology-editor.** #6 is merged into `prototype`. The package now has
  tests and a build in CI, and requires lx-dtypes 0.9.4 or newer.
- **lx-ai.** #20 is merged into `prototype`. It pins lx-dtypes 0.9.4.
- **lx-report-generator.** Dependabot opened #23, #24 and #25. All are green.
- **No change** in lx-data-models and luxnix.
- **Totals without lx-ai.** Open pull requests rose from 15 to 21. Branches rose
  from 137 to 146. 67 branches including lx-ai belong to Dependabot, and only 18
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

- **endoreg-db nightly.** The next scheduled run is the first one on the new
  `main`. Do not start it by hand on `prototype`: a failed result there makes the
  promotion skip the commit.
- **endoreg-db baselines.** The checks fail once a `review_after` date is in the
  past. Two dead-code entries are due on 22 Jan 2027 and the others on
  29 Jan 2027. CI turns red again after these days without a review.
- **endoreg-db pull requests.** #371 updates 31 packages and fails 9 tests.
  Django 6.1 reads `from_db.__func__`, which the mocks in these tests do not
  have. All 13 errors in #374 (pytest-postgresql 11) are "too many requests"
  answers from Hugging Face. These tests request a model from there, so this can
  hit any pull request. The draft #349 has not changed since 22 Dec and still
  fails.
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
- **lx-anonymizer.** #60 and #63 are green but need a test on real media.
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
  other packages. The hub jobs are unverified until the next weekly run.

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
| 1 | **Done (31 Dec):** get a green nightly run on `main` | endoreg-db | `state-nightly` passed on the 2.0.3 commit |
| 2 | **Done (31 Dec):** combine #151 to #154 with a new `npmDepsHash`; merge #157 | lx-annotate | #161 and #157 merged |
| 3 | **Done (31 Dec):** review #6 | lx-terminology-editor | merged into `prototype` |
| 4 | **Done (31 Dec):** review #20 | lx-ai | merged into `prototype` |
| 5 | Check the nightly run on the new `main` | endoreg-db | `state-nightly` is green with the new encryption libraries |
| 6 | Test opening files that were encrypted with 2.0.3 or older | endoreg-db | test passes before the next release reaches a real host |
| 7 | Review #376 and the nine green Dependabot pull requests; run #374 again | endoreg-db | each one is merged or closed |
| 8 | Adapt the mocks to Django 6.1, then merge #371 | endoreg-db | #371 is green and merged |
| 9 | Cache the Hugging Face model in CI or replace the download in the tests | endoreg-db | tests pass without access to Hugging Face |
| 10 | Move to endoreg-db 2.0.3 | lx-ai | the lock has no python-jose |
| 11 | Release a version with endoreg-db 2.0.3 | lx-annotate | release on PyPI without python-jose |
| 12 | Review #159; close #137 until vite 7 is in use | lx-annotate | each one is merged or closed |
| 13 | Review #23 to #25 | lx-report-generator | each one is merged or closed |
| 14 | Test OpenCV 5 (#63) and PyMuPDF 2 (#60) on real media | lx-anonymizer | each one is merged or closed |
| 15 | Register the trusted publisher on PyPI | PyPI, lx-anonymizer | next release has CI provenance |
| 16 | Activate 1.9.9 on the hosts; update the lx-annotate flake input | luxnix | hosts run 1.9.9; the lock matches the newest release |
| 17 | Review the dead-code entries that are due by 22 Jan | endoreg-db | no entry expires before the next review |
| 18 | Mirror the `winapps` input or make it optional | luxnix | evaluation passes without the external server |
| 19 | Move the hub pins of endoreg-db, lx-annotate and lx-report-generator to their newest tags; tag lx-ai and pin the tag | hub, lx-ai | no pin is behind; hub Dependabot jobs pass |
| 20 | Protect the branches, update the pinned promotion workflow commit and start daily promotion | lx-ai | `main` contains `prototype` |
| 21 | Pin torch and torchvision to endoreg-db's versions | lx-annotate | `uv lock --check` passes |
| 22 | Replace `/home/admin` paths | all | count is 0; docs check set to `internal: error` |
| 23 | Add dependabot.yml, SECURITY.md and a licence; promote the build-output removal; decide on branch protection | lx-terminology-editor (SECURITY.md in most components) | `lx-eco report` lists no such action items |
| 24 | Delete Dependabot branches without an open pull request | all | only branches with open pull requests remain |
