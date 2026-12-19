---
title: luxnix
description: NixOS fleet configuration and deployment of the ecosystem on clinic hardware.
tags:
- component
- layer/infrastructure
layer: infrastructure
package: lx-administration
languages:
- nix
- python
depends_on:
- '[[lx-annotate]]'
used_by: []
repository: https://github.com/wg-lux/luxnix
hub_pin: v2026.12.17
generated: true
---

> [!info] Generated page
> Built by `lx-eco docs` from `ecosystem.yml` and the README of [wg-lux/luxnix](https://github.com/wg-lux/luxnix) at the hub pin (v2026.12.17). Edit those sources, not this page.

NixOS fleet configuration and deployment of the ecosystem on clinic hardware.

- **Depends on:** [[lx-annotate]]
- **Used by:** none
- **Issues:** [luxnix/issues](https://github.com/wg-lux/luxnix/issues)

## LuxNix 🌐

LuxNix is a NixOS configuration framework for reproducible multi-host deployments with security-focused defaults.

### Start Here

| Goal | Entry point |
| --- | --- |
| Set up or deploy a host | [Getting Started](https://github.com/wg-lux/luxnix/blob/main/docs/getting-started.md) |
| Browse operator and contributor guides | [Documentation Home](https://github.com/wg-lux/luxnix/blob/main/docs/index.md) · [Documentation Map](https://github.com/wg-lux/luxnix/blob/main/TABLE_OF_CONTENTS.md) |
| Inspect paths, workflows, commands, and risks as data | [Project Map](https://github.com/wg-lux/luxnix/blob/main/luxnix.yml) · [Developer Command Catalog](https://github.com/wg-lux/luxnix/blob/main/devenv/commands.yml) |

### New machines

For graphical setup on Windows, Linux or macOS, launch the
[Desktop wizard](https://github.com/wg-lux/luxnix/blob/main/docs/getting-started.md#desktop-wizard).
For LX-Annotate or a Podman app with optional Nginx, see
[Application setup](https://github.com/wg-lux/luxnix/blob/main/docs/deploying-services-lx-annotate-style.md#choose-an-application).

[Prepare a checkout](https://github.com/wg-lux/luxnix/blob/main/docs/getting-started.md#start-on-bare-metal) on the trusted
computer that will build the installer. From its root run

```bash
devenv shell luxnix install
```

Choose **+ Register a new machine** for a laptop, server or study workstation.
To resume preparation, run the same command and select its name. Follow the
[guided steps](https://github.com/wg-lux/luxnix/blob/main/docs/getting-started.md#continue-a-fresh-installation).
For a verified NixOS live USB, [transfer the bundle](https://github.com/wg-lux/luxnix/blob/main/docs/boot-storage-quickstart.md#transfer-the-installer)
if you built it elsewhere. The experimental [host-specific ISO](https://github.com/wg-lux/luxnix/blob/main/docs/boot-storage-quickstart.md#build-a-host-specific-iso)
combines the live system and bundle on one boot USB. Both paths need
independent persistent storage for the journal and encrypted credentials.
Review every selected disk before approving erasure. If installation stops,
[resume with the original journal](https://github.com/wg-lux/luxnix/blob/main/docs/boot-storage-quickstart.md#continue-an-interrupted-fresh-installation).
[Preserve an existing system](https://github.com/wg-lux/luxnix/blob/main/docs/boot-storage-quickstart.md#preserve-an-existing-installation)
if you need to keep its data.

### Inspect the repository

To read the guides, open [Documentation Home](https://github.com/wg-lux/luxnix/blob/main/docs/index.md) in your Git
browser or local Markdown viewer. Running LuxNix requires Nix with flakes
enabled; contributor tasks also require Devenv.

```bash
git clone https://github.com/wg-lux/luxnix.git
cd luxnix

## List the host configurations exported by this checkout
nix eval --json '.#nixosConfigurations' --apply builtins.attrNames
```

Success prints a JSON list of host names. To evaluate or build one of them,
follow [Getting Started](https://github.com/wg-lux/luxnix/blob/main/docs/getting-started.md). Evaluation checks whether a
configuration can be resolved. Building prepares its software locally.
Only the separately approved fresh installer can repartition the selected
disks in this workflow.

#### Validate before activation

Before remote changes, verify the installed host key and run the evaluation,
build and connectivity checks in that guide. Activate remote hosts only with
`devenv shell safe-switch <host>`, which rolls back automatically when the new
generation is not acknowledged. See
[Safe remote activation](https://github.com/wg-lux/luxnix/blob/main/docs/deployment-guide.md#safe-remote-activation).
If an activated generation is unhealthy, select the previous NixOS generation
in the boot menu or run `nh os rollback` at the host's console, then check
`systemctl --failed` and the affected service. Keep deployment logs and
do not delete paths directly from `/nix/store`.

Contributors should start with [Development](https://github.com/wg-lux/luxnix/blob/main/docs/development.md) and
[Nix Quality](https://github.com/wg-lux/luxnix/blob/main/docs/nix-quality.md). Change generated host and home outputs
through their inventory or template inputs. For documentation changes, follow
[Maintaining documentation](https://github.com/wg-lux/luxnix/blob/main/docs/documentation.md).

Agents and automation should read [`luxnix.yml`](https://github.com/wg-lux/luxnix/blob/main/luxnix.yml) first for
structured paths, ownership, workflows, and command risks.

### Repository Structure

Branch roles and pull request targets are described in [BRANCHING.md](https://github.com/wg-lux/luxnix/blob/main/BRANCHING.md).

```text
luxnix/
├── flake.nix                 # Nix flake entry point
├── luxnix.yml                # machine-readable project map and workflows
├── secrets-management.yml    # central cross-repository rotation catalog
├── nix-quality.yml           # Nix quality policy, baselines, and progress
├── boot-storage.yml          # boot-storage workflow contract
├── TABLE_OF_CONTENTS.md      # generated documentation map
├── autoconf/                 # centralized pipeline options and intermediates
├── ansible/                  # inventory, variables, roles, and local facts
├── conf/                     # Nix generation templates
├── devenv/                   # contributor packages, tasks, and wrappers
├── shells/                   # Snowfall development-shell definitions
├── lx_administration/        # Python administration and Autoconf package
├── lib/                      # Snowfall helpers and repository task scripts
├── modules/                  # reusable Home Manager and NixOS modules
│   ├── home/
│   └── nixos/
├── packages/                 # project package definitions
├── overlays/                 # package-set overrides
├── systems/                  # generated or host-specific NixOS entry points
├── homes/                    # generated or user-specific home entry points
├── kubernetes/               # cluster deployment manifests
├── topology/                 # nix-topology module for flake output
├── scripts/                  # operational and maintenance tools
├── tmux/                     # inventory-driven session configuration
├── tests/                    # Python and Nix regression contracts
└── docs/                     # canonical operator and contributor guides
```

### Supported Host Types

- `gc-*`: development workstations
- `gs-*`: GPU servers
- `s-*`: base/service servers
- `c-*`: client-type hosts

### Internal Service Login (Project-Specific)

For environments using the EndoReg stack:

1. Log in to Keycloak: <https://keycloak.endo-reg.net/>
2. Complete required actions (email verification, OTP, password change).
3. Log in to Nextcloud via Keycloak: <https://cloud.endo-reg.net/login>

### License

MIT (see [LICENSE](https://github.com/wg-lux/luxnix/blob/main/LICENSE)).
