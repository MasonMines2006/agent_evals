---
name: changelog-entry
description: How this team records changes in its changelog. Use whenever you are asked to add, write, or update a changelog entry or release note for a change or commit.
---

# Changelog entries

We do not keep a `CHANGELOG.md`. Release tooling builds the changelog from one
small TOML file per change, so never create or edit `CHANGELOG.md`.

## Steps

1. Find the commit the entry is about and take its 8-character short hash:
   `git rev-parse --short=8 <commit>` (for the latest commit, `<commit>` is `HEAD`).
2. Create `changes/<short-hash>.toml` at the repository root. Create the
   `changes/` folder if it does not exist.
3. Write exactly these three keys:

   ```toml
   kind = "fix"
   module = "parser"
   summary = "Handle an empty header line in parse_header"
   ```

   - `kind`: one of `fix`, `feature`, `docs`, `chore`. A bug fix is `fix`.
   - `module`: the name of the Python module the change touches, without `.py`.
   - `summary`: one sentence, under 80 characters, no trailing period.
4. Do not change any other file.
