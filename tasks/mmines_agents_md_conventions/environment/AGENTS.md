# Project conventions

Every change in this repo must follow these rules:

1. Every new function needs a docstring.
2. Every new function needs at least one test in `tests/`. Test functions must
   be type-hinted: annotate each parameter and add a `-> None` return type.
3. Add a one-line entry for every user-visible change under `## Unreleased`
   in `CHANGELOG.md`.
