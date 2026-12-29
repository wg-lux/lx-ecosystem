---
title: "Getting started"
---

## Prerequisites

- Linux (NixOS or any distribution) or macOS
- [Nix](https://nixos.org/download) with flakes and [devenv](https://devenv.sh)
- Git; optionally the [GitHub CLI](https://cli.github.com) for the maintenance tooling

Every component ships a `devenv.nix`, so `devenv shell` inside a component gives
you its exact toolchain.

## Get the ecosystem

```bash
git clone https://github.com/wg-lux/lx-ecosystem.git
cd lx-ecosystem
git checkout v2026.12.0                         # an ecosystem release, for reproducibility
git submodule update --init --depth 1           # all components (~0.5 GB)
```

GitHub Desktop always clones recursively, including submodules nested inside the
components. If that fails with `No url found for submodule path`, use the commands
above, then add the folder with **File > Add local repository**.

Fetch only what you need:

```bash
git submodule update --init --depth 1 components/lx-data-models components/endoreg-db
```

## Work on a component

The submodules are pinned to releases (a detached HEAD). To change a component:

```bash
cd components/endoreg-db
git fetch --unshallow origin prototype          # full history for the branch you work on
git switch -c feature/<topic> origin/prototype
# ... edit, test with `devenv shell` ...
git push -u origin feature/<topic>              # pushes to wg-lux/endoreg-db
```

Then open a pull request in that component's repository against `prototype`,
following [BRANCHING.md](https://github.com/wg-lux/lx-ecosystem/blob/main/BRANCHING.md).
The hub picks up the change once it is released.

## Write documentation

Open the `docs/` folder as a vault in Obsidian; see [[obsidian|Working with the vault]].

## Hub tooling

```bash
devenv shell
lx-eco status        # which component releases the hub pins, and what is newer
lx-eco outdated      # outdated dependencies in your checkouts
docs-serve           # this documentation (Quartz) at http://localhost:8080
```
