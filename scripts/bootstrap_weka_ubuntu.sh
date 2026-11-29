#!/usr/bin/env bash
set -euo pipefail

WEKA_HOME="${WEKA_HOME:-$HOME/.local/share/weka}"
WEKA_DIR="$WEKA_HOME/weka-3-8-7"
DEPS_DIR="$WEKA_HOME/deps"
mkdir -p "$WEKA_HOME" "$DEPS_DIR"

if [[ ! -f "$WEKA_DIR/weka.jar" ]]; then
  archive="$WEKA_HOME/weka-3-8-7.zip"
  wget -c -O "$archive" 'https://prdownloads.sourceforge.net/weka/weka-3-8-7.zip'
  unzip -q -o "$archive" -d "$WEKA_HOME"
fi

mkdir -p "$DEPS_DIR"
(
  cd "$DEPS_DIR"
  apt-get download libmtj-java libnetlib-java libjlapack-java libf2j-java
  mkdir -p extracted
  for package in ./*.deb; do
    dpkg-deb -x "$package" extracted
  done
)

echo "Weka 3.8.7: $WEKA_DIR/weka.jar"
echo "Dependencies: $DEPS_DIR/extracted/usr/share/java"
echo "Next: run scripts/run_weka_experiments.sh"
