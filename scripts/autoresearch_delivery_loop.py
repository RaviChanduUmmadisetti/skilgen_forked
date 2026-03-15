#!/usr/bin/env python3
"""Requirements-driven delivery loop inspired by autoresearch workflows.

The loop is:
1. Read the requirements source.
2. Generate or refresh docs, skills, and starter code.
3. Run tests.
4. Optionally create a branch, commit, push, and open a PR.
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from skilgen.delivery import run_delivery


def run_command(command: list[str], cwd: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(command, cwd=cwd, check=False, text=True, capture_output=True)


def ensure_git_repo(root: Path) -> None:
    if not (root / ".git").exists():
        raise SystemExit("This workspace is not a git repository yet. Initialize or clone the repo before using git automation flags.")


def maybe_git_flow(root: Path, branch: str, remote: str, base: str, push: bool, open_pr: bool) -> dict[str, str]:
    ensure_git_repo(root)
    results: dict[str, str] = {}
    run_command(["git", "checkout", "-B", branch], root)
    results["branch"] = branch
    if push:
        push_result = run_command(["git", "push", "-u", remote, branch], root)
        if push_result.returncode != 0:
            raise SystemExit(push_result.stderr.strip() or "git push failed")
        results["push"] = "ok"
    if open_pr:
        if shutil.which("gh") is None:
            raise SystemExit("GitHub CLI (`gh`) is required to open a PR automatically.")
        pr_result = run_command(
            ["gh", "pr", "create", "--base", base, "--head", branch, "--title", f"Requirements delivery: {branch}", "--body", "Automated requirements-driven delivery update."],
            root,
        )
        if pr_result.returncode != 0:
            raise SystemExit(pr_result.stderr.strip() or "gh pr create failed")
        results["pr"] = pr_result.stdout.strip()
    return results


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate code from requirements, test it, and optionally prepare git delivery.")
    parser.add_argument("--requirements", required=True)
    parser.add_argument("--project-root", default=".")
    parser.add_argument("--test-command", default="python3 -m unittest discover -s tests")
    parser.add_argument("--branch", default="codex/requirements-delivery")
    parser.add_argument("--remote", default="origin")
    parser.add_argument("--base", default="develop")
    parser.add_argument("--push", action="store_true")
    parser.add_argument("--open-pr", action="store_true")
    args = parser.parse_args()

    root = Path(args.project_root).resolve()
    generated = run_delivery(args.requirements, root)

    test_parts = args.test_command.split()
    test_result = run_command(test_parts, root)
    if test_result.returncode != 0:
        raise SystemExit(test_result.stdout + test_result.stderr)

    git_results = {}
    if args.push or args.open_pr:
        git_results = maybe_git_flow(root, args.branch, args.remote, args.base, args.push, args.open_pr)

    print(
        json.dumps(
            {
                "generated_files": [str(path) for path in generated],
                "tests": {"command": args.test_command, "status": "passed"},
                "git": git_results,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
