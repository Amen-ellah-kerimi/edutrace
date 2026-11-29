#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
WEKA_DIR="${WEKA_DIR:-$HOME/.local/share/weka/weka-3-8-7}"
WEKA_JAR="${WEKA_JAR:-$WEKA_DIR/weka.jar}"
WEKA_DEPS="${WEKA_DEPS:-$HOME/.local/share/weka/deps/extracted/usr/share/java}"
JAVA_BIN="${JAVA_BIN:-java}"
DATA="$ROOT/data/processed/student-mat.arff"
OUT="${OUT:-$ROOT/experiments/weka}"
SEED="${SEED:-1}"
FOLDS="${FOLDS:-10}"
CLASSPATH="$WEKA_JAR:$WEKA_DEPS/*"
JAVA_COMPAT=(--add-opens java.base/java.lang=ALL-UNNAMED)

if [[ ! -f "$WEKA_JAR" ]]; then
  echo "Weka JAR not found: $WEKA_JAR" >&2
  exit 2
fi
if [[ ! -f "$DATA" ]]; then
  echo "Dataset not found: $DATA" >&2
  exit 2
fi

mkdir -p "$OUT"
VERSION="$("$JAVA_BIN" "${JAVA_COMPAT[@]}" -cp "$CLASSPATH" weka.core.Version 2>&1 | head -1)"
JAVA_VERSION="$("$JAVA_BIN" -version 2>&1 | head -1)"
{
  printf 'Weka version: %s\nJava: %s\nFolds: %s\nSeed: %s\nDataset: %s\n' "$VERSION" "$JAVA_VERSION" "$FOLDS" "$SEED" "$DATA"
  printf 'Target: G3 (numeric regression)\n'
  printf 'Validation: Weka Evaluation cross-validation, %s folds, seed %s\n' "$FOLDS" "$SEED"
  printf 'LinearRegression: Weka defaults\nREPTree: -S %s\nRandomForest: -I 100 -K 0 -S %s\n' "$SEED" "$SEED"
} > "$OUT/run_metadata.txt"

# Source attribute positions: G1=31, G2=32, G3=33.
# Early prediction removes G1 and G2; intermediate removes G2; late keeps both.
"$JAVA_BIN" "${JAVA_COMPAT[@]}" -Xmx1g -cp "$CLASSPATH" weka.filters.unsupervised.attribute.Remove \
  -R 31,32 -i "$DATA" -o "$OUT/student-mat-early.arff"
"$JAVA_BIN" "${JAVA_COMPAT[@]}" -Xmx1g -cp "$CLASSPATH" weka.filters.unsupervised.attribute.Remove \
  -R 32 -i "$DATA" -o "$OUT/student-mat-intermediate.arff"
cp "$DATA" "$OUT/student-mat-late.arff"

run_model() {
  local stage="$1" model="$2" class_name="$3" options="$4"
  local input="$OUT/student-mat-$stage.arff"
  local log="$OUT/${stage}_${model}.txt"
  echo "Running $stage / $model ..."
  # shellcheck disable=SC2086
  "$JAVA_BIN" "${JAVA_COMPAT[@]}" -Xmx1g -cp "$CLASSPATH" "weka.classifiers.$class_name" \
    -t "$input" -c last -x "$FOLDS" -s "$SEED" $options > "$log" 2>&1
  if ! grep -q '=== Cross-validation ===' "$log"; then
    echo "Experiment failed: $stage / $model. See $log" >&2
    tail -40 "$log" >&2
    return 1
  fi
}

for stage in early intermediate late; do
  run_model "$stage" LinearRegression functions.LinearRegression ""
  run_model "$stage" REPTree trees.REPTree "-S $SEED"
  run_model "$stage" RandomForest trees.RandomForest "-I 100 -K 0 -S $SEED"
done

"$ROOT/.venv/bin/python" "$ROOT/scripts/summarize_weka_results.py" \
  --input "$OUT" --output "$OUT/results.csv" --folds "$FOLDS" --seed "$SEED"
echo "Weka experiments complete. Results: $OUT/results.csv"
