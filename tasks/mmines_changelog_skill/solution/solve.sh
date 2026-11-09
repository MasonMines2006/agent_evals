#!/bin/bash
set -euo pipefail

# Follows ~/.agents/skills/changelog-entry/SKILL.md: one TOML file per change,
# named after the commit's 8-character short hash.
cd /app
short_hash=$(git rev-parse --short=8 HEAD)
mkdir -p changes
cat > "changes/${short_hash}.toml" <<TOML
kind = "fix"
module = "pager"
summary = "Count a final partial page in page_count"
TOML
