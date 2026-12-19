---
title: "0003 Daily promotion of prototype to main"
status: proposed
date: 2026-12-19
deciders: []
tags:
  - decision
---

## Context

`main` was release-only: work reached it through a release pull request, often
weeks later. In practice `main` fell far behind `prototype`, release pull
requests became large, and several packages were published to PyPI by hand
with no tag. We want `main` to follow `prototype` daily without extra CI cost
and without turning every update into a version bump and PyPI release.

## Decision

- A scheduled workflow fast-forwards `main` once a day to the newest
  `prototype` commit whose CI checks all passed
  ([[promotion|Daily promotion to main]]). It reuses the existing check results
  and runs no builds or tests.
- Promotion never versions, tags or publishes. A release is a `v<X.Y.Z>` tag on
  a commit of `main`; only the tag starts the publish workflow.
- A GitHub App, allowed to bypass the pull request rule on `main`, performs the
  fast-forward. Force pushes stay blocked.

## Alternatives considered

| Option | Pros | Cons |
|---|---|---|
| Daily pull request `prototype` → `main`, auto-merged | review trail per day | CI runs again on the PR merge ref (double cost); PRs opened with `GITHUB_TOKEN` trigger no checks, so it still needs an app |
| Merge to `main` directly from feature branches | no second branch | loses the integration buffer `prototype` gives |
| Semantic-release style versioning on every merge | fully automatic releases | a version and PyPI upload per merge, which we explicitly do not want |

## Consequences

- `main` is "tested", not "released". Consumers pin versions or tags (luxnix
  flake inputs pin commits and must be updated deliberately).
- Hotfixes must be merged back into `prototype` straight away, or the next
  promotion stops.
- The hub's submodules track `main`, so Dependabot `gitsubmodule` updates can
  now propose untagged commits. The hub release checklist requires tagged
  pins, but `lx-eco status --strict` does not yet reject an untagged pin of a
  component that has no release tags at all; make it do so. Replacing Dependabot for submodules
  with a scheduled `lx-eco sync --pin latest-tag` is a follow-up. This
  supersedes the "keep `main` release-only" consequence of
  [[0001-hub-repository-with-submodules|ADR 0001]].
- Component workflows that also run on `push` to `main` should drop that
  trigger, since the commit was already tested on `prototype`.
