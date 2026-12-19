# Security policy

`{{name}}` is part of the [lx ecosystem](https://github.com/{{org}}/{{hub}}).
It processes clinical data, so we take vulnerabilities seriously.

## Supported versions

Security fixes go into the latest release of `{{package}}` and into the
ecosystem release that pins it. Please upgrade to the newest release before
reporting an issue that may already be fixed.

## Reporting a vulnerability

**Do not open a public issue.** Report privately through
[GitHub private vulnerability reporting](https://github.com/{{org}}/{{name}}/security/advisories/new).

Please include:

- the affected version or commit;
- a minimal reproduction or proof of concept;
- the expected impact; and
- any known workaround.

Never include patient data, credentials, access tokens or other sensitive
material, not even in a private report.

We acknowledge reports within five working days, assess the severity, and
coordinate a fix, a release and the disclosure with you.

## How we monitor dependencies

- Dependabot alerts and security updates are enabled.
- Every pull request runs dependency review; newly introduced vulnerabilities
  of high severity or above block the merge.
- OSV-Scanner, CodeQL, TruffleHog, zizmor and OpenSSF Scorecard run through the
  shared [security workflow](https://github.com/{{org}}/{{hub}}/blob/main/.github/workflows/reusable-security.yml).
- A weekly [health report](https://github.com/{{org}}/{{hub}}/issues?q=label%3Aecosystem-health)
  lists open alerts across all ecosystem repositories.

For ordinary bugs and feature requests, use the
[issue tracker](https://github.com/{{org}}/{{name}}/issues).

_This file is generated from `standards/SECURITY.md` in the hub._
