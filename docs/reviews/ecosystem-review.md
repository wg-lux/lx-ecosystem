---
title: "Ecosystem review"
date: 2026-12-20
updated: 2026-12-30
tags: [maintenance, review]
---

> [!info] Regenerated daily
> A scheduled agent rewrites this page every day at about 03:00 Berlin time
> from the GitHub API, PyPI and the component repositories, and opens or updates
> a pull request against `prototype`. Edit the sources it reads, not this page;
> the weekly `ecosystem-health` issue and [[maintenance/recurring-tasks|Recurring tasks]]
> remain the to-do lists. Git history keeps earlier reviews.

## Summary (2026-12-30)

Most steps from yesterday's list were finished on 29 Dec. The new code is on the
`prototype` branches and waits for today's daily promotion.

1. **All components with daily promotion are ready for it.** The newest
   `prototype` commit has no failed check in any of them. `main` is between 2 and
   13 commits behind. Nothing has been promoted since midday on 29 Dec, so the
   result is still unverified.
2. **endoreg-db 2.0.3 is ready to reach `main`.** #355 and #356 are merged and CI
   on `prototype` is green. The red runs on `main` are from before these fixes.
   The nightly job is unverified until it runs on the new `main`.
3. **The python-jose advisory is still open downstream.** lx-annotate and lx-ai
   install the package through endoreg-db 2.0.2. They need 2.0.3 on PyPI.
4. **The Dependabot backlog is much smaller.** 15 pull requests are open, down
   from 39. luxnix, lx-data-models and lx-report-generator have no open pull
   requests at all.
5. **Three updates need more than a green check.** OpenCV 5 and PyMuPDF 2 in
   lx-anonymizer wait for a test on real media. vue-router 5 in lx-annotate
   cannot be installed yet.

## Components

| Component | Latest release (PyPI) | Hub pin | CI on `main` | Daily promotion (29 Dec) | Open PRs (Dependabot) | Branches |
|---|---|---|---|---|---|---|
| lx-data-models | 0.9.4 (CI, 18 Dec) | v0.9.4 | green | green | 0 (0) | 14 |
| lx-anonymizer | 1.1.7 (manual, 18 Dec) | v1.1.7 | Release workflow red (18 Dec) | green | 5 (5) | 28 |
| lx-report-generator | 0.1.3 (CI, 23 Dec) | v0.1.2, behind | green | green | 0 (0) | 8 |
| lx-terminology-editor | none | untagged commit | no CI | n/a (default branch `init`) | 2 (1) | 8 |
| endoreg-db | 2.0.2 (CI, 21 Dec) | v2.0.1, behind | red since 24 Dec, nightly red (both fixed on `prototype`) | green, nothing promoted | 10 (7) | 23 |
| lx-ai | 0.1.5 as `lx-ai-module` (manual, 11 Dec) | untagged commit | red (old `main`) | not active yet | 5 (1) | 15 |
| lx-annotate | 1.9.9 (CI, 29 Dec) | v1.9.6, behind | current commit green; last run started on `main` red (18 Dec) | green | 2 (1) | 24 |
| luxnix | tag v2026.12.17 | v2026.12.17 | green | green | 0 (0) | 26 |

"Manual" means that PyPI holds no provenance from a CI publish run. A green
promotion means that the job succeeded; it can still skip commits that are not
fully tested. The Dependabot pull requests target `prototype`, except lx-ai #4
(`main`) and lx-terminology-editor #5 (`init`). lx-report-parser was not
reachable from the review session.

## Changes since the previous review (29 Dec, afternoon)

- **Promotion fix.** Hub #30 is merged: the promotion now ignores Dependabot's
  own jobs. Six pull requests moved the components with daily promotion to the
  new workflow commit, and hub #32 changed the standard. All are merged into
  `prototype`.
- **endoreg-db.** #356 is merged. It updates pyo3 to 0.29, adds a licence policy
  and fixes the Clippy findings of the nightly job. #347, #352 and #353 are
  closed; Dependabot opened #358 and #359.
- **lx-annotate.** #131, #139 to #142, #145 and #149 are merged. They cover the
  weekly Python and npm updates, including the `npmDepsHash` value. #133 to #136
  and #143 are closed as replaced.
- **luxnix.** The updates #251, #252, #254, #255 and #262 are merged; #249, #250
  and #253 are closed as replaced. #261 and #263 prepare the upgrade of one
  server.
- **lx-anonymizer.** #56, #58, #62 and #66 are merged. #68 builds the macOS arm64
  wheel only for releases, because runners for it were often not available.
  Dependabot opened #67.
