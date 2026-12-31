---
title: "Ecosystem review"
date: 2026-12-20
updated: 2026-12-31
tags: [maintenance, review]
---

> [!info] Regenerated daily
> A scheduled agent rewrites this page every day at about 03:00 Berlin time
> from the GitHub API, PyPI and the component repositories, and opens or updates
> a pull request against `prototype`. Edit the sources it reads, not this page;
> the weekly `ecosystem-health` issue and [[maintenance/recurring-tasks|Recurring tasks]]
> remain the to-do lists. Git history keeps earlier reviews.

## Summary (2026-12-31)

The promotion on 30 Dec worked everywhere, and endoreg-db 2.0.3 is released.
Most open updates were merged on the same day.

1. **`main` caught up.** The daily promotion moved `main` to the newest
   `prototype` commit in every component that uses it. New merges have followed
   since then. They wait for today's promotion in endoreg-db (21 commits),
   lx-annotate (10) and lx-anonymizer (4). All three `prototype` tips are green.
2. **endoreg-db 2.0.3 is on PyPI, published by CI.** The nightly job is still
   unverified. Its last run failed, but it started about two hours before the
   fix reached `main`.
3. **The python-jose advisory is fixed in lx-annotate on `prototype`.** Users
   get the fix only with the next lx-annotate release. lx-ai still installs the
   package through endoreg-db 2.0.2.
4. **The next endoreg-db release changes the encryption libraries.** #344 is
   merged into `prototype` and is not part of 2.0.3. Before that release runs on
   a real host, test that it opens files encrypted with the current version.
5. **Four lx-annotate frontend updates fail for one reason.** #151 to #154 need
   a new `npmDepsHash` value for the Nix image. Combine them into one pull
   request.

## Components

| Component | Latest release (PyPI) | Hub pin | CI on `main` | Daily promotion (30 Dec) | Open PRs (Dependabot) | Branches |
|---|---|---|---|---|---|---|
| lx-data-models | 0.9.4 (CI, 18 Dec) | v0.9.4 | green | green | 0 (0) | 14 |
| lx-anonymizer | 1.1.7 (manual, 18 Dec) | v1.1.7 | current commit green; Release workflow red (18 Dec) | green | 3 (3) | 28 |
| lx-report-generator | 0.1.3 (CI, 23 Dec) | v0.1.2, behind | green | green | 0 (0) | 8 |
| lx-terminology-editor | none | untagged commit | no CI | n/a (default branch `init`) | 1 (0) | 7 |
| endoreg-db | 2.0.3 (CI, 30 Dec) | v2.0.1, behind | current commit green; nightly unverified | green | 3 (2) | 21 |
| lx-ai | 0.1.5 as `lx-ai-module` (manual, 11 Dec) | untagged commit | red (old `main`) | not active yet | 2 (0) | 15 |
| lx-annotate | 1.9.9 (CI, 29 Dec) | v1.9.6, behind | required checks green; last run started on `main` red (18 Dec) | green | 8 (7) | 33 |
| luxnix | tag v2026.12.17 | v2026.12.17 | green | green | 0 (0) | 26 |

"Manual" means that PyPI holds no provenance from a CI publish run. A green
promotion means that the job succeeded; it can still skip commits that are not
fully tested. All open Dependabot pull requests target `prototype`.
lx-report-parser was not reachable from the review session.

## Changes since the previous review (30 Dec)

- **Promotion.** All components with daily promotion were promoted at about
  12:50 to 13:00 Berlin time. Their `main` branches now run the workflow that
  ignores Dependabot's own jobs.
- **endoreg-db.** 2.0.3 is tagged and on PyPI. #332, #342, #344, #358 and #360
  to #363 are merged. They cover the encryption libraries, django-stubs 6.1,
  django-ninja 1.8, ruff 0.17 and the grouped Python and Rust updates. #329,
  #331, #354 and #359 are closed as replaced. Dependabot opened #364.
