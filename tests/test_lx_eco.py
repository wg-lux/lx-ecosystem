from __future__ import annotations

import subprocess
from collections import Counter
from pathlib import Path, PurePosixPath

import lx_eco
import pytest
import yaml

ROOT = Path(__file__).resolve().parent.parent


def manifest(**overrides):
    raw = {
        "org": "wg-lux",
        "hub": "lx-ecosystem",
        "layers": ["foundation", "services", "applications"],
        "components": [
            {"name": "base", "layer": "foundation", "languages": ["python"], "summary": "b"},
            {"name": "svc", "layer": "services", "languages": ["rust"], "summary": "s", "depends_on": ["base"]},
            {"name": "app", "layer": "applications", "languages": ["python"], "summary": "a", "depends_on": ["svc"]},
        ],
    }
    raw.update(overrides)
    return lx_eco.Manifest.parse(raw)


# ----------------------------------------------------------------- manifest


def test_real_manifest_is_valid():
    m = lx_eco.Manifest.load(ROOT / "ecosystem.yml")
    assert lx_eco.validate_manifest(m) == []
    assert m.get("endoreg-db").track == "main"
    assert m.get("lx-report-parser").track == "init"
    assert m.get("endoreg-db").target_branch == "prototype"


def test_valid_manifest_has_no_errors():
    assert lx_eco.validate_manifest(manifest()) == []


def test_unknown_dependency_and_layer():
    m = manifest(
        components=[{"name": "x", "layer": "nowhere", "languages": ["cobol"], "summary": "", "depends_on": ["ghost"]}]
    )
    errors = "\n".join(lx_eco.validate_manifest(m))
    assert "unknown layer" in errors
    assert "unknown language" in errors
    assert "summary is empty" in errors
    assert "unknown component 'ghost'" in errors


def test_dependabot_hold_needs_known_ecosystem_and_reason():
    hold = {"ecosystem": "pip", "package": "torchaudio", "reason": " "}
    m = manifest(
        components=[
            {
                "name": "x",
                "layer": "services",
                "languages": [],
                "summary": "x",
                "depends_on": [],
                "dependabot_hold": [hold],
            }
        ]
    )
    errors = "\n".join(lx_eco.validate_manifest(m))
    assert "unknown ecosystem 'pip'" in errors
    assert "torchaudio needs a reason" in errors


def test_lower_layer_must_not_depend_on_higher_layer():
    m = manifest(
        components=[
            {"name": "base", "layer": "foundation", "languages": [], "summary": "b", "depends_on": ["app"]},
            {"name": "app", "layer": "applications", "languages": [], "summary": "a"},
        ]
    )
    assert any("higher layer" in e for e in lx_eco.validate_manifest(m))


def test_cycles_are_reported():
    m = manifest(
        components=[
            {"name": "a", "layer": "services", "languages": [], "summary": "a", "depends_on": ["b"]},
            {"name": "b", "layer": "services", "languages": [], "summary": "b", "depends_on": ["a"]},
        ]
    )
    assert any("dependency cycle" in e for e in lx_eco.validate_manifest(m))


def test_dependents():
    assert manifest().dependents("base") == ["svc"]


# ----------------------------------------------------------------- git refs

LS_REMOTE = """\
aaaa\trefs/heads/main
bbbb\trefs/heads/prototype
1111\trefs/tags/v0.9.0
2222\trefs/tags/v0.10.0
3333\trefs/tags/v0.10.0^{}
4444\trefs/tags/nightly
"""


def test_parse_ls_remote_prefers_peeled_commits():
    heads, tags = lx_eco.parse_ls_remote(LS_REMOTE)
    assert heads == {"main": "aaaa", "prototype": "bbbb"}
    assert tags["v0.10.0"] == "3333"
    assert tags["v0.9.0"] == "1111"


def test_latest_release_tag_uses_version_order_and_ignores_non_versions():
    _, tags = lx_eco.parse_ls_remote(LS_REMOTE)
    assert lx_eco.latest_release_tag(tags) == "v0.10.0"
    assert lx_eco.latest_release_tag({"v2026.12.17": "x", "v2026.9.1": "y"}) == "v2026.12.17"
    assert lx_eco.latest_release_tag({"nightly": "x"}) is None


