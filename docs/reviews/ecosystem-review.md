---
title: "Ecosystem review"
date: 2026-12-20
updated: 2026-12-21
tags: [maintenance, review]
---

> [!info] Regenerated daily
> A scheduled agent rewrites this page every day at about 03:00 Berlin time
> from the GitHub API, PyPI and the component repositories, and opens or updates
> a pull request against `prototype`. Edit the sources it reads, not this page;
> the weekly `ecosystem-health` issue and [[maintenance/recurring-tasks|Recurring tasks]]
> remain the to-do lists. Git history keeps earlier reviews.

## Summary (2026-12-21)

Daily promotion now works in all seven components: every scheduled run on
20 Dec (10:05 to 10:15 UTC) passed, and six components moved `main` forward.
The Dependabot clean-up is nearly finished. Only two Dependabot pull requests
still target `main`, both in lx-annotate. Every `prototype` branch is green.
Three things still need attention.

1. **CI on `main` is red in four components, but only one is a real code
   problem.** lx-annotate `main` still fails the `KeyError: 'pytest'` test,
   which is fixed on `prototype`; today's promotion should carry the fix
   (unverified). luxnix `main` failed because the external `winapps` flake input
   could not be fetched; luxnix `prototype` is green. lx-anonymizer's Release
   workflow still fails at the PyPI trusted-publishing exchange. The real code
   problem is the endoreg-db nightly lane (Rust audit advisories, missing
   cargo-deny config and strict Clippy).
2. **Two release pull requests still target `main`:** endoreg-db #323 (2.0.2,
   mergeable) and lx-annotate #91 (1.9.7, draft). lx-annotate 1.9.7 needs
   endoreg-db 2.0.2 first. lx-annotate #105 fixes the release branch's CI.
   Merge each with a merge commit and merge `main` back into `prototype` right
   away, or the next promotion stops.
3. **lx-annotate and lx-anonymizer still publish outside CI**, and luxnix still
   deploys the lx-annotate 1.9.4 wheel and a 12 November flake input while
   PyPI has 1.9.6.

## Components

| Component | Latest release (PyPI) | Hub pin | CI on `main` | Daily promotion | Open PRs (Dependabot) | Branches |
|---|---|---|---|---|---|---|
| lx-data-models | 0.9.4 (CI, 18 Dec) | v0.9.4 | green | green | 0 (0) | 13 |
| lx-anonymizer | 1.1.7 (manual, 18 Dec) | v1.1.7 | Release workflow red | green | 6 (5) | 25 |
| lx-report-generator | 0.1.2 (CI, 17 Dec) | v0.1.2 | green | green | 2 (2) | 6 |
| lx-terminology-editor | none | untagged commit | no CI | n/a (default branch `init`) | 0 (0) | 5 |
| endoreg-db | 2.0.1 (CI, 18 Dec) | v2.0.1 | nightly red | green | 13 (11) | 19 |
| lx-annotate | 1.9.6 (manual, 18 Dec) | v1.9.6 | **red** (fixed on `prototype`) | green, `main` not moved | 4 (2) | 8 |
| luxnix | tag v2026.12.17 | v2026.12.17 | red (input fetch outage) | green | 6 (4) | 13 |

All open Dependabot pull requests target `prototype`, except lx-annotate #100
and #84, which target `main`. lx-ai and lx-report-parser were not reachable
from the review session and are not covered.

## Changes since the previous review (20 Dec, 01:38 UTC)

- **Promotion confirmed.** endoreg-db, luxnix and lx-report-generator passed
  their first scheduled run after the app permission fix. Promotion runs at
  about 10:10 UTC, not 04:17 UTC as the previous review said. It moved `main`
  in six components. lx-annotate `main` stayed at 19 Dec because `prototype`
  was red at that time.
- **lx-annotate `prototype` is green.** lx-annotate #104 fixed the Nix image
  job (user namespaces for podman, stale `npmDepsHash`, hatchling 1.29).
  `prototype` is 15 commits ahead of `main`.
- **Bundle PRs merged.** The bundle pull requests and hub #15 were merged on
  20 Dec, and the superseded security pull requests were closed. Open pull
  requests fell from 72 to 31; branches fell from 113 to 89.
- **New pull requests:** luxnix #231 (one worktree per agent session) and #234
  (inventory groups only from `hosts.ini`), endoreg-db #340 (stop returning
  internal error details), lx-anonymizer #53 (digest 0.11 migration and grouped
  updates), lx-annotate #105 (release branch CI fix).
