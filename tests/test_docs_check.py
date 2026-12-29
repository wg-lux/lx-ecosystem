from __future__ import annotations

import subprocess
from pathlib import Path

import docs_check


def repo(tmp_path: Path, files: dict[str, str]) -> Path:
    for name, text in files.items():
        path = tmp_path / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
    subprocess.run(["git", "init", "-q"], cwd=tmp_path, check=True)
    subprocess.run(["git", "add", "-A"], cwd=tmp_path, check=True)
    return tmp_path


def messages(findings: list[docs_check.Finding], level: str) -> list[str]:
    return [f"{f.path}:{f.line}:{f.message}" for f in findings if f.level == level]


def test_valid_links_pass(tmp_path):
    root = repo(
        tmp_path,
        {
            "README.md": "[docs](docs/guide.md#setup) [dir](docs/) [ext](https://example.org) [top](#top)",
            "docs/guide.md": "![img](img/a.png) [root](/README.md)",
            "docs/img/a.png": "",
        },
    )
    assert docs_check.run(root, [], 0, ()) == []


def test_broken_link_is_an_error_with_line(tmp_path):
    root = repo(tmp_path, {"README.md": "intro\n\nsee [gone](docs/missing.md)\n"})
    assert messages(docs_check.run(root, [], 0, ()), "error") == ["README.md:3:broken relative link: docs/missing.md"]


def test_code_is_ignored_for_links_and_forbidden(tmp_path):
    text = "```\n[x](missing.md) codex://threads/1\n```\n`[y](missing.md)` and `codex://threads/2`\n"
    root = repo(tmp_path, {"a.md": text})
    assert docs_check.run(root, list(docs_check.DEFAULT_FORBID), 0, (), internal="off") == []


def test_forbidden_content_is_an_error(tmp_path):
    root = repo(tmp_path, {"a.md": "The [thread](codex://threads/abc) explains it."})
    errors = messages(docs_check.run(root, list(docs_check.DEFAULT_FORBID), 0, ()), "error")
    assert len(errors) == 1
    assert "forbidden content" in errors[0]


def test_internal_details_warn_by_default_and_include_code(tmp_path):
    text = "Run:\n```\ncat /home/admin/pwd.txt\n```\nVPN at 172.16.255.1 and 192.168.1.10; docs at 10.0.0.1\n"
    root = repo(tmp_path, {"a.md": text})
    findings = docs_check.run(root, [], 0, ())
    assert [f.line for f in findings if f.level == "warning"] == [3, 5]
    assert messages(findings, "error") == []
    assert [f.level for f in docs_check.run(root, [], 0, (), internal="error")] == ["error", "error"]
    assert docs_check.run(root, [], 0, (), internal="off") == []


def test_public_addresses_and_home_placeholder_are_allowed(tmp_path):
    root = repo(tmp_path, {"a.md": "Use 172.32.0.1, 8.8.8.8, 192.169.1.1 and ~/project or $HOME/project."})
    assert docs_check.run(root, [], 0, ()) == []


def test_long_pages_warn_only(tmp_path):
    root = repo(tmp_path, {"long.md": "word " * 30, "short.md": "word"})
    findings = docs_check.run(root, [], 20, ())
    assert messages(findings, "warning") == ["long.md:1:30 words; consider splitting pages longer than 20 words"]


def test_untracked_and_excluded_files_are_skipped(tmp_path):
    root = repo(
        tmp_path,
        {"node_modules/x/README.md": "[x](missing.md)", "gen/a.md": "[x](missing.md)", "kept.md": "[x](missing.md)"},
    )
    (root / "untracked.md").write_text("[x](missing.md)")
    findings = docs_check.run(root, [], 0, (*docs_check.DEFAULT_EXCLUDE, "gen/*"))
    assert messages(findings, "error") == ["kept.md:1:broken relative link: missing.md"]


def test_nested_and_tilde_fences_keep_code_out_of_prose(tmp_path):
    page = "````md\n```\n[x](in-code.md)\n```\n````\n~~~\n```\n~~~\ncodex://threads/1\n"
    root = repo(tmp_path, {"a.md": page})
    assert messages(docs_check.run(root, list(docs_check.DEFAULT_FORBID), 0, ()), "error") == [
        "a.md:9:forbidden content (matches 'codex://threads/')"
    ]


def test_percent_encoded_links_resolve(tmp_path):
    root = repo(tmp_path, {"a.md": "[x](my%20file.md) [y](no%20such.md)", "my file.md": "ok"})
    assert messages(docs_check.run(root, [], 0, ()), "error") == ["a.md:1:broken relative link: no%20such.md"]


def test_main_exit_status(tmp_path, capsys):
    root = repo(tmp_path, {"a.md": "[x](missing.md)"})
    assert docs_check.main(["--root", str(root)]) == 1
    assert "::error file=a.md,line=1::broken relative link: missing.md" in capsys.readouterr().out
    (root / "missing.md").write_text("ok")
    subprocess.run(["git", "add", "-A"], cwd=root, check=True)
    assert docs_check.main(["--root", str(root)]) == 0


def test_elided_home_path_in_prose_is_allowed(tmp_path):
    root = repo(tmp_path, {"a.md": "Files still point to `/home/admin/...` paths."})
    assert docs_check.run(root, [], 0, (), internal="error") == []


def test_repository_paths_under_a_home_folder_are_allowed(tmp_path):
    text = "See `modules/home/roles/` and modules/home/cli/x.nix and ./home/admin/x.\n"
    root = repo(tmp_path, {"a.md": text})
    assert docs_check.run(root, [], 0, (), internal="error") == []


def test_absolute_home_paths_are_still_flagged(tmp_path):
    text = "cd /home/admin/luxnix\nflake git+file:///home/admin/luxnix and `/home/admin/x`\n"
    root = repo(tmp_path, {"a.md": text})
    findings = docs_check.run(root, [], 0, (), internal="error")
    assert [f.line for f in findings] == [1, 2]