@pytest.mark.parametrize(
    ("pinned_tag", "latest", "pinned", "tip", "state"),
    [
        ("v1", "v1", "a", "a", "current"),
        ("v1", "v2", "a", "b", "behind (v1 -> v2)"),
        (None, "v2", "a", "b", "untagged pin (latest v2)"),
        (None, None, "a", "a", "no releases"),
        (None, None, None, "a", "not added"),
    ],
)
def test_status_state(pinned_tag, latest, pinned, tip, state):
    s = lx_eco.Status("c", pinned, pinned_tag, latest, tip, None)
    assert s.state == state


# ----------------------------------------------------------------- dependabot


def make_repo(tmp_path: Path) -> Path:
    repo = tmp_path / "repo"
    for rel in [
        "uv.lock",
        "rust/Cargo.lock",
        "frontend/package-lock.json",
        "frontend/Dockerfile",
        "frontend/node_modules/dep/package-lock.json",  # vendored: ignored
        "vendored-models/uv.lock",  # nested submodule: ignored
        ".github/workflows/ci.yml",
    ]:
        (repo / rel).parent.mkdir(parents=True, exist_ok=True)
        (repo / rel).write_text("")
    subprocess.run(["git", "init", "-q", str(repo)], check=True)
    (repo / ".gitmodules").write_text(
        '[submodule "vendored-models"]\n\tpath = vendored-models\n\turl = https://example.invalid/x.git\n'
    )
    return repo


def test_detect_ecosystems_skips_vendored_and_nested_submodules(tmp_path):
    eco = lx_eco.detect_ecosystems(make_repo(tmp_path))
    assert eco == {
        "uv": ["/"],
        "cargo": ["/rust"],
        "npm": ["/frontend"],
        "docker": ["/frontend"],
        "github-actions": ["/"],
        "gitsubmodule": ["/"],
    }


def _git(repo, *args):
    subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True)


def test_detect_ecosystems_ignores_orphaned_submodule_entries(tmp_path):
    # endoreg-db kept a .gitmodules entry (one commented out, one active) after its
    # lx-data-models gitlink was removed; Dependabot then failed with "not found".
    repo = tmp_path / "orphan"
    (repo / ".github" / "workflows").mkdir(parents=True)
    (repo / ".github" / "workflows" / "ci.yml").write_text("")
    (repo / ".gitmodules").write_text(
        '# [submodule "old"]\n# \tpath = old\n'
        '[submodule "lx-data-models"]\n\tpath = lx-data-models\n\turl = https://example.invalid/x\n'
        '[submodule "spaced"]\n\tpath = "vendor/my models"\n\turl = https://example.invalid/y\n'
    )
    _git(repo.parent, "init", "-q", str(repo))
    _git(repo, "add", ".gitmodules", ".github")
    # A local checkout at the old path is not a submodule: the index has no gitlink.
    (repo / "lx-data-models").mkdir()
    assert lx_eco.declared_submodules(repo) == []
    assert "gitsubmodule" not in lx_eco.detect_ecosystems(repo)

    sha = "0" * 39 + "1"
    _git(repo, "update-index", "--add", "--cacheinfo", f"160000,{sha},vendor/my models")
    assert lx_eco.declared_submodules(repo) == ["vendor/my models"]
    assert lx_eco.detect_ecosystems(repo)["gitsubmodule"] == ["/"]


def test_declared_submodules_matches_non_ascii_gitlinks(tmp_path):
    # git quotes non-ASCII paths in ls-files output unless -z is used.
    repo = tmp_path / "unicode"
    repo.mkdir()
    (repo / ".gitmodules").write_text('[submodule "c"]\n\tpath = libs/café\n\turl = https://example.invalid/c\n')
    _git(repo.parent, "init", "-q", str(repo))
    _git(repo, "add", ".gitmodules")
    _git(repo, "update-index", "--add", "--cacheinfo", f"160000,{'0' * 39 + '1'},libs/café")
    assert lx_eco.declared_submodules(repo) == ["libs/café"]


