---
title: Luxnix Vault Overview and Bootstrap Guide
component: luxnix
source: https://github.com/wg-lux/luxnix/blob/8ef0d4d40b4120738f1ac6bbeb8a07224e1cd858/docs/vault-setup.md
generated: true
---

This page describes local vault storage and legacy encryption-key migration.
For the complete operator procedure, use the canonical
[[components/luxnix/docs/admin-passwords|Admin Password Creation and Rotation]] guide. It owns password
input creation, bootstrap/import, validation, export, installation and rotation.

!!! important "Two independent vault systems"

    This page describes the repository's **Ansible Vault** store (`~/.lxv`).
    It is not the HashiCorp Vault service on `gs-02`. For HashiCorp Vault
    custody, seal, and recovery procedures, use
    [[components/luxnix/docs/vault-owner-immediate-actions|HashiCorp Vault Owner Operations]] and
    [[components/luxnix/docs/vault-server-rebuild|Vault Server Rebuild]]. Its unseal share must not
    be stored in `~/.lxv` or reused as an Ansible Vault password.

## Set up the controller vault

For a managed installation, set up the local Ansible Vault on the trusted
controller after registering the host in inventory. If your organization
already has a controller vault, have its custodian register the new host there.
Do not create a second vault on the installer or copy the master key to the target.

When **Prepare administrator credentials** appears in the fresh installation
guide, press **s** to [[components/luxnix/docs/admin-passwords#6-install-on-a-new-machine|set the first password on the target]].
For managed setup on the controller, press Enter and confirm **Update the local vault?**
after reviewing the scope. To run bootstrap directly from the LuxNix checkout
on a registered controller, use

```bash
devenv shell vault-bootstrap --local-hostname "$(hostname -s)"
```

This synchronizes the **whole inventory**. On first use it creates the local
store at `~/.lxv` and generates the master key at `~/.lxv.key` if absent.
It prepares Ansible Vault host PSKs and updates the Ansible configuration.
[[components/luxnix/docs/ssh-host-identity#register-a-new-machine|SSH host keys]] are separate. Protect the store
and back up the master key separately. If an existing vault has lost its key,
restore the original key from backup before continuing.

Bootstrap does not stage credentials for the installer. Follow the
[[components/luxnix/docs/machine-secrets-checklist#fresh-installer-staging|credential checklist]]
even when the guide finds an existing controller pair.

The live installer saves only a hash of the admin password on encrypted media.
If you choose a password there, [[components/luxnix/docs/admin-passwords|import, validate and export that same password]]
on the controller before the first secret sync. Bootstrap alone cannot learn
the password you typed on another machine.

## Vault building blocks

- **Vault directory (`~/.lxv/`)** – Stores encrypted secrets under
  `secrets/<secret_type>/<owner_type>/` and host-specific pre-shared keys in
  `psk/`.
- **Vault key (`~/.lxv.key`)** – Explicit master key for local ciphertext, labeled
  `luxnix-master`. Encryption and validation use this key directly, independent
  of Ansible configuration. A missing or incorrect key blocks an existing vault.
- **Pre-shared keys (PSKs)** – One file per inventory host. When present,
  secrets can be re-encrypted so they can be deployed to that host. The
  `Vault.get_or_create_psk()` helper maintains these files and wires them into
  `ansible.cfg` via the `vault_identity_list` setting.
- **Secret templates** – Blueprints that determine which secrets belong to
  roles, groups, local users, or hosts. Templates can either generate new
  secrets (using the password generator) or reference externally supplied
  values.
- **Secret entries** – Each secret stores metadata (owner, type, target name)
  plus an encrypted file on disk. They can be exported per host, generating
  deployable artefacts under `~/.lxv/deploy/<hostname>/`.
- **Ansible configuration** – `ansible.cfg` must reference the correct
  inventory, roles, libraries, private SSH key (`~/.ssh/id_ed25519`), and the
  PSK list so Ansible can transparently decrypt files.

All helper scripts ultimately use `lx_administration.models.vault.Vault`, which
handles inventory discovery, template generation, PSK creation, and secret
serialization.

Template synchronization creates credentials only when both password and hash
files and their metadata are wholly absent. Existing pairs must decrypt with the
declared master key and contain a matching password and hash. Missing or orphaned
ciphertext, duplicate or conflicting metadata, and mismatched pairs stop
synchronization before new template credentials are written.

Restore inconsistent pairs and metadata together from a verified backup before
retrying. Preserve the original material for recovery; deleting a surviving
component to trigger generation can sever access to existing consumers. New
files are published exclusively. A handled publication failure removes only
files created by that attempt; a process or power interruption can leave orphaned
ciphertext that requires explicit recovery on the next run. Reviewed admin import
and rotation remain separate operations.

## Legacy encryption-key migration

### Migrate legacy ciphertext before running the updated bootstrap

Older local vaults selected a hostname-labeled identity from ambient Ansible
configuration. Their key may be that control host's PSK rather than `.lxv.key`.
The updated tooling refuses those labels: it does not guess keys or rewrite old
ciphertext automatically. Keep the original encrypted store, metadata, PSKs and
keys together in the custodian backup before migration.

For each encrypted file, identify its old public header label and corresponding
private key file from the reviewed historical configuration. With operator
approval, create a separate encrypted copy through the cataloged helper:

```bash
devenv shell vault-migrate-local-key \
  --source <legacy-encrypted-file> --output <new-encrypted-file> \
  --legacy-key <actual-legacy-key-file> --legacy-id <old-label> \
  --master-key <private-master-key-file> --confirm-migration
```

For old Ansible 1.1 files without a label, use `--legacy-id default`. The helper
authenticates with exactly the supplied legacy key, writes only master-encrypted
bytes, verifies the new ciphertext and refuses an existing output. It never
replaces the original, removes keys or edits metadata. Stage a complete new vault
directory, update copied `vault.yml` secret/template paths to that directory,
and validate all secrets with `Vault.validate_local_key()` before switching to
it as a unit. Validate the admin mapping and create fresh host exports, then
perform a backup/restore exercise. Do not distribute a partially migrated vault
or delete old keys before recovery acceptance. This is a migration procedure,
not an emergency rollback to a compromised credential.

## Operator workflows

`devenv tasks run autoconf:initialize-vault` invokes the local vault bootstrap
script with its default arguments. It changes encrypted local state and requires
operator confirmation; complete the input preparation and bootstrap procedure
in [[components/luxnix/docs/admin-passwords|Admin password creation and rotation]] before using it.

- [[components/luxnix/docs/admin-passwords|Admin password creation and rotation]]: the canonical
  paired-password workflow, including first installation and failure recovery.
- [[components/luxnix/docs/vault-hub-machine-enrollment|Hub machine enrollment]]: HashiCorp Vault
  AppRole, PKI and hub node-secret lifecycle.

For standalone secrets, `scripts/update_secret.py` updates local ciphertext and
metadata only. It refuses paired login credentials. Use `--prompt-value` for a
hidden custom-value prompt; never put a secret value in command arguments.
Export and consumer-specific adoption are separate operations. `sync-secrets`
copies files; it does not change live accounts, PostgreSQL roles or sessions.

Generated `conf/ansible.cfg` supplies inventory and registered PSK identities to
the supported wrappers. Keep its paths consistent with the selected vault.
Never inject plaintext admin mappings into ad-hoc Ansible extra variables.

The hub secrets server product (HashiCorp Vault or OpenBao) is a configuration option; see [[components/luxnix/docs/openbao|Secrets Server Backend]].
