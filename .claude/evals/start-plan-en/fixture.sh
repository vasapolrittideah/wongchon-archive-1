#!/usr/bin/env bash
set -euo pipefail
"$(dirname "${BASH_SOURCE[0]}")/../fixture/build.sh" overdue-intent overdue-spec
