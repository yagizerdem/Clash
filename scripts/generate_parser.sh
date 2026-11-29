#!/usr/bin/env bash
# Generate the ANTLR lexer, parser, listener and visitor for luash.
set -euo pipefail

ANTLR_VERSION=4.13.2 # must match antlr4-python3-runtime in pyproject.toml

ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
GRAMMAR="$ROOT/src/luash/grammar.g4"
OUT="$ROOT/src/luash/generated"

TMP="$(mktemp -d)"
trap 'rm -rf -- "$TMP"' EXIT

# ANTLR requires the file name to match the grammar name (Luash).
cp -- "$GRAMMAR" "$TMP/Luash.g4"

(
    cd -- "$TMP"
    uv run --project "$ROOT" antlr4 -v "$ANTLR_VERSION" \
        -Dlanguage=Python3 -visitor -listener -Werror \
        -Xexact-output-dir -o "$TMP/out" Luash.g4
)
touch "$TMP/out/__init__.py"

# Replace the old output only after a successful run.
rm -rf -- "$OUT"
mv -- "$TMP/out" "$OUT"

echo "Generated in $OUT:"
ls -1 "$OUT"
