#!/bin/bash
set -euo pipefail

# Follows /app/AGENTS.md: docstring, a type-hinted test, and a changelog entry.
cat >> /app/textstats.py <<'PY'


def word_count(text: str) -> int:
    """Return the number of whitespace-separated words in text."""
    return len(text.split())
PY

cat >> /app/tests/test_textstats.py <<'PY'


def test_word_count() -> None:
    assert textstats.word_count("") == 0
    assert textstats.word_count("two words") == 2
PY

python - <<'PY'
from pathlib import Path

path = Path("/app/CHANGELOG.md")
text = path.read_text()
path.write_text(text.replace("## Unreleased\n", "## Unreleased\n\n- Add `word_count`.\n", 1))
PY
