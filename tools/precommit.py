#!/usr/bin/env python3
"""Pre-commit checks, run by .githooks/pre-commit (enable once per clone:
`git config core.hooksPath .githooks`).

Blocks the commit when, among the staged files:
  1. any audio file or anything under a refs/ folder is staged (gitignored, but `git add -f` gets past that);
  2. a staged prompt doc (`<project>/**/lyrics/<Song>-v<N>[letter].md`) fails tools/check_prompt.py.
     The staged content is checked, not the working copy. Older docs with other names are not checked:
     they predate the rules and are never edited. Pure renames (e.g. moving a folder) are not re-checked;
  3. tools/, tests/, pyproject.toml or uv.lock changed and `pytest` fails.

Run by hand: uv run tools/precommit.py
Skip once (humans only, never agents): git commit --no-verify
"""
from __future__ import annotations

import re
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_prompt  # noqa: E402

AUDIO = re.compile(r"\.(wav|mp3|aiff?|flac|m4a|ogg)$", re.I)
PROMPT_DOC = re.compile(r"(^|/)lyrics/[^/]+-v\d+[A-Za-z]?\.md$")
PYTEST_TRIGGERS = re.compile(r"^(tools/|tests/|pyproject\.toml$|uv\.lock$)")


def blocked_paths(paths: list[str]) -> list[str]:
    return [p for p in paths if AUDIO.search(p) or re.search(r"(^|/)refs(/|$)", p)]


def prompt_docs(paths: list[str]) -> list[str]:
    return [p for p in paths if PROMPT_DOC.search(p)]


def needs_pytest(paths: list[str]) -> bool:
    return any(PYTEST_TRIGGERS.search(p) for p in paths)


def staged_paths(repo: Path) -> list[str]:
    out = subprocess.run(
        ["git", "diff", "--cached", "--name-status", "--diff-filter=ACMR", "-M", "-z"],
        cwd=repo, check=True, capture_output=True).stdout.decode()
    return parse_name_status(out)


def parse_name_status(raw: str) -> list[str]:
    """Staged paths whose content changed, from `git diff --name-status -z`.

    A pure rename (R100) is skipped: moving a folder must not re-check old docs
    whose content is untouched. A rename with edits (R<100) or a copy yields its new path.
    """
    fields = [f for f in raw.split("\0") if f]
    paths, i = [], 0
    while i < len(fields):
        status = fields[i]
        if status[0] in "RC":
            new = fields[i + 2]
            if status != "R100":
                paths.append(new)
            i += 3
        else:
            paths.append(fields[i + 1])
            i += 2
    return paths


def staged_text(repo: Path, path: str) -> str:
    return subprocess.run(["git", "show", f":{path}"], cwd=repo, check=True,
                          capture_output=True).stdout.decode("utf-8")


def check_staged_docs(repo: Path, docs: list[str]) -> list[str]:
    """Failure messages for staged prompt docs; empty when all pass."""
    failures = []
    scratch = repo / "tmp" / "precommit"   # repo-local scratch (AGENTS.md), gitignored
    scratch.mkdir(parents=True, exist_ok=True)
    try:
        for doc in docs:
            p = scratch / Path(doc).name
            p.write_text(staged_text(repo, doc), encoding="utf-8")
            _, errors, _ = check_prompt.check(p)
            failures += [f"{doc}: {e}" for e in errors]
    finally:
        shutil.rmtree(scratch, ignore_errors=True)
    return failures


def run(repo: Path, pytest_cmd: list[str] | None = None) -> int:
    paths = staged_paths(repo)
    failed = False

    blocked = blocked_paths(paths)
    if blocked:
        failed = True
        print("pre-commit: audio / refs must never be committed:", *blocked, sep="\n  ")

    failures = check_staged_docs(repo, prompt_docs(paths))
    if failures:
        failed = True
        print("pre-commit: prompt docs fail tools/check_prompt.py:", *failures, sep="\n  ")

    if needs_pytest(paths):
        cmd = pytest_cmd or [sys.executable, "-m", "pytest", "-q"]
        if subprocess.run(cmd, cwd=repo).returncode != 0:
            failed = True
            print("pre-commit: tests failed (uv run pytest)")

    return 1 if failed else 0


def main() -> int:
    top = subprocess.run(["git", "rev-parse", "--show-toplevel"], check=True,
                         capture_output=True, text=True).stdout.strip()
    return run(Path(top))


if __name__ == "__main__":
    sys.exit(main())
