#!/usr/bin/env bash
#
# Build the Astryx target database.
#
#   ./build.sh            build, compare with the current database, install if checks pass
#   ./build.sh --dry-run  build and compare only; leave src/data/ untouched
#   ./build.sh --force    install even if the comparison checks fail
#
# Steps:
#   1. Check original/ against sources.json; convert OpenNGC, vdB and SAC to
#      CSV; apply manual/overrides.csv; drop SAC cross-references OpenNGC
#      contradicts (bin/check_sac_links.py); validate every input
#   2. Merge: openngc.csv is the primary, the rest fill gaps in list order;
#      fill galaxies' empty Mag from OpenNGC's B-Mag (bin/fill_bmag.py);
#      apply the "merged" overrides
#   3. Scrub: cross-fill, dedupe, filter catalogues (bin/scrubber.py)
#   4. Compare the result with the database named in src/data/targets-meta.json
#   5. Install into src/data/ (new CSV + targets-meta.json; previous CSV removed)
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
        -h|--help) sed -n '2,24p' "$0" | sed 's/^# \{0,1\}//'; exit 0 ;;
        *) echo "Unknown option: $arg (try --help)" >&2; exit 2 ;;
    esac
done

# Secondary inputs, merged in this order. Each only fills fields the earlier
# files left empty. Keep misc_addendum.csv late so its additions apply.
# vdb.csv comes before sac.csv so the vdB catalogue's own position, type and
# size win over SAC's for the vdB objects SAC has.
SECONDARY=(
    "$OUT/openngc_addendum.csv"
    "$OUT/vdb.csv"
    "$OUT/sac.csv"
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

"$PY" bin/process_raw_openngc.py original/openngc.txt          > "$OUT/openngc.raw.csv"          2>>"$OUT/convert.log"
"$PY" bin/process_raw_openngc.py original/openngc_addendum.txt > "$OUT/openngc_addendum.raw.csv" 2>>"$OUT/convert.log"
"$PY" bin/process_raw_sac.py original/SAC_DeepSky_Ver81_Fence.TXT > "$OUT/sac.raw.csv"          2>>"$OUT/convert.log"
"$PY" bin/process_raw_vdb.py original/vdb_VII_21.tsv original/magakian_J_AA_399_141.tsv \
    original/constellation_bounds_VI_42.tsv > "$OUT/vdb.raw.csv" 2>>"$OUT/convert.log"
{ grep -h '^Processed' "$OUT/convert.log" || true; } | sed 's/^/   /'

for stage in openngc openngc_addendum sac vdb; do
    "$PY" bin/apply_overrides.py --stage "$stage" --overrides manual/overrides.csv \
        "$OUT/$stage.raw.csv" > "$OUT/$stage.csv" 2>>"$OUT/overrides.log"
done
# SAC names in Other that OpenNGC calls a different object would merge two objects
mv "$OUT/sac.csv" "$OUT/sac.overrides.csv"
"$PY" bin/check_sac_links.py "$OUT/sac.overrides.csv" original/openngc.txt original/openngc_addendum.txt \
    > "$OUT/sac.csv" 2>"$OUT/links.log"
tail -1 "$OUT/links.log" | sed 's/^check_sac_links: /   /'

for f in "$OUT/openngc.csv" "${SECONDARY[@]}"; do
    "$PY" bin/validate.py "$f" >> "$OUT/validate.log" 2>&1
done
echo "   validated $(( ${#SECONDARY[@]} + 1 )) files (details: build/validate.log)"

step "2. Merge"
"$PY" bin/merge.py -p "$OUT/openngc.csv" -s "${SECONDARY[@]}" > "$OUT/merged.raw.csv" 2>"$OUT/merge.log"
# Galaxies still without a magnitude take OpenNGC's B-Mag, on the V scale
"$PY" bin/fill_bmag.py "$OUT/merged.raw.csv" original/openngc.txt original/openngc_addendum.txt \
    > "$OUT/merged.bmag.csv" 2>"$OUT/fill_bmag.log"
sed 's/^fill_bmag: /   /' "$OUT/fill_bmag.log"
"$PY" bin/apply_overrides.py --stage merged --overrides manual/overrides.csv \
    "$OUT/merged.bmag.csv" > "$OUT/merged.csv" 2>>"$OUT/overrides.log"
echo "   $(( $(wc -l < "$OUT/merged.csv") - 1 )) records"
echo "   $(grep -c '^override:' "$OUT/overrides.log" || true) overrides applied (details: build/overrides.log)"

step "3. Scrub"
EPOCH=$(date +%s)
TARGET_FILE="astryx-targets-${EPOCH}.csv"
"$PY" bin/scrubber.py \
    --in "$OUT/merged.csv" \
    --out "$OUT/$TARGET_FILE" \
    --log "$OUT/scrubber.log" \
    --create-missing \
    --fill \
    --prefer "NGC,IC,PK,UGC,Pal,Sharpless,RCW,vdB,LDN,Abell,Arp,Caldwell,Barnard,Messier" \
    --dupe-size \
    --to-extra "Pal,RCW" \
    --null-sentinels \
    --rm-no-size \
    --rm-unknown \
    --to-stars \
    --keep "Abell,Arp,Barnard,Caldwell,Extra,Exotic,IC,LDN,Messier,Minor Planet,NGC,Planet,Sharpless,vdB" \
    > "$OUT/scrubber-stdout.log" 2>&1
COUNT=$(( $(wc -l < "$OUT/$TARGET_FILE") - 1 ))
echo "   $COUNT records -> build/$TARGET_FILE"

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
    --expect "${SECONDARY[@]:3}"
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
cp "$OUT/$TARGET_FILE" "$DATA/"
"$PY" bin/sources.py meta original/sources.json "$OUT/$TARGET_FILE" "$EPOCH" > "$OUT/targets-meta.json"
cp "$OUT/targets-meta.json" "$DATA/targets-meta.json"
for old in "$DATA"/astryx-targets-*.csv; do
    [[ "$(basename "$old")" == "$TARGET_FILE" ]] || { rm -- "$old"; echo "   removed $(basename "$old")"; }
done
echo "   installed $TARGET_FILE ($COUNT records) and targets-meta.json"
echo
echo "Next: add an entry to docs/target-database-changelog.md, commit,"
echo "then ./deploy.sh to copy the database into the astryx repo."
