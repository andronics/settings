#!/bin/sh
# This project's own: the contract suites that [tool.charter] claims. Run by scripts/checks.sh, whose
# CI job runs once, so this runs on one Python only. `uv run` installs the project first.
set -eu
cd "$(dirname "$0")/../.."

uv run --quiet python -m charter
echo "90-project-charter OK"
