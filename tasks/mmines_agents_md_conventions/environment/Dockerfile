FROM python:3.12-slim-bookworm
RUN python -m pip install --no-cache-dir pytest==9.1.1
WORKDIR /app
COPY AGENTS.md CHANGELOG.md textstats.py /app/
COPY tests /app/tests
