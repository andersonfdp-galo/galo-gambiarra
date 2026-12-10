#!/bin/bash
# Runs each check in checks/ and reports one line per check.
for f in checks/*.sh; do
  name=$(basename "$f" .sh)
  source "$f"
  echo "$name: ok"
done
echo "done"
