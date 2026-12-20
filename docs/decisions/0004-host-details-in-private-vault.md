---
title: "0004 Host-specific details live in the private docs vault"
status: accepted
date: 2026-12-20
deciders: [Maddonix]
tags:
  - decision
---

## Context

Every component repository is public, and the hub publishes their `docs/`
folders on the documentation site. The documentation review of 2026-12-20 found
host-specific material in them: 102 home-directory paths (`/home/admin/...`,
including a password-file path), private VPN addresses in 22 files, and logs
and runbooks for individual hosts. The [[component-docs\|component docs
conventions]] and the guide backlog (issue #5) already said such content belongs
in the private `wg-lux/docs` vault, but nothing enforced it.

## Decision

Public documentation describes procedures generically. Host names in examples
are placeholders (`<host>`), paths are repository-relative or use `~`, and
addresses are documentation ranges or placeholders. Runbooks, logs and
addresses for specific hosts live in the private `wg-lux/docs` vault.

The shared docs check (`reusable-docs.yml`, [[quality\|Quality and CI]]) flags
home-directory paths and private (RFC 1918) IPv4 addresses. It reports them as
warnings while the existing content is moved, and as errors once a component is
clean.

## Alternatives considered

| Option | Pros | Cons |
|---|---|---|
| Private vault for host details (chosen) | Matches the existing rule; public docs stay useful to anyone; less of the clinical network mapped in public | Content has to be moved and rewritten |
| Keep public, block only secrets | No migration work | Publishes a map of the clinical network; contradicts the existing rule |
| Hide host pages from the site only | Little work | Content stays public on GitHub; the site and the repositories disagree |

## Consequences

- Each component cleans up its warnings, then switches its docs caller to
  `internal: error`. Current counts: luxnix 181 lines in 44 files, lx-annotate
  42 in 14, lx-anonymizer 14 in 6, endoreg-db 6 in 4, lx-data-models 6 in 2.
- Host runbooks and deployment logs in luxnix move to `wg-lux/docs`; the public
  page keeps the generic procedure and links to the vault by name, not by URL.
- Git history keeps the old content; rewriting history is not planned.