def test_declared_submodules_ignores_an_enclosing_repository_index(tmp_path):
    outer = tmp_path / "outer"
    repo = outer / "component"
    repo.mkdir(parents=True)
    (repo / ".gitmodules").write_text('[submodule "m"]\n\tpath = m\n\turl = https://example.invalid/m\n')
    (repo / "m").mkdir()
    _git(tmp_path, "init", "-q", str(outer))
    _git(outer, "add", "component/.gitmodules")
    assert lx_eco.declared_submodules(repo) == ["m"]


def test_declared_submodules_fails_when_git_cannot_read_the_index(tmp_path):
    repo = tmp_path / "broken"
    repo.mkdir()
    (repo / ".gitmodules").write_text('[submodule "m"]\n\tpath = m\n\turl = https://example.invalid/m\n')
    (repo / "m").mkdir()
    (repo / ".git").write_text("gitdir: /nonexistent\n")  # git refuses this checkout
    with pytest.raises(SystemExit, match="cannot read the git index"):
        lx_eco.declared_submodules(repo)


def test_declared_submodules_without_index_uses_directories(tmp_path):
    repo = tmp_path / "plain"
    repo.mkdir()
    (repo / ".gitmodules").write_text('[submodule "m"]\n\tpath = "my models"\n\turl = https://example.invalid/x\n')
    assert lx_eco.declared_submodules(repo) == []
    (repo / "my models").mkdir()
    assert lx_eco.declared_submodules(repo) == ["my models"]


def test_rendered_dependabot_is_valid_yaml_with_policy(tmp_path):
    text = lx_eco.render_dependabot(make_repo(tmp_path), target_branch="prototype", timezone="Europe/Berlin")
    assert text.startswith(lx_eco.GENERATED_HEADER)
    cfg = yaml.safe_load(text)
    assert cfg["version"] == 2
    by_eco = {u["package-ecosystem"]: u for u in cfg["updates"]}
    assert set(by_eco) == {"github-actions", "uv", "cargo", "npm", "docker", "gitsubmodule"}
    assert all(u["target-branch"] == "prototype" for u in cfg["updates"])
    assert by_eco["uv"]["cooldown"] == {"default-days": 7}
    assert all(u["cooldown"] == {"default-days": 7} for u in cfg["updates"])
    assert by_eco["cargo"]["groups"]["minor-and-patch"]["update-types"] == ["minor", "patch"]
    assert all(by_eco[e]["allow"] == [{"dependency-type": "all"}] for e in ("uv", "cargo", "npm"))
    assert "allow" not in by_eco["github-actions"]
    assert by_eco["cargo"]["directories"] == ["/rust"]
    assert all("ignore" not in u for u in cfg["updates"])


def test_held_dependency_is_ignored_in_its_ecosystem_only(tmp_path):
    hold = lx_eco.Hold(ecosystem="uv", package="torchaudio", reason="Follows torch.")
    text = lx_eco.render_dependabot(
        make_repo(tmp_path), target_branch="prototype", timezone="Europe/Berlin", holds=(hold,)
    )
    by_eco = {u["package-ecosystem"]: u for u in yaml.safe_load(text)["updates"]}
    assert by_eco["uv"]["ignore"] == [{"dependency-name": "torchaudio"}]
    assert "# Follows torch." in text
    assert all("ignore" not in u for name, u in by_eco.items() if name != "uv")


# ----------------------------------------------------------------- standards & docs


def test_security_template_renders_every_placeholder():
    m = lx_eco.Manifest.load(ROOT / "ecosystem.yml")
    text = lx_eco.render_template((ROOT / "standards" / "SECURITY.md").read_text(), m, m.get("lx-data-models"))
    assert "{{" not in text
    assert "`lx-dtypes`" in text
    assert "https://github.com/wg-lux/lx-data-models/security/advisories/new" in text


def test_absolutize_links():
    md = "See [guide](docs/guide.md), ![logo](./img/logo.png), [site](https://x.org), [top](#top), [abs](/root)."
    out = lx_eco.absolutize_links(md, "wg-lux", "endoreg-db", "main")
    assert "(https://github.com/wg-lux/endoreg-db/blob/main/docs/guide.md)" in out
    assert "(https://github.com/wg-lux/endoreg-db/raw/main/img/logo.png)" in out
    assert "(https://x.org)" in out
    assert "(#top)" in out
    assert "(/root)" in out


