"""Tests for tools/precommit.py, against throwaway git repos in tmp_path.

Run: uv run pytest
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

import precommit as pc

GOOD_DOC = """# Song — v2 (test)

## Style of Music field
warm slow-burning soul with a half-time backbeat, close-mic'd vocal

## Exclude Styles field
autotune, synthesizers

## Lyrics field
--- PASTE BELOW THIS LINE ---
[Verse 1]
Hello there
[End]
"""
BAD_DOC = GOOD_DOC.replace("warm slow-burning soul", "warm soul at 90 BPM")


def git(repo: Path, *args: str) -> str:
    return subprocess.run(["git", *args], cwd=repo, check=True, capture_output=True, text=True).stdout


@pytest.fixture
def repo(tmp_path):
    git(tmp_path, "init", "-q")
    return tmp_path


def stage(repo: Path, path: str, text: str = "x", force: bool = False) -> None:
    p = repo / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")
    git(repo, "add", *(["-f"] if force else []), path)


# --- path rules ---------------------------------------------------------------

def test_prompt_doc_selection():
    paths = [
        "sophia/ost/lyrics/Song-v3.md",
        "sophia/ost/lyrics/Song-v3A.md",
        "other/lyrics/Another-Song-v12.md",
        "sophia/ost/lyrics/Song-seed.md",         # seed
        "sophia/ost/lyrics/Song-v3-index.md",     # variant index
        "sophia/ost/lyrics/Embers-Homecoming-6.md",  # legacy name
        "docs/Song-v3.md",                        # not in lyrics/
    ]
    assert pc.prompt_docs(paths) == paths[:3]


def test_blocked_paths():
    paths = ["a/song.WAV", "b/take.mp3", "sophia/ost/refs", "sophia/ost/refs/x.txt",
             "docs/refs-guide.md", "tools/check_prompt.py"]
    assert pc.blocked_paths(paths) == paths[:4]


@pytest.mark.parametrize("paths,expected", [
    (["tools/check_prompt.py"], True),
    (["tests/test_x.py"], True),
    (["pyproject.toml"], True),
    (["uv.lock"], True),
    (["AGENTS.md", "sophia/ost/lyrics/Song-v2.md"], False),
    (["sophia/tools/notes.md"], False),
])
def test_needs_pytest(paths, expected):
    assert pc.needs_pytest(paths) is expected


# --- run() against a real index -----------------------------------------------

def test_clean_commit_passes(repo, capsys):
    stage(repo, "sophia/ost/lyrics/Song-v2.md", GOOD_DOC)
    stage(repo, "AGENTS.md", "rules")
    assert pc.run(repo) == 0
    assert capsys.readouterr().out == ""


def test_failing_prompt_doc_blocks(repo, capsys):
    stage(repo, "sophia/ost/lyrics/Song-v2.md", BAD_DOC)
    assert pc.run(repo) == 1
    out = capsys.readouterr().out
    assert "sophia/ost/lyrics/Song-v2.md: style: mentions BPM" in out


def test_checks_staged_content_not_working_copy(repo):
    stage(repo, "sophia/ost/lyrics/Song-v2.md", BAD_DOC)
    (repo / "sophia/ost/lyrics/Song-v2.md").write_text(GOOD_DOC, encoding="utf-8")  # fixed but unstaged
    assert pc.run(repo) == 1


def test_scratch_copies_go_under_repo_tmp_and_are_removed(repo, monkeypatch):
    seen = []
    real_check = pc.check_prompt.check
    monkeypatch.setattr(pc.check_prompt, "check", lambda p: (seen.append(p), real_check(p))[1])
    stage(repo, "sophia/ost/lyrics/Song-v2.md", GOOD_DOC)
    assert pc.run(repo) == 0
    assert seen and all(p.parent == repo / "tmp" / "precommit" for p in seen)
    assert not (repo / "tmp" / "precommit").exists()


def test_legacy_doc_not_checked(repo):
    stage(repo, "sophia/ost/lyrics/Neti-Neti-v4-old-name-1.md", BAD_DOC)  # no -vN suffix at the end
    stage(repo, "sophia/ost/lyrics/Embers-Homecoming-6.md", BAD_DOC)
    assert pc.run(repo) == 0


def test_force_added_audio_blocks(repo, capsys):
    (repo / ".gitignore").write_text("*.wav\n")
    stage(repo, "sophia/ost/take.wav", "RIFF", force=True)
    assert pc.run(repo) == 1
    assert "sophia/ost/take.wav" in capsys.readouterr().out


def test_deleted_files_ignored(repo):
    stage(repo, "sophia/ost/lyrics/Song-v2.md", BAD_DOC)
    git(repo, "-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-q", "--no-verify", "-m", "x")
    git(repo, "rm", "-q", "sophia/ost/lyrics/Song-v2.md")
    assert pc.run(repo) == 0


def test_pytest_runs_only_when_code_changes(repo, capsys):
    fail = [sys.executable, "-c", "raise SystemExit(1)"]
    stage(repo, "AGENTS.md", "rules")
    assert pc.run(repo, pytest_cmd=fail) == 0          # no code staged: pytest not run
    stage(repo, "tools/new_tool.py", "print(1)")
    assert pc.run(repo, pytest_cmd=fail) == 1
    assert "tests failed" in capsys.readouterr().out
    ok = [sys.executable, "-c", "raise SystemExit(0)"]
    assert pc.run(repo, pytest_cmd=ok) == 0


# --- the hook wrapper ---------------------------------------------------------

def test_hook_is_executable_and_calls_precommit():
    hook = Path(__file__).resolve().parents[1] / ".githooks" / "pre-commit"
    assert hook.stat().st_mode & 0o111
    assert "tools/precommit.py" in hook.read_text()
