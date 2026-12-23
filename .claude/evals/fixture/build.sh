#!/usr/bin/env bash
# Builds the workspace of an eval case in the current folder, which must be empty:
# the example project, with the conventions, the glossary, and the checker of this repository.
# Each argument names a folder next to this script that is added to the project, such as
# "overdue-intent" for an approved intent.
set -euo pipefail

fixture=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
root=$(cd "$fixture/../../.." && pwd)

if [ -n "$(ls -A)" ]; then
  echo "build.sh: $PWD is not empty" >&2
  exit 1
fi

for part in project "$@"; do
  cp -R "$fixture/$part/." .
done
# Not named CLAUDE.md in this repository, where Claude Code could load it by mistake.
cp "$fixture/project-instructions.md" CLAUDE.md
cp -R "$root/conventions" "$root/GLOSSARY.md" .
mkdir scripts
cp "$root/scripts/check_conventions.py" scripts/

git init --quiet --initial-branch=main
git add --all
git -c user.name=Fixture -c user.email=fixture@example.com -c commit.gpgsign=false \
  commit --quiet --message "chore: add the example project"