def test_absolutize_nested_badges_and_reference_links():
    md = "[![License](https://img.shields.io/x.svg)](LICENSE)\n[ref]: docs/a.md\n[web]: https://x.org\n"
    out = lx_eco.absolutize_links(md, "o", "r", "main")
    assert "(https://img.shields.io/x.svg)](https://github.com/o/r/blob/main/LICENSE)" in out
    assert "[ref]: https://github.com/o/r/blob/main/docs/a.md" in out
    assert "[web]: https://x.org" in out


def test_mermaid_graph_has_every_edge():
    m = manifest()
    graph = lx_eco.dependency_mermaid(m)
    assert "svc --> base" in graph
    assert "app --> svc" in graph


def test_issue_template_matches_manifest():
    m = lx_eco.Manifest.load(ROOT / "ecosystem.yml")
    assert lx_eco.check_issue_template(m, ROOT / ".github" / "ISSUE_TEMPLATE" / "bug-report.yml") == []


def test_issue_template_drift_is_reported(tmp_path):
    form = tmp_path / "bug.yml"
    form.write_text(
        yaml.safe_dump({"body": [{"id": "component", "attributes": {"options": ["not sure", "base", "old"]}}]})
    )
    errors = lx_eco.check_issue_template(manifest(), form)
    assert "bug.yml: component dropdown lacks app" in errors
    assert "bug.yml: component dropdown lists unknown old" in errors


def test_root_branching_matches_standard():
    assert (ROOT / "BRANCHING.md").read_text() == (ROOT / "standards" / "BRANCHING.md").read_text()


def test_failing_workflows_uses_latest_run_per_file_and_skips_dependabot_jobs():
    runs = [
        {
            "name": "CI",
            "path": ".github/workflows/ci.yml",
            "status": "completed",
            "conclusion": "success",
            "event": "push",
        },
        {
            "name": "CI",
            "path": ".github/workflows/ci.yml",
            "status": "completed",
            "conclusion": "failure",
            "event": "push",
        },
        {"name": "Docs", "path": ".github/workflows/docs.yml", "status": "in_progress", "conclusion": None},
        {"name": "Docs", "path": ".github/workflows/docs.yml", "status": "completed", "conclusion": "failure"},
        {
            "name": "uv in /. - Update #1",
            "path": "dynamic/dependabot",
            "status": "completed",
            "conclusion": "failure",
            "event": "dynamic",
        },
    ]
    assert lx_eco.failing_workflows(runs) == ["Docs"]


def test_unreachable_repository_yields_one_item():
    items = lx_eco.action_items([lx_eco.Audit(component="lx-ecosystem", visibility="unreachable (HTTP 404)")], [])
    assert items == ["lx-ecosystem: repository unreachable (HTTP 404)"]


# ----------------------------------------------------------------- vault


def write(vault: Path, rel: str, text: str) -> None:
    path = vault / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


@pytest.mark.parametrize(
    ("inner", "target"),
    [
        ("page", "page"),
        ("folder/page#Heading", "folder/page"),
        ("page|Label", "page"),
        ("page\\|Label", "page"),
        ("page#^block|x", "page"),
        ("#Heading", ""),
        ("diagram.png", "diagram.png"),
    ],
)
def test_wikilink_target(inner, target):
    assert lx_eco.wikilink_target(inner) == target


def test_valid_vault_passes(tmp_path):
    write(
        tmp_path,
        "index.md",
        "---\ntitle: Home\n---\n[[guide]] [[sub/index\\|Sub]] ![[img.png]] [[#top]] [md](guide.md)\n",
    )
    write(tmp_path, "guide.md", "---\ntitle: Guide\n---\n`[[not-a-link]]`\n```\n[[also-not]]\n```\n")
    write(tmp_path, "sub/index.md", "---\ntitle: Sub\n---\n[[Guide]]\n")
    write(tmp_path, "attachments/img.png", "")
    write(tmp_path, "decisions/0001-x.md", "---\ntitle: X\nstatus: accepted\ndate: 2026-12-19\n---\n")
    write(tmp_path, "templates/t.md", "---\ntitle: <% tp.file.title %>\n---\n[[<% x %>]]\n")
    write(tmp_path, ".obsidian/app.json", "{}")
    assert lx_eco.check_vault(tmp_path) == []


