#!/usr/bin/env bash
# Confirm the files shared by writing-in-spanish and humanizer are identical.
set -u
cd "$(dirname "$0")/../.." || exit 1
status=0
for f in references/ai-tells-es.md references/variedades.md references/glossary-keep-in-english.md scripts/check_tells.py; do
    if cmp -s "writing-in-spanish/$f" "humanizer/$f"; then
        echo "same      $f"
    else
        echo "DIFFERENT $f"
        status=1
    fi
done
exit $status
