#!/usr/bin/env bash
#
# Copy the installed target database into the astryx app repo.
#
#   ./deploy.sh [ASTRYX_REPO]      default: ../astryx next to this repo
#
# Copies src/data/targets-meta.json and the CSV it names into
# ASTRYX_REPO/src/data/, removes any other astryx-targets-*.csv there, and
# shows the resulting git status. It does not commit in the astryx repo.

set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SRC="$ROOT/src/data"
ASTRYX="${1:-$ROOT/../astryx}"
DEST="$ASTRYX/src/data"

fail() { echo "DEPLOY FAILED: $*" >&2; exit 1; }

[[ -f "$SRC/targets-meta.json" ]] || fail "no $SRC/targets-meta.json; run ./build.sh first"
[[ -d "$DEST" ]] || fail "$DEST does not exist (pass the astryx repo path as an argument)"

NAME=$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["filename"])' "$SRC/targets-meta.json")
COUNT=$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["count"])' "$SRC/targets-meta.json")
[[ -f "$SRC/$NAME" ]] || fail "targets-meta.json names $NAME, which is not in $SRC"

ACTUAL=$(( $(wc -l < "$SRC/$NAME") - 1 ))
[[ "$ACTUAL" -eq "$COUNT" ]] || fail "$NAME has $ACTUAL records but targets-meta.json says $COUNT"

if [[ -n "$(git -C "$ROOT" status --porcelain -- src/data target-lists/manual target-lists/original)" ]]; then
    echo "Warning: astryx-data has uncommitted changes in src/data or the source lists."
    echo "         Consider committing them so the deployed database is recorded."
fi

cp "$SRC/$NAME" "$SRC/targets-meta.json" "$DEST/"
for old in "$DEST"/astryx-targets-*.csv; do
    [[ "$(basename "$old")" == "$NAME" ]] || { rm -- "$old"; echo "removed $(basename "$old")"; }
done

echo "Deployed $NAME ($COUNT records) to $DEST"
echo
git -C "$ASTRYX" status --short -- src/data || true
echo
echo "Next, in $ASTRYX: run 'just guide-stats' and paste its output into"
echo "guide/chapters/appendix-target-database.md (the Guide's figures must match; astryx #417)."
