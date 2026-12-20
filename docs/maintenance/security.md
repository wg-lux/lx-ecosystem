---
title: "Security monitoring"
---

The ecosystem handles clinical data, so vulnerabilities are monitored in layers.
Each layer catches what the previous one misses.

| Layer | Catches | Where results appear |
|---|---|---|
| Dependabot alerts + weekly updates | known vulnerable dependencies (GitHub Advisory Database) | Security tab; fixes arrive in the weekly Dependabot PRs against `prototype` ([[maintenance/dependencies\|dependencies]]) |
| Dependency review (every PR) | a PR that *adds* a vulnerable dependency; blocks at high+ | PR check |
| OSV-Scanner (push, weekly) | all lockfiles against OSV (covers more ecosystems/advisories) | Security tab (code scanning) |
| CodeQL `security-extended` | vulnerable code patterns in Python, JS/TS, Rust, Actions | Security tab |
| TruffleHog | committed secrets (verified and unknown) | job failure |
| GitHub secret scanning + push protection | secrets, blocked before they are pushed | Security tab, push rejection |
| zizmor + actionlint | insecure or broken GitHub Actions workflows | Security tab, job failure |
| OpenSSF Scorecard | supply-chain posture (branch protection, pinning, reviews ...) | Security tab |
| Weekly health report | anything open, across all repositories, in one list | `ecosystem-health` issue |

On the free plan, code scanning (SARIF upload) is available for public
repositories only. The reusable workflow skips uploads and CodeQL for private
repositories automatically; the scanners still run and fail the job on findings.

## One-time setup

1. **Organization defaults** (Settings → Code security): enable Dependabot
   alerts, secret scanning and push protection for
   new repositories, and require 2FA for members.
2. **Existing repositories**: `lx-eco settings` shows what is missing,
   `lx-eco settings --apply` applies it (needs admin rights). This also turns
   Dependabot security updates off; see [[maintenance/dependencies|dependencies]] for why.
3. **Branch protection** for `main` and `prototype`: set it per repository or
   as an organization ruleset; the report checks both.
4. **`ECOSYSTEM_TOKEN` secret** in the hub environment `ecosystem-health` for
   the health workflow. Create the environment under Settings → Environments,
   set *Deployment branches* to the default branch only, and store the secret
   there, not as a repository secret: a repository secret is readable by any
   workflow pushed on a branch. Delete an old repository secret of the same
   name afterwards. The default `GITHUB_TOKEN` cannot read other repositories'
   alerts. Create a fine-grained
   token (or better, a GitHub App) owned by `wg-lux`, scoped to the ecosystem
   repositories, with read access to *Administration, Contents, Pull requests,
   Actions, Dependabot alerts, Code scanning alerts, Secret scanning alerts*,
   and write access to *Issues* on `lx-ecosystem` only.
5. Optional `ECOSYSTEM_BOT_TOKEN` (GitHub App) so that lockfile-maintenance PRs
   trigger CI.

## When an alert appears

1. **Critical/high, reachable**: fix within 7 days; patch release of the
   component, then a hub patch release (`vYYYY.MM.N+1`).
2. **Medium/low or not reachable**: fix in the next regular release, or dismiss
   the alert in GitHub with a written justification.
3. **Leaked secret**: rotate it first, then remove it from the history if needed.
   Treat any exposure of patient data as a data-protection incident and follow
   the institutional procedure.

## Local checks

```bash
lx-eco audit                      # all components, table + action items
lx-eco audit --fail-on high       # exit 1 on critical/high alerts
osv-scanner scan source -r components/endoreg-db
```
