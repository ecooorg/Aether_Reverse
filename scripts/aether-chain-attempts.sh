#!/usr/bin/env bash
# Runs up to CHAIN_MAX further controlled test-evolution attempts in the same job, right after the previous one.
# Every attempt re-checks the 300 ceiling, stops when an attempt did not record itself (the counter did not grow) and
# stops after three attempts in a row without test_validated. A rolled-back attempt exits 1 by design and does not stop it. Evidence is committed after each attempt exactly as in the workflow step.
set -uo pipefail
max="${CHAIN_MAX:-3}"
state=aether/state/test_evolution_trial.json

decide() {
  python3 - <<'PY'
import json
try:
    state = json.load(open("aether/state/test_evolution_trial.json"))
except (OSError, ValueError):
    print("stop:state_unreadable"); raise SystemExit
if int(state.get("attempt_count") or 0) >= 300:
    print("stop:budget_exhausted"); raise SystemExit
recent = [item.get("status") for item in (state.get("attempt_history") or [])[-2:]] + [state.get("status")]
if len(recent) == 3 and "test_validated" not in recent:
    print("stop:three_attempts_without_validation"); raise SystemExit
print("go")
PY
}

persist() {
  keep_db=$(python3 - <<'PY'
import json
try:
    state = json.load(open("aether/state/test_evolution_trial.json"))
except Exception:
    print("yes"); raise SystemExit
attempts = int(state.get("attempt_count") or 0)
passed = (state.get("remote_checks") or {}).get("ok") is True
print("yes" if passed or attempts % 10 == 0 else "no")
PY
)
  git add -A aether/state
  if [ "$keep_db" = "yes" ]; then git add -A aether/memory; else git restore --worktree --staged -- aether/memory 2>/dev/null || true; fi
  if ! git diff --cached --quiet; then
    git commit -m "chore(aether): retain controlled test-evolution evidence"
    git fetch origin main && git rebase origin/main && git push origin HEAD:main
  fi
}

count() { python3 -c 'import json;print(json.load(open("aether/state/test_evolution_trial.json")).get("attempt_count",0))' 2>/dev/null || echo -1; }

for i in $(seq 1 "$max"); do
  verdict=$(decide)
  if [ "$verdict" != "go" ]; then echo "Chain stops before extra attempt $i: $verdict"; break; fi
  echo "Chain: starting extra attempt $i of $max"
  python3 -B - <<'PY' || { echo "Chain stops: baseline observations failed"; break; }
from aether.bridge.controlled import run_controlled_suite
for index in range(7):
    report = run_controlled_suite()
    if report.get("status") != "completed":
        raise SystemExit(f"baseline_observation_{index + 1}_failed:{report.get('errors')}")
PY
  before=$(count)
  python3 -B -m aether.scripts.run_test_evolution
  after=$(count)
  if [ "$after" = "$before" ]; then echo "Chain stops: the attempt recorded nothing"; break; fi
  persist || { echo "Chain stops: evidence push failed"; break; }
done
