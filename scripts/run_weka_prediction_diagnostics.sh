#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
WEKA_DIR="${WEKA_DIR:-$HOME/.local/share/weka/weka-3-8-7}"
WEKA_JAR="${WEKA_JAR:-$WEKA_DIR/weka.jar}"
WEKA_DEPS="${WEKA_DEPS:-$HOME/.local/share/weka/deps/extracted/usr/share/java}"
JAVA_BIN="${JAVA_BIN:-java}"
BASE="$ROOT/experiments/weka"
PRED="$BASE/predictions"
CLASSPATH="$WEKA_JAR:$WEKA_DEPS/*"
JAVA_COMPAT=(--add-opens java.base/java.lang=ALL-UNNAMED)
if [[ ! -f "$WEKA_JAR" ]]; then echo "Weka JAR not found: $WEKA_JAR" >&2; exit 2; fi
for seed in 1 7 42; do
  for stage in early intermediate late; do
    input="$BASE/student-mat-$stage.arff"
    for model in LinearRegression REPTree RandomForest; do
      case "$model" in
        LinearRegression) class_name="functions.LinearRegression"; options=() ;;
        REPTree) class_name="trees.REPTree"; options=(-S "$seed") ;;
        RandomForest) class_name="trees.RandomForest"; options=(-I 100 -K 0 -S "$seed") ;;
      esac
      out="$PRED/seed_$seed"; mkdir -p "$out"
      log="$out/${stage}_${model}.txt"
      echo "Prediction diagnostics: seed=$seed stage=$stage model=$model"
      "$JAVA_BIN" "${JAVA_COMPAT[@]}" -Xmx1g -cp "$CLASSPATH" \
        "weka.classifiers.$class_name" -t "$input" -c last -x 10 -s "$seed" \
        "${options[@]}" -v -p 0 > "$log" 2>&1
      if ! grep -q '=== Predictions under cross-validation ===' "$log"; then
        echo "No CV prediction table in $log" >&2; tail -40 "$log" >&2; exit 1
      fi
    done
  done
done
"$ROOT/.venv/bin/python" "$ROOT/scripts/analyze_weka_predictions.py"
echo "Weka out-of-fold prediction diagnostics complete."
