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

1. Compares `main` with `prototype`. Nothing to do if `main` is up to date. If
   `main` has commits `prototype` lacks (an unmerged hotfix), it fails with an
   error and changes nothing.
2. Walks the newest 30 `prototype` commits and picks the first whose check runs
   and commit statuses have all finished successfully (skipped and neutral
   count as success). Commits with no check runs are never promoted.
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
3. In each repository's ruleset or branch protection for `main`, add the app
   to the bypass list for "Require a pull request". Keep force pushes and
   deletion blocked for everyone; the app only fast-forwards.
4. Roll out the caller: `lx-eco standards --diff`, then `--write`, and open a
   `chore/standards` pull request against `prototype` in each component. The
   schedule only runs from the default branch, so the caller becomes active
   once it reaches `main` (through a release pull request, or the first run by
   hand).
5. Run the workflow by hand with dry run on, check the job summary, then let
   the schedule take over.

Until `LX_PROMOTE_APP_ID` is set, scheduled runs are skipped, so the caller can
be rolled out before the app exists.

## Opting out

A component that must keep `main` release-only (for example because a
deployment follows the branch) adds
`skip_standards: [.github/workflows/promote.yml]` to its entry in
`ecosystem.yml`, with the reason in a comment.
