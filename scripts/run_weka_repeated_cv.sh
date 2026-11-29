#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
RUNNER="$ROOT/scripts/run_weka_experiments.sh"
BASE_OUT="$ROOT/experiments/weka"

for seed in 1 7 42; do
  if [[ "$seed" == "1" ]]; then
    output="$BASE_OUT"
  else
    output="$BASE_OUT/repeated/seed_$seed"
  fi
  echo "=== Repeated 10-fold CV: seed $seed ==="
  SEED="$seed" OUT="$output" bash "$RUNNER"
done

"$ROOT/.venv/bin/python" "$ROOT/scripts/aggregate_weka_repeats.py"
"$ROOT/.venv/bin/python" "$ROOT/scripts/plot_weka_results.py"
echo "Repeated Weka evaluation complete."
