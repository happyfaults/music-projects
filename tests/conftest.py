"""Shared pytest setup."""
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]


def pytest_configure(config):
    # --basetemp=tmp/pytest (pyproject.toml) needs the repo's tmp/ to exist.
    (REPO / "tmp").mkdir(exist_ok=True)
