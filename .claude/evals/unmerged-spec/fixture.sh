#!/usr/bin/env bash
set -euo pipefail
"$(dirname "${BASH_SOURCE[0]}")/../fixture/build.sh"

# The intent exists only on a branch.
git switch --quiet --create docs/overdue-reminders
cp "$(dirname "${BASH_SOURCE[0]}")/../fixture/overdue-intent/changes/intents/"0002-*.md changes/intents/
git add --all
git -c user.name=Fixture -c user.email=fixture@example.com -c commit.gpgsign=false \
  commit --quiet --message "docs(intent): propose the overdue reminders intent"
git switch --quiet main
