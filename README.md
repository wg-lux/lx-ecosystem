# lx-ecosystem

Entry point to the **lx ecosystem** by [wg-lux](https://github.com/wg-lux): open
software for structured clinical documentation, de-identification and AI-assisted
analysis in endoscopy.

This repository holds no product code. It ties the components together:

- **One checkout, whole ecosystem.** Every component is a git submodule under
  `components/`, pinned to a release. A hub release is a set of component versions
  known to work together, which is what workshops and publications refer to.
- **Shared documentation**: `docs/` is an Obsidian vault, published with Quartz
  at <https://wg-lux.github.io/lx-ecosystem/>.
- **Feedback and planning.** Issues and Discussions here, one organization-wide
  GitHub Project across all repositories.
- **Quality and security standards.** Reusable CI workflows, Dependabot policy, a
  security baseline and a weekly health report for every component.

## Components

| Layer | Component | What it does |
|---|---|---|
| foundation | [lx-data-models](https://github.com/wg-lux/lx-data-models) | Typed clinical data models and terminology knowledge bases |
| services | [lx-anonymizer](https://github.com/wg-lux/lx-anonymizer) | De-identification of reports, video and DICOM |
| services | [lx-report-generator](https://github.com/wg-lux/lx-report-generator) | Structured PDF reports |
| services | [lx-report-parser](https://github.com/wg-lux/lx-report-parser) | Extracts data-model concepts from free-text reports |
| services | [lx-terminology-editor](https://github.com/wg-lux/lx-terminology-editor) | Editor for terminology modules |
| platform | [endoreg-db](https://github.com/wg-lux/endoreg-db) | Core database and API |
| applications | [lx-ai](https://github.com/wg-lux/lx-ai) | Model training and inference |
| applications | [lx-annotate](https://github.com/wg-lux/lx-annotate) | Reporting and annotation platform |
| infrastructure | [luxnix](https://github.com/wg-lux/luxnix) | NixOS deployment |

`ecosystem.yml` is the source of truth for this list.

## Quick start

```bash
git clone https://github.com/wg-lux/lx-ecosystem.git
cd lx-ecosystem
git submodule update --init --depth 1        # all components, ~0.5 GB
# or only what you need:
git submodule update --init --depth 1 components/endoreg-db

devenv shell                                  # or: direnv allow
lx-eco status                                 # pinned vs. latest releases
docs-serve                                    # documentation on localhost:8080
```

To write documentation, open `docs/` as a vault in Obsidian (see
`docs/obsidian.md`).

To change a component, work in its own repository (or in `components/<name>`
on a branch, pushing to that repository) and follow [BRANCHING.md](BRANCHING.md).

## Maintenance tooling

`scripts/lx_eco.py` (alias `lx-eco` in the devenv shell):

| Command | Purpose |
|---|---|
| `check` | Validate `ecosystem.yml`, `.gitmodules`, hub standards (CI) |
| `sync` | Add submodules and pin them to the latest release tags |
| `status` | Pinned version of each component vs. its latest release |
| `audit` | Vulnerability alerts, security settings, branch protection |
| `report` | All of the above as Markdown; `--publish` updates the health issue |
| `outdated` | Outdated direct dependencies (uv, cargo, npm) |
| `standards` | Compare components with `standards/`; `--write` to roll out |
| `dependabot` | Render each component's `dependabot.yml` |
| `settings` | Show or `--apply` recommended repository security settings |
| `project` | Create or update the org-wide GitHub Project from `project.yml`; `project sync` adds open issues |
| `docs` | Generate the component pages of the docs vault |

## Getting help

- Questions: [Discussions](https://github.com/wg-lux/lx-ecosystem/discussions)
- Bugs and requests: [issues](https://github.com/wg-lux/lx-ecosystem/issues/new/choose)
- Vulnerabilities: [report privately](https://github.com/wg-lux/lx-ecosystem/security/advisories/new)

## Citing

See [CITATION.cff](CITATION.cff). Each hub release is archived with a DOI.
