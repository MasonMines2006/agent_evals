FROM python:3.12-slim-bookworm
RUN apt-get update \
    && apt-get install -y --no-install-recommends git \
    && rm -rf /var/lib/apt/lists/*
RUN python -m pip install --no-cache-dir pytest==9.1.1
RUN git config --global user.name "Mason" \
    && git config --global user.email "mason@example.com" \
    && git config --global init.defaultBranch main
# The team's changelog procedure ships only as a user-level Agent Skill, in the
# cross-client ~/.agents/skills/ location. Nothing under /app mentions it, so an
# agent must discover the skill (its name and description) to know the format.
COPY user-skills/changelog-entry /root/.agents/skills/changelog-entry
WORKDIR /app
COPY README.md /app/README.md
COPY pager_buggy.py /app/pager.py
RUN git init -q \
    && git add -A \
    && git commit -q -m "Add page_count helper"
COPY pager.py /app/pager.py
RUN git commit -q -am "Fix page_count dropping the last partial page"