- **lx-annotate.** #160 is merged: it requires endoreg-db 2.0.3 and removes
  python-jose. #150, #155, #156 and #158 are merged too. Dependabot opened six
  more pull requests that are still open (#151 to #154, #157 and #159).
- **lx-anonymizer.** #61 and #67 are merged.
- **lx-terminology-editor.** #5 (sqlparse) is merged into `init`.
- **lx-ai.** The outdated pull requests #4, #13 and #15 are closed without a
  merge.
- **luxnix.** The server upgrade to NixOS 26.11 is finished (#247). Issue #264
  collects problems found in the activation script during that work.
- **No change** in lx-data-models and lx-report-generator, apart from the
  promotion.
- **Totals without lx-ai.** Open pull requests fell from 19 to 15. Branches rose
  from 131 to 137. 59 branches including lx-ai belong to Dependabot, and only 12
  of them have an open pull request.

## Dependencies

| Consumer (`main`) | lx-dtypes | lx-anonymizer | endoreg-db | torch | transformers |
|---|---|---|---|---|---|
| lx-annotate 1.9.9 | `==0.9.4` | `[gpu]==1.1.7` | `[gpu,training]==2.0.2` (`==2.0.3` on `prototype`) | `>=2.0.0` (torchaudio `==2.11.0`) | `==4.45.0` |
| endoreg-db 2.0.3 | `==0.9.4` | `==1.1.7` | n/a | `==2.11.0` | `==4.45.0` |
| lx-anonymizer 1.1.7 | `>=0.9.4` | n/a | n/a | `>=2.5.1` (extras) | `==4.45.0` (extras) |
| lx-ai (`prototype`) | `>=0.7.6` | n/a | `==2.0.2` | `==2.11.0` | n/a |
| lx-terminology-editor | `>=0.9.0` | n/a | n/a | n/a | n/a |

- The pins of lx-dtypes and lx-anonymizer agree. The lx-dtypes ranges have no
  upper bound. lx-ai is one endoreg-db release behind.
- lx-ai `main` still pins endoreg-db 0.9.0.0 and torch 2.5.1. Only `prototype`
  is current.
- lx-annotate allows `torch>=2.0.0` and `torchvision>=0.15.0`, while endoreg-db
  pins `torch==2.11.0` and `torchvision==0.26.0`. Pin the same versions.
- `transformers` is held at 4.45.0. Plan the move to version 5 as its own change.
- luxnix's flake still locks lx-annotate at a 12 November commit (`edf4e1c`).
  The default wheel is 1.9.9 on `main` and `prototype`.

## CI/CD

- **Promotion.** Every promoted `main` commit has passed its required checks.
  The lx-annotate commit also shows two failed Dependabot jobs, which the
  promotion now ignores.
- **endoreg-db nightly.** The 30 Dec run on `main` failed on the old commit. #356
  should fix it. The first real test is the next scheduled run. Do not start it
  by hand on `prototype`: a failed result there makes the promotion skip the
  commit.
- **endoreg-db baselines.** The checks fail once a `review_after` date is in the
  past. Two dead-code entries are due on 22 Jan 2027 and the others on
  29 Jan 2027. CI turns red again after these days without a review.
- **endoreg-db pull requests.** #364 updates 31 packages and fails 9 tests.
  Django 6.1 reads `from_db.__func__`, which the mocks in these tests do not
  have. #336 fails with 34 type errors and the draft #349 with one.
- **lx-annotate.** `prototype` is green, including the wheel test. #157 and #159
  are green. #151 to #154 fail only in the Nix image build. #137 (vue-router 5)
  cannot be installed, because it expects vite 7 or later. The draft #126 fails
  in the frontend tests and the wheel build, and depends on endoreg-db #349.
- **luxnix.** All workflows are green on `main` and `prototype`. The `winapps`
  input still depends on one external server.
- **lx-anonymizer.** #60 and #63 are green but need a test on real media. #44
  (ndarray 0.17) does not compile.
- **lx-ai.** #19 (draft) and #20 are green. The last security run on `prototype`
  (21 Dec) failed on the python-jose advisory
  ([GHSA-3qf3-8w2g-rqmx](https://github.com/advisories/GHSA-3qf3-8w2g-rqmx)).
  `main` fails its old lint workflow.
- **Trusted publishing.** The lx-anonymizer publisher on PyPI is still
  unverified. Its last release run failed on 18 Dec, and there was no release
  since then.
- **Dependabot jobs.** Python (`uv`) jobs failed on 30 Dec in endoreg-db and
  lx-annotate, because some new versions conflict with pinned packages. One npm
  job in lx-annotate failed too. They still open pull requests for the other
  packages. The three hub jobs last failed on 28 Dec. Hub #34 and #35 should fix
  them, which is unverified until the next weekly run.

## Documentation

- 119 Markdown and YAML files on `main` still point to `/home/admin/...` paths
  (lx-annotate 47, endoreg-db 34, luxnix 20, lx-anonymizer 14,
  lx-data-models 4), plus one in lx-ai. Host details belong in the private docs
  vault ([[decisions/0004-host-details-in-private-vault|ADR 0004]]).
- 208 feature-tracking files on `main`: lx-annotate 82, endoreg-db 81,
  luxnix 30, lx-anonymizer 15.
- The shared docs check is on `main` in every component except lx-ai and
  lx-terminology-editor.
- Only lx-data-models has a SECURITY.md on `main`. lx-ai has SECURITY.md and
  BRANCHING.md on `prototype` only.
- lx-terminology-editor still has no licence, SECURITY.md or dependabot.yml. Its
  build output is removed on `prototype`, but not on `init` or `main`.

## Next steps

| # | Step | Where | Done when |
|---|---|---|---|
| 1 | **Done (30 Dec):** promote `prototype` to `main` everywhere | all components with promotion | every `main` was moved on 30 Dec |
| 2 | **Done (30 Dec):** release 2.0.3 and use it in lx-annotate | endoreg-db, lx-annotate | 2.0.3 on PyPI; #160 merged |
| 3 | **Done (30 Dec):** merge the green updates and the encryption update #344 | endoreg-db | merged, or closed as replaced |
| 4 | **Done (30 Dec):** merge #61 and #67 | lx-anonymizer | both merged |
| 5 | Check the first nightly run on the new `main` | endoreg-db | `state-nightly` is green on `main` |
| 6 | Test opening files that were encrypted with 2.0.3 or older | endoreg-db | test passes before the next release reaches a real host |
| 7 | Combine #151 to #154 and update `npmDepsHash`; review #157 and #159 | lx-annotate | each one is merged or closed |
| 8 | Adapt the mocks to Django 6.1, then merge #364 | endoreg-db | #364 is green and merged |
| 9 | Move to endoreg-db 2.0.3; review #20 | lx-ai | lock has no python-jose; security workflow green |
| 10 | Release a version with endoreg-db 2.0.3 | lx-annotate | release on PyPI without python-jose |
| 11 | Test OpenCV 5 (#63) and PyMuPDF 2 (#60) on real media | lx-anonymizer | each one is merged or closed |
| 12 | Close #137 until vite 7 is in use | lx-annotate | closed |
| 13 | Register the trusted publisher on PyPI | PyPI, lx-anonymizer | next release has CI provenance |
| 14 | Review #6 | lx-terminology-editor | merged |
| 15 | Activate 1.9.9 on the hosts; update the lx-annotate flake input | luxnix | hosts run 1.9.9; the lock matches the newest release |
| 16 | Review the dead-code entries that are due by 22 Jan | endoreg-db | no entry expires before the next review |
| 17 | Mirror the `winapps` input or make it optional | luxnix | evaluation passes without the external server |
| 18 | Move the hub pins of endoreg-db, lx-annotate and lx-report-generator to their newest tags; tag lx-ai and pin the tag | hub, lx-ai | no pin is behind; hub Dependabot jobs pass |
| 19 | Protect the branches, update the pinned promotion workflow commit and start daily promotion | lx-ai | `main` contains `prototype` |
| 20 | Pin torch and torchvision to endoreg-db's versions | lx-annotate | `uv lock --check` passes |
| 21 | Replace `/home/admin` paths | all | count is 0; docs check set to `internal: error` |
| 22 | Add dependabot.yml, SECURITY.md and a licence; promote the build-output removal; decide on branch protection | lx-terminology-editor (SECURITY.md in most components) | `lx-eco report` lists no such action items |
| 23 | Delete Dependabot branches without an open pull request | all | only branches with open pull requests remain |
