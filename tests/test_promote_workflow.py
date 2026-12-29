"""Run the promotion script from the reusable workflow against a fake `gh`."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = ROOT / ".github/workflows/reusable-promote.yml"

FAKE_GH = """#!/usr/bin/env python3
import json, os, subprocess, sys

args = sys.argv[1:]
path = args[1]
if "PATCH" in args:
    sys.exit("the dry run must not move a branch")
if "/check-runs" in path:
    runs = json.loads(os.environ["FAKE_RUNS"])
    data = {"total_count": len(runs), "check_runs": runs}
elif "/status" in path:
    data = {"total_count": 0, "state": "pending"}
elif "/compare/" in path:
    data = {"status": "ahead", "ahead_by": 1}
elif "/branches/" in path:
    data = {"commit": {"sha": "a" * 40}}
else:
    data = [{"sha": "b" * 40}]
query = args[args.index("--jq") + 1] if "--jq" in args else "."
subprocess.run(["jq", "-r", query], input=json.dumps(data), text=True, check=True)
"""


def check(name: str, conclusion: str, app: str = "github-actions") -> dict:
    return {
        "name": name,
        "status": "completed",
        "conclusion": conclusion,
        "app": {"slug": app},
    }


def promote(tmp_path: Path, runs: list[dict], ignore: str = "") -> str:
    """Return the job summary of a dry run with these check runs."""
    steps = yaml.safe_load(WORKFLOW.read_text())["jobs"]["promote"]["steps"]
    script = next(step["run"] for step in steps if step.get("id") == "promote")
    fake = tmp_path / "gh"
    fake.write_text(FAKE_GH)
    fake.chmod(0o755)
    summary = tmp_path / "summary"
    env = {
        "PATH": f"{tmp_path}{os.pathsep}{os.environ['PATH']}",
        "FAKE_RUNS": json.dumps(runs),
        "GITHUB_OUTPUT": str(tmp_path / "output"),
        "GITHUB_STEP_SUMMARY": str(summary),
        "REPO": "wg-lux/example",
        "SOURCE": "prototype",
        "TARGET": "main",
        "IGNORE": ignore,
        "REQUIRED": "",
        "MIN_CHECKS": "1",
        "MAX_CANDIDATES": "30",
        "DRY_RUN": "true",
    }
    subprocess.run(["bash", "-c", script], env=env, check=True)
    return summary.read_text()


@pytest.mark.skipif(shutil.which("jq") is None, reason="needs jq")
@pytest.mark.parametrize(
    ("runs", "ignore", "promoted"),
    [
        ([check("tests", "success")], "", True),
        ([check("tests", "success"), check("Dependabot", "failure")], "", True),
        # Input entries still work next to the built-in rule.
        ([check("tests", "success"), check("nightly", "failure")], "nightly", True),
        ([check("tests", "failure"), check("Dependabot", "success")], "", False),
        # A Dependabot result alone does not make a commit tested.
        ([check("Dependabot", "success")], "", False),
        ([check("tests", "success"), check("Dependabot", "failure", "x")], "", False),
    ],
)
def test_promotion_ignores_only_dependabot_jobs(tmp_path, runs, ignore, promoted):
    summary = promote(tmp_path, runs, ignore)
    assert summary.startswith("Dry run: would" if promoted else "No promotion")
