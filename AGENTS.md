# Agent guide: lx-ecosystem hub

You are in the hub of the wg-lux lx ecosystem. It contains documentation,
standards and tooling; product code lives in the component repositories, mounted
as git submodules under `components/`.

## Map

| Path | What it is | Edit here? |
|---|---|---|
| `ecosystem.yml` | Components, layers, dependencies; source of truth | yes |
| `components/<name>/` | Submodule checkout of a component at its hub pin | only on a branch of that component, pushed to that repository |
| `project.yml` | Fields and views of the org-wide GitHub Project; apply with `lx-eco project` | yes |
| `standards/` | Canonical BRANCHING.md, SECURITY.md template, workflow callers | yes; roll out with `lx-eco standards --write` |
| `.github/workflows/reusable-*.yml` | CI/security logic called by every component | yes; affects all components on their next run |
| `scripts/lx_eco.py` | Maintenance CLI | yes; add tests in `tests/` |
| `docs/` | Obsidian vault, published with Quartz; `docs/components/` is generated | yes, except generated pages |

Each component has its own `AGENTS.md`/`CLAUDE.md`. Read it before editing
that component; its rules override this file inside `components/<name>/`.

## Navigating code across components

Use Graphify first. The **Base Ecosystem** workspace indexes all components into
one graph with cross-repository links, at each repository's latest indexed commit:

- where something is defined: `graphify_find`
- how a behaviour works across components: `query_graph`
- who calls a function, including from other components: `graphify_callers`
- what a change affects: `graphify_impact`

Graph results report the commit they were built from. The submodules are pinned
to releases, so compare with `git -C components/<name> rev-parse HEAD` before
relying on line-level detail, and read the file when they differ.

Dependency direction (from `ecosystem.yml`): lx-data-models <- lx-anonymizer,
lx-report-parser, lx-terminology-editor <- endoreg-db <- lx-ai, lx-annotate <- luxnix.
A change in a lower layer can break everything above it; check `graphify_impact`
across the workspace.

## Rules

- Never commit component changes through the hub. The hub records only the
  submodule pointer; bump pointers through Dependabot or `lx-eco sync`, and only
  to tagged releases.
- After editing `ecosystem.yml`, run `lx-eco check`, and update the component
  dropdown in `.github/ISSUE_TEMPLATE/bug-report.yml` (check enforces it).
- Third-party GitHub Actions are pinned by full commit SHA with a version comment.
  The hub's own reusable workflows are referenced as `@main`.
- Branching follows `BRANCHING.md`: work on `feature/*` from `prototype`.
- Documentation pages in `docs/` start with YAML properties including `title`
  (no H1), link with `[[wikilinks]]` (escape `|` as `\|` inside tables), and
  never link into `templates/` or `private/`. `lx-eco check` enforces this.
  Decision records in `docs/decisions/` need `status` and `date`.
- No patient data, credentials or tokens anywhere: code, tests, fixtures, logs,
  issues, documentation.

## Commands

```bash
uv run pytest                              # tests for the CLI
uv run ruff check . && uv run ruff format --check .
uv run python scripts/lx_eco.py check      # manifest, submodules, standards, vault
uv run python scripts/lx_eco.py docs       # regenerate component pages
devenv tasks run ci:docs                   # Quartz build of the vault
```
