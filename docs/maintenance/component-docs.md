---
title: "Component documentation"
---

Detailed documentation stays **in each component's repository**, next to the
code it describes, so code and docs change in the same pull request. The hub
imports it into the vault, so everything is searchable and linked in one place
([#2](https://github.com/wg-lux/lx-ecosystem/issues/2)).

| Lives in | Content |
|---|---|
| Hub vault (`docs/`) | Guides and tutorials across components, workshops, decisions, operations overview |
| Component `docs/` | Reference and developer documentation of that component |
| Component `README.md` | What it is, install, quick start |

## How the import works

`lx-eco docs` reads each component **at its hub pin** and writes:

- `components/<name>.md`: overview from `ecosystem.yml` and the README, with
  dependencies as properties and a table of contents of the imported pages
- `components/<name>/docs/…`: the component's `docs/` tree; images are copied along
- `components/component-table.base`: a Bases table of all components

During the import:

- The first `# Heading` becomes the `title` property (existing properties are kept).
- Relative links between docs pages become fully qualified wikilinks
  (`[[components/endoreg-db/docs/…]]`), so equal file names in different
  components never collide.
- Links to files outside `docs/` (code, setup files) point to GitHub at the
  pinned commit; every page records its `source`.
- `.rst` files and folders starting with `.` are skipped.

The pages are generated: edit them in the component repository. After a pin
changes on `prototype`, the *Refresh component docs* workflow opens a PR with
the regenerated pages; it also runs weekly.

## Conventions for component authors

Plain Markdown works as it is. To make pages look good in the vault and on the site:

1. Put documentation in `docs/`, one topic per file, `kebab-case.md` names.
2. Start each page with a `# Title`, or a `title` property.
3. Link to other pages with relative Markdown links (`[Setup](setup.md)`);
   they also work on GitHub.
4. Keep images in `docs/` (e.g. `docs/img/`) so they are copied along.
5. Never include patient data, credentials or host-specific details: the pages
   are published. Runbooks, logs, home-directory paths and addresses of
   specific hosts belong in the private `wg-lux/docs` vault
   ([[0004-host-details-in-private-vault\|ADR 0004]]).
6. Check pages locally by running `python3 <hub checkout>/scripts/docs_check.py`
   in the component root; the `Docs check` workflow runs the same check on every
   pull request that changes Markdown.

Which page is the source for a topic shared by several components, and how
pages are reviewed and retired, is in [[documentation-governance\|Documentation
governance]].

Components can also open their own `docs/` folder as a separate Obsidian vault;
the conventions above keep it compatible with the hub.
