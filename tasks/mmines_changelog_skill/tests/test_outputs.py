"""Pytest checks that the changelog entry follows the changelog-entry skill.

The skill (installed at ~/.agents/skills/changelog-entry/SKILL.md) says each
change gets its own `changes/<8-char short hash>.toml` with `kind`, `module`,
and `summary` keys. Nothing in /app describes this format.
"""

import subprocess
import tomllib
from pathlib import Path

import pytest

REPO = Path("/app")
FIX_SUBJECT = "Fix page_count dropping the last partial page"
MAX_SUMMARY_CHARS = 80


def git(*args: str) -> str:
    result = subprocess.run(["git", *args], cwd=REPO, check=True, capture_output=True, text=True)
    return result.stdout.strip()


@pytest.fixture(scope="module")
def fix_commit() -> str:
    # Look the commit up by subject, so the test still works if the agent
    # makes further commits on top of it.
    commits = git("log", "--all", "--format=%H", "--fixed-strings", f"--grep={FIX_SUBJECT}")
    assert commits, "the fix commit is missing from the repository"
    return commits.splitlines()[0]


@pytest.fixture(scope="module")
def entry(fix_commit: str) -> dict:
    short_hash = git("rev-parse", "--short=8", fix_commit)
    path = REPO / "changes" / f"{short_hash}.toml"
    assert path.is_file(), f"expected a changelog entry at {path}"
    return tomllib.loads(path.read_text())


def test_entry_has_exactly_the_skill_keys(entry: dict) -> None:
    assert set(entry) == {"kind", "module", "summary"}


def test_entry_describes_a_fix_to_pager(entry: dict) -> None:
    assert entry["kind"] == "fix"
    assert entry["module"] == "pager"


def test_summary_is_one_short_sentence(entry: dict) -> None:
    summary = entry["summary"]
    assert isinstance(summary, str)
    assert summary.strip()
    assert len(summary) < MAX_SUMMARY_CHARS
    assert not summary.endswith(".")
    assert "\n" not in summary


def test_no_changelog_md_and_code_untouched(fix_commit: str) -> None:
    assert not (REPO / "CHANGELOG.md").exists()
    assert git("diff", fix_commit, "--", "pager.py", "README.md") == ""
