#!/usr/bin/env bash
set -euo pipefail

npm run format:check
node tests/check-structure.mjs
python -m compileall -q aether tests/aether tests/reverse
# Ruff's F rule family is the complete Pyflakes-equivalent check, not only unused imports/locals.
ruff check aether tests/aether tests/reverse --select F
pytest -q tests/aether tests/reverse
npm run size:check