- **lx-report-generator.** #21 is merged.
- **Hub.** #33 lets a component hold back a dependency, which now keeps
  torchaudio at the version that matches torch. #34 and #35 move the lx-ai and
  lx-report-parser pins to commits that clone with their submodules. The
  component pages are now refreshed by a workflow (#36 and #38).
- **No change** in lx-terminology-editor and lx-ai.
- **Totals without lx-ai.** Open pull requests fell from 45 to 19, and branches
  from 147 to 131. 54 branches including lx-ai belong to Dependabot.

## Dependencies

| Consumer (`main`) | lx-dtypes | lx-anonymizer | endoreg-db | torch | transformers |
|---|---|---|---|---|---|
| lx-annotate 1.9.9 | `==0.9.4` | `[gpu]==1.1.7` | `[gpu,training]==2.0.2` | `>=2.0.0` (torchaudio `==2.11.0`) | `==4.45.0` |
| endoreg-db 2.0.2 | `==0.9.4` | `==1.1.7` | n/a | `==2.11.0` | `==4.45.0` |
| lx-anonymizer 1.1.7 | `>=0.9.3` (`>=0.9.4` on `prototype`) | n/a | n/a | `>=2.5.1` (extras) | `==4.45.0` (extras) |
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

- **Promotion.** The scheduled job runs the workflow version on `main`, which is
  still the old one. The fix from hub #30 therefore takes effect in a component
  only after the next successful promotion. No `prototype` tip has a failed
  Dependabot check at the moment, so this should not block it.
- **endoreg-db baselines.** The checks fail once a `review_after` date is in the
  past. Two dead-code entries are due on 22 Jan 2027 and the others on
  29 Jan 2027. CI turns red again after these days without a review.
- **endoreg-db nightly.** The 29 Dec run on `main` failed on Clippy findings and
  the dependency audit. #356 fixes them, but the job does not run on pull
  requests. The first real test is the scheduled run after #356 reaches `main`.
  Do not start it by hand on `prototype`: a failed result there makes the
  promotion skip the commit.
- **endoreg-db pull requests.** #332, #358 and #359 are green. #342 is
  green too, but its result is from 21 Dec and needs a new run. #344 now conflicts
  with `prototype`. #336 fails with 34 type errors, #354 with 193 and the draft
  #349 with one. #329 and #331 also fail; #344 covers the
  same updates.
- **lx-annotate.** `prototype` is green, including the wheel test. #137
  (vue-router 5) cannot be installed, because it expects vite 7 or later. The
  draft #126 fails with a type error in `trainingRounds.ts` and depends on
  endoreg-db #349.
- **luxnix.** All workflows are green on `main` and `prototype`. The `winapps`
  input still depends on one external server.
- **lx-anonymizer.** #60, #61, #63 and #67 are green. #44 (ndarray 0.17) does not
  compile.
- **lx-ai.** #19 (draft) and #20 are green. The last security run on `prototype`
  (21 Dec) failed on the python-jose advisory
  ([GHSA-3qf3-8w2g-rqmx](https://github.com/advisories/GHSA-3qf3-8w2g-rqmx)).
  `main` fails its old lint workflow.
- **Trusted publishing.** The lx-anonymizer publisher on PyPI is still
  unverified. Its last release run failed on 18 Dec, and there was no release
  since then.
- **Dependabot jobs.** The Python (`uv`) jobs of lx-annotate and lx-anonymizer
  failed again on 29 Dec, because some new versions conflict with pinned
  packages. They still open pull requests for the other packages. The three hub
  jobs last failed on 28 Dec. #34 and #35 should fix them, which is unverified
  until the next weekly run.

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
| 1 | **Done (29 Dec):** merge hub #30 and update the pinned workflow commit | hub and all components with promotion | merged into every `prototype`; active on `main` after the next promotion |
| 2 | **Done (29 Dec):** merge #356 and close #347 | endoreg-db | merged; the nightly result is step 5 |
| 3 | **Done (29 Dec):** merge #56 and make the macOS arm64 job release-only | lx-anonymizer | #56 and #68 merged |
| 4 | **Done (29 Dec):** go through the weekly updates | luxnix, lx-annotate, lx-report-generator | every green update merged, the rest replaced or closed, except lx-annotate #137 |
| 5 | Check today's promotion and the first nightly run after it | all, mainly endoreg-db | `main` contains 2.0.3; `state-nightly` is green on `main` |
| 6 | Tag 2.0.3; then update the pin and locks | endoreg-db, then lx-annotate and lx-ai | no lock contains python-jose; lx-ai security workflow green |
| 7 | Merge #332, #358 and #359; re-run #342; resolve the conflict in #344, then close #329 and #331 | endoreg-db | each one is merged or closed |
| 8 | Merge #61 and #67; test OpenCV 5 (#63) and PyMuPDF 2 (#60) on real media | lx-anonymizer | each one is merged or closed |
| 9 | Close #137 until vite 7 is in use | lx-annotate | closed |
| 10 | Register the trusted publisher on PyPI | PyPI, lx-anonymizer | next release has CI provenance |
| 11 | Review #20 and #6 | lx-ai, lx-terminology-editor | both merged |
| 12 | Activate 1.9.9 on the hosts; update the lx-annotate flake input | luxnix | hosts run 1.9.9; the lock matches the newest release |
| 13 | Review the dead-code entries that are due by 22 Jan | endoreg-db | no entry expires before the next review |
| 14 | Mirror the `winapps` input or make it optional | luxnix | evaluation passes without the external server |
| 15 | Move the hub pins of endoreg-db, lx-annotate and lx-report-generator to their newest tags; tag lx-ai and pin the tag | hub, lx-ai | no pin is behind; hub Dependabot jobs pass |
| 16 | Protect the branches, update the pinned promotion workflow commit and start daily promotion | lx-ai | `main` contains `prototype` |
| 17 | Pin torch and torchvision to endoreg-db's versions | lx-annotate | `uv lock --check` passes |
| 18 | Replace `/home/admin` paths | all | count is 0; docs check set to `internal: error` |
| 19 | Add dependabot.yml, SECURITY.md and a licence; promote the build-output removal; decide on branch protection | lx-terminology-editor (SECURITY.md in most components) | `lx-eco report` lists no such action items |
| 20 | Delete Dependabot branches without an open pull request | all | only branches with open pull requests remain |
