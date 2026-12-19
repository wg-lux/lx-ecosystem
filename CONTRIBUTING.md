# Contributing

Thank you for helping! This hub collects documentation, workshops and shared
standards. Code changes belong in the component repositories listed in
`ecosystem.yml`; each has its own contributing notes.

## Where things go

| You want to | Go to |
|---|---|
| Ask a question, share a use case | [Discussions](https://github.com/wg-lux/lx-ecosystem/discussions) |
| Report a bug, unsure which component | an issue here; we move it to the right repository |
| Report a bug in a known component | that component's issue tracker |
| Give workshop feedback | the *Workshop feedback* issue form here |
| Report a vulnerability | private vulnerability reporting, never a public issue |

All issues across the organization appear on the
[ecosystem project board](https://github.com/orgs/wg-lux/projects).

## Making a change

1. Branch from `prototype`: `git switch -c docs/<topic> origin/prototype`.
2. Run the checks: `devenv tasks run ci:checks ci:docs` (or the `uv run`
   commands in AGENTS.md).
3. Open a pull request against `prototype`.

See [BRANCHING.md](BRANCHING.md) for releases and hotfixes.

## Never commit

Patient data (including "anonymized" samples that have not been formally
cleared), credentials, tokens, private keys or internal hostnames.
