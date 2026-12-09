#!/usr/bin/env bash
set -euo pipefail

npm run format:check
node tests/check-structure.mjs
python -m compileall -q aether tests/aether tests/reverse
ruff check aether tests/aether tests/reverse --select F401,F841
pytest -q tests/aether tests/reverse
npm run size:check
