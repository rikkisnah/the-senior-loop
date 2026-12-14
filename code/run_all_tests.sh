#!/bin/sh
# Run every chapter's tests. Python 3, standard library only.
# Folders named starter/ and buggy/ are skipped: their tests are meant
# to fail, and the chapters show why.
cd "$(dirname "$0")" || exit 1
status=0
for dir in $(find . -name 'test_*.py' -exec dirname {} \; | sort -u); do
  case "$dir" in
    */starter*|*/buggy*) echo "skip  $dir (fails on purpose)"; continue ;;
  esac
  if (cd "$dir" && python3 -m unittest discover -q 2>&1 | tail -3); then
    echo "ok    $dir"
  else
    echo "FAIL  $dir"; status=1
  fi
done
exit $status
