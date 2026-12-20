---
title: "Ecosystem project board"
---

One GitHub Project, **LX Ecosystem**, owned by the `wg-lux` organization,
tracks development across every component. Issues stay in the repository whose
code they concern; the board collects them in one place, adds planning fields
and shows them by week, component and area.

The board is defined as code in `project.yml` in the hub. Change fields and
views there, not by hand, and apply the change with `lx-eco project`.

## Fields

| Field | Values | Who sets it |
|---|---|---|
| Status | Triage, Backlog, Ready, In progress, In review, Blocked, Done | Triage on sync; people afterwards; GitHub sets Done when an issue closes |
| Priority | P0 critical, P1 this week, P2 this month, P3 when there is time | the person triaging |
| Component | every component in `ecosystem.yml`, plus `lx-ecosystem` | prefilled from the repository; change it for hub issues about one component |
| Layer | the layers in `ecosystem.yml`, plus cross-cutting | prefilled from the component |
| Area | clinical workflow, data and terminology, anonymization and privacy, infrastructure and deployment, CI/CD and releases, documentation, security | the person triaging |
| Size | XS (under an hour) to XL (more than a week: split it) | the assignee |
| Week | weekly iterations, Monday to Sunday, titled like the due-date milestones ("Week 52 (21-27 Dec 2026)") | prefilled from the issue's milestone; people afterwards |
| Start date, Target date | dates for the roadmap | Target date prefilled from the milestone's due date |

Prefilling never overwrites a value someone has set.

## Views

| View | Shows | Use it for |
|---|---|---|
| Triage | open items with status Triage | the weekly triage |
| This week | board of the current week | the weekly sync and daily work |
| Board | everything not done or in triage, by status | overall flow |
| By component | open items grouped by component | what is open where, before a release |
| By area | open items grouped by area | workstreams across repositories |
| Roadmap | items with a target date, by area | longer-term planning |
| My work | your open items, by priority | personal to-do list |

## Weekly routine

1. **Monday, triage (20 min).** In *Triage*, give every item a priority, an
   area, an assignee and a week, then move it to Backlog or Ready. Close
   duplicates and questions that are answered. This replaces the triage row in
   [[recurring-tasks|Recurring tasks]].
2. **Monday, plan the week.** In *This week*, check that each person's load is
   realistic (sizes). Move what will not happen to a later week instead of
   leaving it behind.
3. **During the week.** Move your items to In progress, In review (pull request
   open) and Blocked (say what blocks it in a comment). Link the pull request
   to its issue (`Fixes #12`) so it shows on the card.
4. **Friday or the next Monday.** Everything still open in the past week gets a
   new week or goes back to Backlog.

Rules of thumb:

- Every open item has an assignee and a week, like the due-date milestones the
  repositories already use. Unplanned items stay in Backlog.
- Work that spans components gets one issue in the hub (Component
  `lx-ecosystem`) with sub-issues in the component repositories.
- Ideas without a repository yet can be draft items on the board; convert them
  to issues once someone picks them up.

## Setting it up and keeping it in sync

Run these locally from the hub, logged in to `gh` as an organization member who
may create projects. The `project` scope is not in `gh`'s default login:

```bash
gh auth refresh -s project
uv run python scripts/lx_eco.py project              # what would change
uv run python scripts/lx_eco.py project --apply      # create project, fields, views; link repositories
uv run python scripts/lx_eco.py project sync          # which open issues would be added or prefilled
uv run python scripts/lx_eco.py project sync --apply
```

Both commands are safe to re-run. They only add: they never delete or rename a
field, option or view. Once items exist, a missing option (for example a new
component in `ecosystem.yml`) is reported for you to add in the project
settings, because replacing options through the API can clear values that are
already set. `project sync` skips pull requests and issues labelled
`dependencies`; change that under `sync` in `project.yml`.

### Scheduled sync

The workflow `.github/workflows/project-sync.yml` runs `project sync --apply`
in the hub every weekday at 05:45 UTC, so new issues reach *Triage* without
anyone running the script. Start it by hand under Actions → *Project board
sync* → Run workflow; by hand it is a dry run unless you untick *dry-run*. The
job summary lists what was added or prefilled. It never creates or changes
fields, options or views: run `project --apply` locally for that.

It needs the secret `LX_PROJECT_TOKEN` in the hub environment
`project-sync`; without it the run fails. The default `GITHUB_TOKEN` cannot
reach organization projects. Create the environment under Settings →
Environments, set *Deployment branches* to the default branch only and store the
secret there, not as a repository secret. A repository secret would be readable
by any workflow pushed on a branch; the environment keeps the token with
reviewed code. The job also refuses to run from any other branch, so a manual
run must be started from the default branch. Use a fine-grained
token owned by `wg-lux` (or a GitHub App installed on the organization) with:

- organization permission *Projects*: read and write;
- repository permissions *Issues* and *Metadata*: read, on the repositories
  listed in `project.yml`.

A repository the token cannot read is printed as `skipped` in the job log
instead of failing the run; check the summary after adding a repository.

### Once, in the project's web settings

The API cannot configure these, so set them by hand after the first `--apply`:

- **Workflows.** Keep *Item closed* and *Pull request merged* (set Status to
  Done) on. Set *Item added to project* to Status Triage. Turn on *Auto-add to
  project* for each repository with the filter `is:issue is:open
  -label:dependencies`. GitHub limits how many auto-add workflows a plan allows;
  the scheduled sync covers repositories beyond that limit.
- **Roadmap view.** Choose Start date and Target date as the date fields and
  Week as the zoom.
- **Insights.** Optional charts: open items by status over time, items per
  component.
- **Access.** The project is private; give the team write access under Manage
  access.

If the Week field could not be created through the API, create an iteration
field named Week with a one-week duration starting on Monday 21 December 2026,
then run `project sync` again.