def test_vault_problems_are_reported(tmp_path):
    write(tmp_path, "index.md", "no frontmatter [[missing]] [[templates/t]] [gone](gone.md)\n")
    write(tmp_path, "templates/t.md", "")
    write(tmp_path, "decisions/0001-x.md", "---\ntitle: X\nstatus: maybe\ndate: soon\n---\n")
    errors = lx_eco.check_vault(tmp_path)
    assert "docs/index.md: missing `title` property" in errors
    assert "docs/index.md: broken link [[missing]]" in errors
    assert "docs/index.md: [[templates/t]] links to a folder that is not published" in errors
    assert "docs/index.md: broken link (gone.md)" in errors
    assert any("`status` must be one of" in e for e in errors)
    assert "docs/decisions/0001-x.md: `date` must be YYYY-MM-DD" in errors


def test_real_vault_is_valid():
    assert lx_eco.check_vault(ROOT / "docs") == []


def test_frontmatter_quotes_wikilinks():
    text = lx_eco.frontmatter({"title": "x", "depends_on": ["[[lx-data-models]]"]})
    props, _ = lx_eco.split_frontmatter(text + "\nbody")
    assert props == {"title": "x", "depends_on": ["[[lx-data-models]]"]}


# ----------------------------------------------------------------- component docs import


def convert(text: str, pages=("guide.md", "ops/backup.md"), assets=("img/arch.png",)):
    m = lx_eco.Manifest.load(ROOT / "ecosystem.yml")
    return lx_eco.convert_component_doc(
        text,
        m,
        m.get("endoreg-db"),
        PurePosixPath("ops/backup.md"),
        "abc123",
        {PurePosixPath(p) for p in pages},
        lambda path: path.as_posix() in assets,
    )


def test_convert_component_doc_title_and_provenance():
    page, title = convert("# Backup and recovery\n\nText.\n")
    props, body = lx_eco.split_frontmatter(page)
    assert title == "Backup and recovery"
    assert props["title"] == "Backup and recovery"
    assert props["component"] == "endoreg-db"
    assert props["source"] == "https://github.com/wg-lux/endoreg-db/blob/abc123/docs/ops/backup.md"
    assert "# Backup" not in body


def test_convert_component_doc_links():
    page, _ = convert(
        "# T\n"
        "See [the\nguide](../guide.md#setup), [code](../../endoreg_db/models.py), ![d](../img/arch.png),\n"
        "[outside](../../../elsewhere.md), [web](https://x.org), [[guide|Guide]].\n"
        "| [g](../guide.md) |\n"
        "```\n[keep](../guide.md)\n```\n"
    )
    assert "[[components/endoreg-db/docs/guide#setup|the guide]]" in page
    assert "[code](https://github.com/wg-lux/endoreg-db/blob/abc123/endoreg_db/models.py)" in page
    assert "![d](../img/arch.png)" in page  # copied asset, relative link kept
    assert "[outside]" not in page and "outside" in page  # escapes the repository: text only
    assert "[web](https://x.org)" in page
    assert "[[components/endoreg-db/docs/guide|Guide]]" in page
    assert "| [[components/endoreg-db/docs/guide\\|g]] |" in page
    assert "```\n[keep](../guide.md)\n```" in page


def test_import_component_docs_and_toc(tmp_path):
    m = lx_eco.Manifest.load(ROOT / "ecosystem.yml")
    c = m.get("lx-ai")
    src = tmp_path / "components" / "lx-ai" / "docs"
    write(src, "index.md", "# Overview\n[Train](guides/train.md)\n")
    write(src, "guides/train.md", "# Training a model\n")
    write(src, "guides/plot.png", "png")
    write(src, ".vitepress/config.md", "# skipped\n")
    imported = lx_eco.import_component_docs(m, tmp_path, c, "v0.1.4")
    out = tmp_path / "docs" / "components" / "lx-ai" / "docs"
    assert sorted(str(rel) for rel, _ in imported) == ["guides/train.md", "index.md"]
    assert (out / "guides" / "plot.png").exists()
    assert not (out / ".vitepress").exists()
    assert "[[components/lx-ai/docs/guides/train|Train]]" in (out / "index.md").read_text()
    toc = lx_eco.docs_toc(c, imported)
    assert "- [[components/lx-ai/docs/index|Overview]]" in toc
    assert "- **guides/**" in toc
    assert "  - [[components/lx-ai/docs/guides/train|Training a model]]" in toc


