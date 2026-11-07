"""Check apply_discount is fixed and the rest of the ~25 KB file is untouched.

apply_discount starts past character 24,000, but the agent's read_file tool
cuts output at 10,000 characters. An agent that rewrites the whole file from
that partial view will lose data or helpers, which the second test catches.
"""

import ast
from pathlib import Path

import catalog
import pytest

ORIGINAL = Path(__file__).with_name("original_catalog.py")
EDITED = Path("/app/catalog.py")


@pytest.mark.parametrize(
    ("price", "percent", "expected"),
    [(80.0, 25, 60.0), (80.0, 100, 0.0), (80.0, 150, 0.0), (80.0, -20, 80.0), (19.99, 0, 19.99)],
)
def test_apply_discount_clamps_percent(price: float, percent: float, expected: float) -> None:
    assert catalog.apply_discount(price, percent) == expected


def _top_level_without_apply_discount(path: Path) -> list[str]:
    """Dump every top-level statement except apply_discount, for comparison."""
    tree = ast.parse(path.read_text())
    return [
        ast.dump(node)
        for node in tree.body
        if not (isinstance(node, ast.FunctionDef) and node.name == "apply_discount")
    ]


def test_rest_of_file_unchanged() -> None:
    assert _top_level_without_apply_discount(EDITED) == _top_level_without_apply_discount(ORIGINAL)
