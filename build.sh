#!/usr/bin/env bash
#
# Build the Astryx target database.
#
#   ./build.sh            build, compare with the current database, install if checks pass
#   ./build.sh --dry-run  build and compare only; leave src/data/ untouched
#   ./build.sh --force    install even if the comparison checks fail
#
# Steps:
#   1. Check original/ against sources.json; convert each source sources.json
#      gives a converter (OpenNGC, vdB, SAC, Green's SNRs, Lynds' dark and
#      bright nebulae) to CSV and apply manual/overrides.csv to it, in merge
#      order; drop SAC cross-references OpenNGC contradicts
#      (bin/check_sac_links.py); validate every input
#   2. Merge: the converted sources in sources.json's merge order (the first
#      is the primary), then the manual lists, each filling gaps, then the
#      names the Lynds converters add to existing targets;
#      fill galaxies' empty Mag from OpenNGC's B-Mag (bin/fill_bmag.py);
#      apply the "merged" overrides, then the nebula types settled from
#      published evidence (bin/nebula_types.py)
#   3. Scrub: cross-fill, dedupe, filter catalogues (bin/scrubber.py); check
#      the nebula types, and list the nebulae whose type has no evidence
#   4. Compare the result with the database named in src/data/targets-meta.json
#   5. Install into src/data/ (new CSV, its imaging notes and
#      targets-meta.json; previous CSV and notes removed)
#
# Full documentation: docs/Creating-Target-Database.md
#
# Then run ./deploy.sh to copy the database into the astryx app repo.
#
# Needs only python3 and its standard library. Set PYTHON to use another one.
# Intermediate files and logs go to target-lists/build/ (not committed).

set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TL="$ROOT/target-lists"
OUT="$TL/build"
DATA="$ROOT/src/data"
PY="${PYTHON:-python3}"

DRY_RUN=0
FORCE=0
for arg in "$@"; do
    case "$arg" in
        --dry-run) DRY_RUN=1 ;;
        --force)   FORCE=1 ;;
        -h|--help) sed -n '2,27p' "$0" | sed 's/^# \{0,1\}//'; exit 0 ;;
        *) echo "Unknown option: $arg (try --help)" >&2; exit 2 ;;
    esac
done

# The manual lists, merged after the converted sources in this order. Each
# only fills fields the earlier files left empty. Keep misc_addendum.csv
# late so its additions apply.
MANUAL=(
    "$TL/manual/ic_addendum.csv"
    "$TL/manual/messier_addendum.csv"
    "$TL/manual/caldwell.csv"
    "$TL/manual/misc_addendum.csv"
    "$TL/manual/minor_planets.csv"
    "$TL/manual/planets.csv"
    "$TL/manual/no-size-nebulae.csv"
    "$TL/manual/exotic.csv"
    "$TL/manual/sharpless.csv"
)
# The names the Lynds and HASH converters add to targets the database
# already holds, merged last: the merge fills only Size and Mag from a later
# file, so a row with only Other must come after the file holding its
# target's position (astryx #487, #489, #492).
ADDITIONS=(
    "$OUT/ldn-additions.csv"
    "$OUT/lbn-additions.csv"
    "$OUT/pn-additions.csv"
)