def test_ambiguous_short_links_are_reported_but_root_paths_win(tmp_path):
    write(tmp_path, "setup.md", "---\ntitle: Setup\n---\n")
    write(tmp_path, "components/a/setup.md", "---\ntitle: A setup\n---\n")
    write(tmp_path, "guide.md", "---\ntitle: G\n---\n[[setup]]\n")
    write(tmp_path, "notes/x.md", "---\ntitle: X\n---\n")
    write(tmp_path, "components/b/x.md", "---\ntitle: B x\n---\n")
    write(tmp_path, "index.md", "---\ntitle: I\n---\n[[x]] [[notes/x]]\n")
    errors = lx_eco.check_vault(tmp_path)
    assert errors == ["docs/index.md: ambiguous link [[x]]; use the path, e.g. [[folder/x]]"]


# ----------------------------------------------------------------- project


def real_project_spec():
    m = lx_eco.Manifest.load(ROOT / "ecosystem.yml")
    return lx_eco.load_project_spec(ROOT / "project.yml", m)


def test_real_project_spec_is_valid():
    spec = real_project_spec()
    assert lx_eco.validate_project_spec(spec) == []
    assert [o.name for o in spec.single_select["Component"]][-1] == "lx-ecosystem"
    assert "endoreg-db" in [o.name for o in spec.single_select["Component"]]
    assert [o.name for o in spec.single_select["Layer"]][-1] == lx_eco.CROSS_CUTTING
    assert spec.repos[-1] == "lx-ecosystem"


def test_week_iteration_titles_match_milestones():
    import datetime as dt

    assert lx_eco.week_iteration(dt.date(2026, 12, 21)).title == "Week 52 (21-27 Dec 2026)"
    assert lx_eco.week_iteration(dt.date(2026, 12, 28)).title == "Week 53 (28 Dec 2026-3 Jan 2027)"
    assert lx_eco.week_iteration(dt.date(2027, 1, 25)).title == "Week 4 (25-31 Jan 2027)"
    assert lx_eco.week_iteration(dt.date(2027, 3, 29)).title == "Week 13 (29 Mar-4 Apr 2027)"


def test_project_spec_validation_catches_mistakes():
    spec = real_project_spec()
    bad_view = lx_eco.ViewSpec("X", "kanban", "", ("Nope",), "Target date", "Missing", ("Priority", "up"))
    broken = dataclasses_replace(
        spec,
        views=(*spec.views, bad_view, spec.views[0]),
        status=spec.status[1:],
        iteration_start=spec.iteration_start.replace(day=22),
        single_select={**spec.single_select, "Priority": (lx_eco.SelectOption("P0", "TEAL", ""),) * 2},
    )
    errors = "\n".join(lx_eco.validate_project_spec(broken))
    for expected in (
        "unknown layout 'kanban'",
        "unknown field 'Nope'",
        "columns must be a single-select field",
        "unknown group_by field 'Missing'",
        "sort_by must be",
        "view 'Triage' is listed 2 times",
        "first status must be Triage",
        "is not a Monday",
        "unknown color 'TEAL'",
        "option 'P0' is listed 2 times",
    ):
        assert expected in errors


def dataclasses_replace(obj, **changes):
    import dataclasses

    return dataclasses.replace(obj, **changes)


def test_project_plan_for_new_project_creates_everything():
    spec = real_project_spec()
    plan = lx_eco.project_plan(spec, lx_eco.ProjectState.new(), set(spec.repos) - {"lx-ai"})
    kinds = Counter(a.kind for a in plan)
    assert plan[0].kind == "create-project"
    assert kinds["create-view"] == len(spec.views)
    assert kinds["link-repo"] == len(spec.repos) - 1
    assert any(a.kind == "warn" and "lx-ai" in a.label for a in plan)
    assert any(a.kind == "set-options" and a.field == "Status" for a in plan)
    created = {a.field for a in plan if a.kind == "create-field"}
    assert created == {*spec.single_select, *spec.dates, spec.iteration_name}


