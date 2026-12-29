---
title: "Daily promotion to main"
---

Every component fast-forwards `main` to the newest tested commit on `prototype`
once a day. Releases stay separate: only a `v<X.Y.Z>` tag publishes a package.
The policy is in BRANCHING.md; the decision is
[[0003-daily-promotion-to-main|ADR 0003]].

## How it works

| Piece | Where |
|---|---|
| Logic | `.github/workflows/reusable-promote.yml` in the hub |
| Caller in each component | `.github/workflows/promote.yml`, copied from `standards/workflows/promote.yml` by `lx-eco standards --write` |
| Schedule | daily, 04:17 UTC (05:17 in Berlin in winter, 06:17 in summer) |

A run:

1. Compares `main` with `prototype`. Nothing to do if they are identical. If
   `main` has commits `prototype` lacks (an unmerged hotfix, release merge
   commit or Dependabot security update), it fails with an error and changes
   nothing, even when `prototype` has nothing new.
2. Walks the newest 30 `prototype` commits and picks the first whose check runs
   and commit statuses have all finished successfully (skipped and neutral
   count as success). Commits with no check runs are never promoted. GitHub
   attaches Dependabot's own update jobs to the newest commit as a check run
   named `Dependabot`; it is always ignored, because it does not test the
   commit. Do not give a CI job that name. If the
   repository variable `LX_PROMOTE_REQUIRED_CHECKS` lists check names (one per
   line, for example the main CI jobs), the standard caller passes it as the
   `required-checks` input and each must be present and successful, so a
   commit whose CI has not started yet is not mistaken for a green one. Names
   match exactly as GitHub shows them, including matrix suffixes such as
   `test (ubuntu-24.04)`, and must be unique across the repository's
   workflows. Set it in every component and in the hub: without it, any one finished
   successful check can qualify a commit.
3. Moves the `main` ref to that commit with a fast-forward-only API call.

It has no checkout, build or test step, so a run costs seconds. It never edits
a version, creates a tag or a GitHub release, or uploads to PyPI.

## Pinned reusable workflow

The caller references `reusable-promote.yml` by **commit SHA**, not `@main`,
because the job receives the app's private key, which can move `main` in every
component. A change to the hub workflow only takes effect in a component after
a reviewed bump there:

1. Merge the change to `reusable-promote.yml` in the hub.
2. Update the SHA in `standards/workflows/promote.yml` to that commit.
3. `lx-eco standards --write` and a `chore/standards` PR per component.

## Keeping CI cost down

Promotion moves `main` to a commit that CI has already tested on `prototype`,
and GitHub shows those results on `main` as well. A workflow that also runs on
`push` to `main` repeats that work once a day for nothing. In each component,
drop `main` from the `push` triggers of test workflows, and keep heavy jobs
(wheel matrices, GPU dependency resolution, image builds) on pull requests,
`prototype` and release tags only.

## One-time setup

1. Create a GitHub App in the `wg-lux` organization (for example
   `lx-promote`) with repository permissions **Contents: read and write**,
   **Checks: read** and **Commit statuses: read**, and no webhook. Install it
   on the components that use promotion. The existing `ECOSYSTEM_BOT_TOKEN`
   app can be reused if it has these permissions.
2. Add the organization variable `LX_PROMOTE_APP_ID` and the organization
   secret `LX_PROMOTE_APP_PRIVATE_KEY`, limited to those repositories.
3. Protect `main` with two rulesets:
   - **main: pull requests and checks**: require a pull request and the
     required status checks (including `branch-policy / Allowed source branch
     for main`). Add the app to this ruleset's bypass list. The bypass is
     needed for the checks too: `branch-policy` runs only on pull requests,
     so a promoted `prototype` commit never has it.
   - **main: history**: block force pushes and deletion, with **no** bypass.
     The app only fast-forwards, so it never needs this one.

   Classic branch protection cannot express this (its bypass only covers the
   pull request rule), so use rulesets.
4. Roll out the caller: `lx-eco standards --diff`, then `--write`, and open a
   `chore/standards` pull request against `prototype` in each component.
5. Bootstrap once per component. Scheduled and manual runs both need the
   caller on the default branch, so `main` must catch up with `prototype` one
   last time by hand. Either fast-forward it as an admin
   (`git fetch origin prototype && git push origin origin/prototype:main`,
   which keeps both branches
   identical), or merge a `prototype` → `main` pull request with a merge
   commit and then merge `main` back into `prototype`; otherwise the first
   promotion stops because `main` has the merge commit.
   The admin push is rejected while the `main` pull request ruleset is
   active; push first, or switch that ruleset to *Evaluate* for the push
   and set it back to *Active* right after, whether or not the push
   succeeded. Check the ruleset list shows it active before moving on.
6. Run the workflow by hand with dry run on, check the job summary, then let
   the schedule take over.

Until `LX_PROMOTE_APP_ID` is set, scheduled runs are skipped, so the caller can
be rolled out before the app exists.

## Opting out

A component that must keep `main` release-only (for example because a
deployment follows the branch) adds
`skip_standards: [.github/workflows/promote.yml]` to its entry in
`ecosystem.yml`, with the reason in a comment, **and** deletes
`.github/workflows/promote.yml` from its default branch (or disables the
workflow in the Actions tab). `skip_standards` alone only stops the hub from
managing the file; an installed caller keeps running. Also remove the
repository from the app's installation.

## Key scope

All components share one app and one private key. A workflow that can read
the key in one repository can mint tokens for every repository the app is
installed on. Keep the secret's repository access and the app's installation
to the same, minimal list, and keep the caller pinned (above).