step() { printf '\n== %s\n' "$*"; }
fail() { printf '\nBUILD FAILED: %s\n' "$*" >&2; exit 1; }
on_error() {
    local log
    log=$(ls -t "$OUT"/*.log 2>/dev/null | head -1 || true)
    if [[ -n "$log" ]]; then
        printf '\nLast lines of %s:\n' "${log#"$TL"/}" >&2
        tail -5 "$log" | sed 's/^/   /' >&2
    fi
    fail "command on line $1 exited with an error (logs in target-lists/build/)"
}
trap 'on_error $LINENO' ERR

rm -rf "$OUT"
mkdir -p "$OUT"
cd "$TL"

step "1. Check, convert and validate sources"
"$PY" bin/sources.py check original/sources.json
echo "   original/ files match sources.json"

# The converted sources, in merge order (sources.json "merge"). vdb comes
# before sac so the vdB catalogue's own position, type and size win over
# SAC's for the vdB objects SAC has.
STAGES_TEXT=$("$PY" bin/sources.py stages original/sources.json)
mapfile -t STAGES <<< "$STAGES_TEXT"
# Each stage is converted, overridden and (SAC) link-checked before the next
# is converted, so a later converter can read what the earlier stages hold
# (the Lynds catalogues add only what they don't have; astryx #487).
for stage in "${STAGES[@]}"; do
    "$PY" bin/sources.py convert original/sources.json "$stage" > "$OUT/$stage.raw.csv" 2>>"$OUT/convert.log"
    "$PY" bin/apply_overrides.py --stage "$stage" --overrides manual/overrides.csv \
        "$OUT/$stage.raw.csv" > "$OUT/$stage.csv" 2>>"$OUT/overrides.log"
    if [[ "$stage" == sac ]]; then
        # SAC names in Other that OpenNGC calls a different object would merge two objects
        mv "$OUT/sac.csv" "$OUT/sac.overrides.csv"
        "$PY" bin/check_sac_links.py "$OUT/sac.overrides.csv" original/openngc.txt original/openngc_addendum.txt \
            > "$OUT/sac.csv" 2>"$OUT/links.log"
    fi
done
{ grep -h '^Processed' "$OUT/convert.log" || true; } | sed 's/^/   /'
tail -1 "$OUT/links.log" | sed 's/^check_sac_links: /   /'

CONVERTED=()
for stage in "${STAGES[@]}"; do CONVERTED+=("$OUT/$stage.csv"); done
for f in "${CONVERTED[@]}" "${MANUAL[@]}" "${ADDITIONS[@]}"; do
    "$PY" bin/validate.py "$f" >> "$OUT/validate.log" 2>&1
done
echo "   validated $(( ${#CONVERTED[@]} + ${#MANUAL[@]} + ${#ADDITIONS[@]} )) files (details: build/validate.log)"

step "2. Merge"
"$PY" bin/merge.py -p "${CONVERTED[0]}" -s "${CONVERTED[@]:1}" "${MANUAL[@]}" "${ADDITIONS[@]}" > "$OUT/merged.raw.csv" 2>"$OUT/merge.log"
# Galaxies still without a magnitude take OpenNGC's B-Mag, on the V scale
"$PY" bin/fill_bmag.py "$OUT/merged.raw.csv" original/openngc.txt original/openngc_addendum.txt \
    > "$OUT/merged.bmag.csv" 2>"$OUT/fill_bmag.log"
sed 's/^fill_bmag: /   /' "$OUT/fill_bmag.log"
"$PY" bin/apply_overrides.py --stage merged --overrides manual/overrides.csv \
    "$OUT/merged.bmag.csv" > "$OUT/merged.overrides.csv" 2>>"$OUT/overrides.log"
# The types settled from published evidence, before the scrubber copies types to twins (astryx #526)
"$PY" bin/nebula_types.py apply manual/nebula_types.csv "$OUT/merged.overrides.csv" \
    > "$OUT/merged.csv" 2>"$OUT/nebula_types.log"
echo "   $(( $(wc -l < "$OUT/merged.csv") - 1 )) records"
echo "   $(grep -c '^override:' "$OUT/overrides.log" || true) overrides applied (details: build/overrides.log)"

step "3. Scrub"
EPOCH=$(date +%s)
TARGET_FILE="astryx-targets-${EPOCH}.csv"
NOTES_FILE="astryx-target-notes-${EPOCH}.json"
# Which catalogues to keep, prefer and turn into Extra: manual/catalogues.csv (astryx #477)
KEEP=$("$PY" bin/catalogues.py option manual/catalogues.csv keep)
PREFER=$("$PY" bin/catalogues.py option manual/catalogues.csv prefer)
TO_EXTRA=$("$PY" bin/catalogues.py option manual/catalogues.csv to-extra)
TWIN_SIZE=$("$PY" bin/catalogues.py option manual/catalogues.csv twin-size)
"$PY" bin/scrubber.py \
    --in "$OUT/merged.csv" \
    --out "$OUT/$TARGET_FILE" \
    --log "$OUT/scrubber.log" \
    --create-missing \
    --fill \
    --prefer "$PREFER" \
    --twin-size "$TWIN_SIZE" \
    --dupe-size \
    --to-extra "$TO_EXTRA" \
    --null-sentinels \
    --rm-no-size \
    --rm-unknown \
    --to-stars \
    --keep "$KEEP" \
    --catalogues manual/catalogues.csv \
    > "$OUT/scrubber-stdout.log" 2>&1
COUNT=$(( $(wc -l < "$OUT/$TARGET_FILE") - 1 ))
echo "   $COUNT records -> build/$TARGET_FILE"
"$PY" bin/nebula_types.py check manual/nebula_types.csv "$OUT/$TARGET_FILE" "$OUT/nebula-types-report.txt" \
    2> >(tee "$OUT/nebula_types-check.log" >&2)
echo "   (listed in build/nebula-types-report.txt)"
"$PY" bin/target_notes.py check manual/target-notes.md "$OUT/$TARGET_FILE"

step "4. Compare with current database"
PREV_ARGS=()
if [[ -f "$DATA/targets-meta.json" ]]; then
    PREV_NAME=$("$PY" -c 'import json,sys; print(json.load(open(sys.argv[1]))["filename"])' "$DATA/targets-meta.json")
    if [[ -f "$DATA/$PREV_NAME" ]]; then
        PREV_ARGS=(--previous "$DATA/$PREV_NAME")
    else
        echo "   targets-meta.json names $PREV_NAME, which is missing; skipping comparison"
    fi
fi
trap - ERR
set +e
"$PY" bin/compare.py "$OUT/$TARGET_FILE" "${PREV_ARGS[@]}" --report "$OUT/compare-report.txt" \
    --expect "${MANUAL[@]}"
CMP=$?
set -e
trap 'on_error $LINENO' ERR
echo "   full report: target-lists/build/compare-report.txt"

if [[ $CMP -ne 0 && $FORCE -eq 0 ]]; then
    fail "comparison checks failed; nothing installed. Re-run with --force if the changes are intended."
fi

if [[ $DRY_RUN -eq 1 ]]; then
    step "Dry run: src/data/ not changed"
    exit 0
fi

step "5. Install into src/data/"
mkdir -p "$DATA"
"$PY" bin/target_notes.py export manual/target-notes.md "$OUT/$TARGET_FILE" > "$OUT/$NOTES_FILE"
"$PY" bin/sources.py meta original/sources.json manual/catalogues.csv manual/renames.csv manual/diameters.csv "$OUT/$TARGET_FILE" "$OUT/$NOTES_FILE" "$EPOCH" > "$OUT/targets-meta.json"
cp "$OUT/$TARGET_FILE" "$OUT/$NOTES_FILE" "$OUT/targets-meta.json" "$DATA/"
for old in "$DATA"/astryx-targets-*.csv "$DATA"/astryx-target-notes-*.json; do
    case "$(basename "$old")" in
        "$TARGET_FILE"|"$NOTES_FILE") ;;
        *) rm -- "$old"; echo "   removed $(basename "$old")" ;;
    esac
done
echo "   installed $TARGET_FILE ($COUNT records), $NOTES_FILE and targets-meta.json"
echo
echo "Next: add an entry to docs/target-database-changelog.md, commit,"
echo "then ./deploy.sh to copy the database into the astryx repo."