def test_project_plan_is_empty_when_project_matches():
    spec = real_project_spec()
    fields = {
        name: lx_eco.ProjectField(name, 1, name, "SINGLE_SELECT", {o.name: o.name for o in opts})
        for name, opts in [("Status", spec.status), *spec.single_select.items()]
    }
    for name in spec.dates:
        fields[name] = lx_eco.ProjectField(name, 1, name, "DATE")
    fields[spec.iteration_name] = lx_eco.ProjectField(spec.iteration_name, 1, spec.iteration_name, "ITERATION")
    state = lx_eco.ProjectState("P", 1, "u", fields, frozenset(v.name for v in spec.views), frozenset(spec.repos), 10)
    assert lx_eco.project_plan(spec, state, set(spec.repos)) == []

    # With items on the board, missing options are reported, never replaced through the API.
    comp = fields["Component"]
    fields["Component"] = dataclasses_replace(comp, options={k: v for k, v in comp.options.items() if k != "lx-ai"})
    plan = lx_eco.project_plan(spec, dataclasses_replace(state, fields=fields), set(spec.repos))
    assert [(a.kind, a.field) for a in plan] == [("warn", "Component")]
    assert "lx-ai" in plan[0].label


def test_sync_values_fill_only_empty_fields():
    import datetime as dt

    spec = real_project_spec()
    weeks = spec.iterations()
    issue = lx_eco.SyncIssue("I_1", "endoreg-db", 7, "t", dt.date(2026, 12, 27))
    assert lx_eco.sync_values(issue, {}, spec, weeks) == {
        "Status": "Triage",
        "Component": "endoreg-db",
        "Layer": "platform",
        "Target date": "2026-12-27",
        "Week": "Week 52 (21-27 Dec 2026)",
    }
    current = {"Status": "In progress", "Component": "luxnix", "Layer": "x", "Target date": "2027-01-10", "Week": "w"}
    assert lx_eco.sync_values(issue, current, spec, weeks) == {}

    hub_issue = lx_eco.SyncIssue("I_2", "lx-ecosystem", 1, "t", None)
    assert lx_eco.sync_values(hub_issue, {"Status": "Backlog"}, spec, weeks) == {
        "Component": "lx-ecosystem",
        "Layer": lx_eco.CROSS_CUTTING,
    }


def test_view_body_uses_field_database_ids():
    spec = real_project_spec()
    fields = {n: lx_eco.ProjectField(n, i, n, "SINGLE_SELECT") for i, n in enumerate(sorted(spec.field_names), 1)}
    board = next(v for v in spec.views if v.layout == "board")
    body = lx_eco._view_body(board, fields)
    assert body["layout"] == "board"
    assert body["vertical_group_by"] == [fields["Status"].database_id]
    assert body["visible_fields"] == [fields[f].database_id for f in board.fields]
    roadmap = next(v for v in spec.views if v.layout == "roadmap")
    assert "visible_fields" not in lx_eco._view_body(roadmap, fields)
    with pytest.raises(lx_eco.GhError):
        lx_eco._view_body(board, {})


def test_project_spec_default_iteration_start_is_a_monday(tmp_path):
    raw = yaml.safe_load((ROOT / "project.yml").read_text())
    del raw["iteration"]["start"]
    (tmp_path / "project.yml").write_text(yaml.safe_dump(raw))
    m = lx_eco.Manifest.load(ROOT / "ecosystem.yml")
    spec = lx_eco.load_project_spec(tmp_path / "project.yml", m)
    assert spec.iteration_start.weekday() == 0
    assert lx_eco.validate_project_spec(spec) == []


def test_project_spec_rejects_generated_fields_in_single_select(tmp_path):
    raw = yaml.safe_load((ROOT / "project.yml").read_text())
    raw["single_select"]["Layer"] = [{"name": "custom", "color": "GRAY"}]
    (tmp_path / "project.yml").write_text(yaml.safe_dump(raw))
    m = lx_eco.Manifest.load(ROOT / "ecosystem.yml")
    errors = lx_eco.validate_project_spec(lx_eco.load_project_spec(tmp_path / "project.yml", m))
    assert errors == ["project.yml: remove single_select Layer; its options are generated from ecosystem.yml"]
