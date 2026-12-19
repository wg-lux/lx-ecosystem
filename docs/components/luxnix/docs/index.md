---
title: LuxNix Documentation
component: luxnix
source: https://github.com/wg-lux/luxnix/blob/8ef0d4d40b4120738f1ac6bbeb8a07224e1cd858/docs/index.md
generated: true
---

Choose the task below; you do not need to read every guide.

New to LuxNix? The [[components/luxnix/docs/glossary|glossary]] explains project terms, host roles
and how to find out what a machine does.

| Your task | Start here |
| --- | --- |
| Understand client and server encryption | [[components/luxnix/docs/boot-storage-migration#shared-encryption-contract\|Canonical encryption contract]]: shared layout, login, server unlock and acceptance. |
| Use a machine while an upgrade is planned | Ask your operator for the maintenance window and when work can resume. You do not need to run migration commands. |
| Set up an application | [[components/luxnix/docs/deploying-services-lx-annotate-style#choose-an-application\|LX-Annotate, Podman and Nginx setup]] |
| Add a new machine | [[components/luxnix/docs/getting-started#start-on-bare-metal\|Prepare the checkout]], then [[components/luxnix/docs/getting-started#continue-a-fresh-installation\|run the installer guide]] and choose **+**. |
| Already at the RAM terminal for root encryption | [[components/luxnix/docs/migration-environment#already-at-the-ram-terminal\|Console checklist]]: inspect the next step, check recovery readiness and continue the saved plan. |
| Continue an interrupted fresh install | [[components/luxnix/docs/boot-storage-quickstart#continue-an-interrupted-fresh-installation\|Resume with the original bundle, journal and credential media]]. |
| Continue an interrupted encryption migration | [[components/luxnix/docs/boot-storage-migration#interrupted-setup\|Inspect the original plan]] and retain the independent backup. |
| Unlock a laptop's encrypted root over SSH after a reboot | [[components/luxnix/docs/remote-unlock-laptop\|Laptop remote unlock]]: requirements, inventory values and the attended first test. |
| Update an existing machine | [[components/luxnix/docs/changelog\|Change notes]]: choose the instructions for its current storage state. |
| Review the technical safeguards | [[components/luxnix/docs/boot-storage-migration\|Migration reference]]: evidence, commands and acceptance requirements. |
| Develop or maintain LuxNix | [[components/luxnix/docs/development\|Development]] and [[components/luxnix/docs/architecture\|architecture]]. |

These Markdown guides can be read in the repository browser or from a local
checkout. Use the same branch or commit as the configuration you are working
on; instructions on another revision may describe different behavior.

Agents and automation should start with the
[machine-readable project map](https://github.com/wg-lux/luxnix/blob/main/luxnix.yml)
and use the
[developer command catalog](https://github.com/wg-lux/luxnix/blob/main/devenv/commands.yml)
for canonical invocations and risk labels.

## Contributor references

- [[components/luxnix/docs/docker-compose|Documentation Compose example]]: preserved preview configuration and its limitations.

- [[components/luxnix/docs/documentation|Maintaining documentation]]: writing standards, accessibility, checks, and a first-time reader walkthrough.
- [Inventory variable ownership](https://github.com/wg-lux/luxnix/blob/main/ansible/inventory/group_vars/README.md): precedence, namespaces, and durable host or group inputs.
- [Nix generation templates](https://github.com/wg-lux/luxnix/blob/main/conf/nix-templates/readme.md): ownership rules for generated NixOS and Home Manager entry points.
- [Inventory-based Tmux sessions](https://github.com/wg-lux/luxnix/blob/main/tmux/README.md): select groups, preview sessions, attach, and stop them.
- [Manual operations catalog](https://github.com/wg-lux/luxnix/blob/main/scripts/manual-operations.yml): preserved high-risk templates, blockers, and safer workflow guidance.

## Start here

- [[components/luxnix/docs/getting-started|Getting Started]]: first installation, prerequisites, and preflight checks.
- [[components/luxnix/docs/machine-secrets-checklist|Machine Setup Secrets Checklist]]: credentials to deliver, locally provisioned material, role-specific requirements, and acceptance gates.
- [[components/luxnix/docs/nix-quality|Nix Quality]]: formatting, lint, generator, and flake-quality checks.
- [[components/luxnix/docs/autoconf|Autoconf and Local Inventory]]: centralized options, safe fact refresh, private reports, and configuration generation.
- [[components/luxnix/docs/deployment-guide|Deployment Guide]]: deployment details and host setup reference.

## Understand the architecture

- [[components/luxnix/docs/network-topology|Network source map]]: canonical inputs and generated consumers.

- [[components/luxnix/docs/network-architecture|Network Architecture]]: canonical topology sources and network boundaries.
- [[components/luxnix/docs/network-resolution|Network Resolution]]: how inventory addresses become generated host mappings.
- [[components/luxnix/docs/database-ownership|Database Ownership]]: current PostgreSQL ownership and legacy-name guidance.
- [[components/luxnix/docs/system-feature-tracking|System Feature Tracking]]: immutable feature specifications, assessment state, migration, and recovery.

## Operations


- [[components/luxnix/docs/activation-failure-recovery|Activation failure recovery]]: NVIDIA driver and Vault certificate failures.
- [[components/luxnix/docs/external-storage-detection|External storage detection]]: discovery, enrollment boundaries, and diagnostic states.
- [[components/luxnix/docs/lx-annotate-hub-export-mtls-consumer-walkthrough|Hub-export consumer walkthrough]]: roles, enrollment steps, and acceptance checks.

- [[components/luxnix/docs/hardware-setup|Hardware Setup]]: installation and hardware-specific preparation.
- [[components/luxnix/docs/virtualization-guide|Virtualization]]: virtual-machine setup and host prerequisites.
- [[components/luxnix/docs/vault-setup|Vault Setup]]: secret bootstrap, storage and key migration, and lifecycle.
- [[components/luxnix/docs/vault-maintainer-operations|HashiCorp Vault Maintainer Notes]]: restart recovery, credential failures, key loss, and escalation boundaries.
- [[components/luxnix/docs/vault-owner-immediate-actions|HashiCorp Vault Owner Operations]]: encrypted custody, status, seal, unseal, and recovery boundaries.
- [[components/luxnix/docs/admin-passwords|Admin Password Creation and Rotation]]: canonical admin credential lifecycle.
- [[components/luxnix/docs/secret-rotation|Coordinated Secret Rotation]]: central catalog and ordered gates across all three repositories.
- [[components/luxnix/docs/vault-hub-machine-enrollment|Vault Hub Machine Enrollment]]: add, provision, verify, rotate, or remove a hub-transfer site node.
- [[components/luxnix/docs/vault-server-rebuild|Vault Server Rebuild]]: guarded recovery after irrecoverable loss of the `gs-02` unseal share.
- [[components/luxnix/docs/ssh-host-identity|SSH Host Identity]]: host-key registry, rotation, and recovery workflow.
- [[components/luxnix/docs/access-management|Access Management]]: accounts, authentication, and access boundaries.
- [[components/luxnix/docs/lx-annotate-remote-tunnel|Remote annotation tunnel]]: open another host's lx-annotate from the controller to annotate videos and start hub exports.
- [[components/luxnix/docs/clinical-hub-transfer-guide|Clinical Hub Transfer Guide]]: plain-language setup, daily transfer workflow, status meanings, and safe failure handling for medical personnel.

## Service engineering

- [[components/luxnix/docs/guides/lx-annotate-wheel-startup|Wheel startup]]: dependency admission and catalogue reconciliation.
- [[components/luxnix/docs/guides/lx-annotate-monitoring|Operational monitoring]]: timing, readiness, and rollout.
- [[components/luxnix/docs/hls-backfill-dispatch|HLS backfill dispatch]]: dispatch order and acceptance limitations.
- [[components/luxnix/docs/guides/llm-configuration|LLM configuration]]: shared runtime options and worker behavior.
- [[components/luxnix/docs/guides/llm-status|LLM status]]: API readiness and sampled availability.
- [[components/luxnix/docs/guides/gc-02-reporting-llm|gc-02 reporting LLM]]: model selection and consumer checks.

- [[components/luxnix/docs/guides/lx-terminology|LX Terminology package host]]: public ZIP distribution, editor publication, runtime imports, and deployment prerequisites.
- [[components/luxnix/docs/guides/lx-package-channel|LX package channel]]: static mTLS package channel on gs-02, package kinds, operator publication and consumption contract.
- [[components/luxnix/docs/deploying-services-lx-annotate-style|Service Module Pattern]]: reusable pattern for Vault-backed service deployment.
- [[components/luxnix/docs/lx-annotate-encrypted-data|lx-annotate Encrypted Data]]: OS-owned storage and stable application paths for root encryption and legacy mounts.
- [[components/luxnix/docs/lx-annotate-secure-hls|lx-annotate Secure HLS]]: end-to-end encrypted video playback, deployment, hub boundary, readiness, and incident-response contract.
- [[components/luxnix/docs/lx-annotate-cluster-readiness|lx-annotate Cluster Readiness]]: release flow, completed decisions, and remaining production gates.
- [[components/luxnix/docs/infrastructure-state-boundary|Infrastructure and Application State Boundary]]: what LuxNix tooling, lx-cluster and EndoReg DB each persist, existing journals and durable record requirements.
- [[components/luxnix/docs/operations/gs-02-local-redis-broker|gs-02 Local Redis Broker Recovery]]: preflight, activation, acceptance, rollback, and encrypted-persistence follow-up for the implemented but undeployed broker change.
- [[components/luxnix/docs/testing-nixtests|Configuration and Nixtest Suites]]: evaluate every host and run focused safety or VM contracts.

## Implementation plans

- Feature-tracking plans are maintained outside the published documentation set. For the
  deployed feature-state model and recovery procedure, use
  [[components/luxnix/docs/system-feature-tracking#migration-and-recovery|System Feature Tracking]].

## Validate, rollback, and recovery

For documentation-only changes, run `devenv tasks run docs:check`; if
`mkdocs.yaml` navigation changed, also run
`devenv tasks run docs:toc-generator` and review the generated diff. For
configuration changes, use the preflight commands in Getting Started
before activation, and activate remote hosts with
`devenv shell safe-switch <host>`, which rolls back automatically when the new
generation is not acknowledged; see
[[components/luxnix/docs/deployment-guide#safe-remote-activation|Safe remote activation]]. If a
NixOS switch is unhealthy, select a prior generation from the boot menu or run
`nh os rollback` at the affected host's console, then validate with
`systemctl --failed` and the relevant service checks. Keep
deployment and acceptance logs; recover feature-tracking projections by
retaining the events tree and following the Migration and recovery section in
System Feature Tracking.

## Troubleshooting

- [[components/luxnix/docs/guides/gc-02-memory-protection|gc-02 memory protection]]: pressure policy and recorded follow-up.
- [[components/luxnix/docs/guides/cuda-source-builds|CUDA source-build diagnosis]]: cache findings and opt-in behavior.
- [[components/luxnix/docs/guides/lx-annotate-configuration-ownership-audit|Configuration ownership audit]]: source findings and attributed runtime evidence.
- [[components/luxnix/docs/guides/clinical-readiness-review|Clinical readiness review]]: recorded findings, blockers, and verification limits.

- [Common Errors](https://github.com/wg-lux/luxnix/blob/main/CommonErrors.md)
- [LuxNix Cheatsheet](https://github.com/wg-lux/luxnix/blob/main/LxCheatsheet.md)