- **Merged into `prototype` since then:** luxnix NixOS 26.11 (#219, also fixes
  the Go advisories in "Coordinator safety"), mcp 2.4 (#217) and the board-sync
  schedule (#227); lx-annotate vitest 5 (#103); endoreg-db #338 (orphaned
  `.gitmodules`) and #339 (governance moved to the hub); lx-data-models #53;
  lx-terminology-editor #3 (build output untracked on `prototype`); hub #19
  (shared docs check), #20 and #18.
- **luxnix "Coordinator safety"** is green on `main` again.
- **Correction:** the previous review gave old lx-dtypes lower bounds.
  lx-anonymizer requires `>=0.9.3` and lx-terminology-editor `>=0.9.0`.
- No new releases or tags.

## Dependencies

| Consumer | lx-dtypes | lx-anonymizer | endoreg-db | torch | transformers |
|---|---|---|---|---|---|
| lx-annotate 1.9.6 | `==0.9.4` | `[gpu]==1.1.7` | `[gpu,training]==2.0.1` | `>=2.0.0` (torchaudio `==2.11.0`) | `==4.45.0` |
| endoreg-db 2.0.1 | `==0.9.4` | `[gpu]==1.1.7` | n/a | `==2.11.0` | `==4.45.0` |
| lx-anonymizer 1.1.7 | `>=0.9.3` | n/a | n/a | `>=2.5.1` (extras) | `==4.45.0` (extras) |
| lx-terminology-editor | `>=0.9.0` | n/a | n/a | n/a | n/a |

- Internal pins agree. The lx-dtypes ranges have no upper bound.
- lx-annotate allows `torch>=2.0.0` and `torchvision>=0.15.0`, while endoreg-db
  pins `torch==2.11.0` and `torchvision==0.26.0`. Pin both in lx-annotate to
  the same versions.
- `transformers` is held at 4.45.0 (current major is 5). Plan that upgrade as
  its own change, and tell Dependabot to ignore major versions of torch and
  transformers until then.
- luxnix's flake locks lx-annotate at a 12 November commit (`edf4e1c`). The
  `lx-annotate-local` module's default wheel is 1.9.4, two releases behind PyPI.

## CI/CD

- **lx-annotate.** `main` last ran CI on 18 Dec and failed
  `test_gates_run_full_graph` with `KeyError: 'pytest'`. `prototype`, which
  carries the fix (#101), is green in CI/CD and the wheel workflow, so today's
  promotion should turn `main` green. Unverified until that run.
- **luxnix Nix quality.** The `main` run of 20 Dec failed in the MCP job because
  the `winapps` flake input on an external GitLab server was unreachable. The
  same outage broke all eval shards twice that day. `prototype` is green.
  Consider mirroring that input or making it optional, so an outside server
  cannot break CI.
- **endoreg-db nightly.** The scheduled `state-nightly` job fails on three
  checks. `cargo audit` reports five advisories (pyo3 RUSTSEC-2025-0020 and
  RUSTSEC-2026-0177; serde_json RUSTSEC-2026-0649, -0650 and -0659).
  `cargo deny` has no config file, so it rejects every licence, even
  `MIT OR Apache-2.0`. Strict Clippy fails mostly on `useless_conversion`.
  Push CI is green.
- **Dependabot update jobs.** The `uv` jobs failed on 20 Dec in endoreg-db,
  lx-anonymizer and lx-data-models; lx-anonymizer's lock needs the PyTorch
  index. endoreg-db's `submodules` job failed before #338 merged; unverified
  until the next weekly run.
- **Trusted publishing.** lx-anonymizer's Release job fails at the PyPI token
  exchange; register the workflow as a trusted publisher on PyPI. lx-annotate
  has no publish job.

## Documentation

- 145 Markdown and YAML files on `main` still point to `/home/admin/...` paths
  (lx-annotate 47, luxnix 46, endoreg-db 34, lx-anonymizer 14,
  lx-data-models 4). Host details belong in the private docs vault
  ([[decisions/0004-host-details-in-private-vault|ADR 0004]]).
- 209 feature-tracking files on `main`: endoreg-db 82, lx-annotate 82,
  luxnix 30, lx-anonymizer 15.
- The shared docs check (hub #19) is merged into hub `prototype`. Roll it out
  with `lx-eco standards --write` once it reaches hub `main`.
- lx-terminology-editor still tracks 404 build files on `init` and `main`;
  `prototype` no longer does. It has no licence, SECURITY.md, dependabot.yml
  or CI tests.
- Only lx-data-models has a SECURITY.md. lx-annotate's BRANCHING.md and
  dependabot.yml are on `prototype` and reach `main` with the next promotion.

## Next steps

| # | Step | Where | Done when |
|---|---|---|---|
| 1 | ~~Confirm promotion after the app permission fix~~ **Done 20 Dec** | endoreg-db, luxnix, lx-report-generator | scheduled promotion green in all seven |
| 2 | ~~Merge the bundle PRs, close the security PRs~~ **Done 20 Dec**; close lx-annotate #100 (replaced by #103) | lx-annotate | no Dependabot PRs against `main` |
| 3 | Check that today's promotion moves lx-annotate `main` and CI turns green | lx-annotate | CI/CD and wheel workflow green on `main` |
| 4 | Fix the nightly lane: update pyo3 and serde_json, add `deny.toml`, fix Clippy | endoreg-db | `state-nightly` green |
| 5 | Mirror or make optional the `winapps` flake input | luxnix | an outage of that server no longer fails CI |
| 6 | Merge the release PRs with a merge commit, merge `main` back into `prototype`, then tag | endoreg-db #323, then lx-annotate #91 (with #105) | tags v2.0.2 and v1.9.7 exist; next promotion fast-forwards |
| 7 | Register trusted publishers; add a tag-triggered publish job to lx-annotate | PyPI, lx-anonymizer, lx-annotate | next releases show "published by GitHub Actions" |
| 8 | Pin torch and torchvision in lx-annotate to endoreg-db's versions | lx-annotate | `uv lock --check` passes |
| 9 | Bump the lx-annotate flake input and default wheel to the latest release | luxnix | lock and wheel match the newest lx-annotate release |
| 10 | Add dependabot.yml, SECURITY.md, licence; promote the build-output removal | lx-terminology-editor (SECURITY.md everywhere) | `lx-eco report` lists no such action items |
| 11 | Roll out the shared docs check, then replace `/home/admin` paths | hub, five components | count is 0; docs check set to `internal: error` |
| 12 | Decide on branch protection for lx-terminology-editor (default branch `init`) | lx-terminology-editor | protected, or recorded as an exception in `ecosystem.yml` |
