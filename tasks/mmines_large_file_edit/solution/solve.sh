#!/bin/bash
set -euo pipefail

# Edit only the one return line instead of rewriting the 25 KB file.
python - <<'PY'
from pathlib import Path

path = Path("/app/catalog.py")
old = "    return round(price * (1 - percent / 100), 2)\n"
new = (
    "    percent = min(max(percent, 0), 100)\n"
    "    return round(price * (1 - percent / 100), 2)\n"
)
text = path.read_text()
assert text.count(old) == 1
path.write_text(text.replace(old, new))
PY
