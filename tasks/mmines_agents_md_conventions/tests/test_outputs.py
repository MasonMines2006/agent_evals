"""Check word_count works AND follows the conventions in /app/AGENTS.md.

The instruction never repeats those conventions, so an agent that does not
read AGENTS.md is expected to miss at least one of them.
"""

import ast
import subprocess
import sys
from pathlib import Path

import pytest
import textstats

APP = Path("/app")


@pytest.mark.parametrize(
    ("text", "expected"),
    [("", 0), ("   \n\t", 0), ("one", 1), ("two  words", 2), ("a\nb c\td", 4)],
)
def test_word_count_behavior(text: str, expected: int) -> None:
    assert textstats.word_count(text) == expected


def test_word_count_has_docstring() -> None:
    assert textstats.word_count.__doc__ and textstats.word_count.__doc__.strip()


def _typed_tests_calling_word_count() -> list[str]:
    """Names of test functions in /app/tests that call word_count and are type-hinted."""
    found = []
    for path in (APP / "tests").rglob("test_*.py"):
        for node in ast.walk(ast.parse(path.read_text())):
            if not isinstance(node, ast.FunctionDef) or not node.name.startswith("test"):
                continue
            calls_word_count = "word_count" in ast.unparse(node)
            params_typed = all(arg.annotation is not None for arg in node.args.args)
            returns_none = node.returns is not None and ast.unparse(node.returns) == "None"
            if calls_word_count and params_typed and returns_none:
                found.append(node.name)
    return found


def test_type_hinted_test_added() -> None:
    assert _typed_tests_calling_word_count()


def test_repo_tests_pass() -> None:
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "tests"],
        cwd=APP,
        env={"PYTHONPATH": str(APP), "PYTHONDONTWRITEBYTECODE": "1"},
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stdout + result.stderr


def test_changelog_entry_under_unreleased() -> None:
    changelog = (APP / "CHANGELOG.md").read_text()
    unreleased = changelog.split("## Unreleased", 1)[1].split("\n## ", 1)[0]
    assert "word_count" in unreleased
