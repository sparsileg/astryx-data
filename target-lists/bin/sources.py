#!/usr/bin/env python3
"""
Source-file checks and database metadata for build.sh.

    sources.py check original/sources.json
        Exit 1 if a file in original/ differs from the checksum recorded in
        sources.json. The originals must stay identical to the published
        downloads; corrections go in manual/overrides.csv.

    sources.py stages original/sources.json
        Print the converted sources' keys, one a line, in merge order: the
        first is the merge's primary file. A source with a "convert" entry
        is converted, overridden (manual/overrides.csv stage = its key) and
        merged at its "merge" position; the others are only inputs to a
        converter (astryx #477).

    sources.py convert original/sources.json KEY
        Run KEY's converter, writing its CSV to stdout. In "convert", the
        first item is a script in bin/; "{key}" stands for that source's
        file in original/; other paths are relative to target-lists/.

    sources.py meta original/sources.json manual/catalogues.csv manual/renames.csv manual/target-notes.md TARGETS.csv VERSION
        Print targets-meta.json for TARGETS.csv to stdout. The app reads
        format, filename, version and count; catalogues lists the kept
        catalogues in the app's display order, with their designation
        prefixes and counts; renames maps each target's former names to
        its name in TARGETS.csv, so the app finds data saved under an old
        one (astryx #477); notes holds the imaging notes by designation
        (astryx #530, target_notes.py); sources is for people. Exit 1 if a
        rename's new name is not a target, or its old name still is, or a
        note doesn't fit.

Uses only the Python standard library.
"""

import csv
import hashlib
import json
import os
import subprocess
import sys
from collections import Counter
from datetime import datetime, timezone

import catalogues as catalogue_table
import target_notes


SOURCES = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'original', 'sources.json')


def load_sources(path=SOURCES):
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def stages(sources):
    """Keys of the converted sources, in merge order."""
    converted = [(s['merge'], k) for k, s in sources.items() if 'convert' in s]
    return [k for _, k in sorted(converted)]


def convert(sources_path, key):
    sources = load_sources(sources_path)
    base = os.path.dirname(sources_path)
    script, *args = sources[key]['convert']
    args = [os.path.join(base, sources[a[1:-1]]['file']) if a.startswith('{') else a for a in args]
    return subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), script),
                           *args]).returncode


def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def check(sources_path):
    base = os.path.dirname(sources_path)
    bad = []
    for key, s in load_sources(sources_path).items():
        actual = sha256(os.path.join(base, s['file']))
        if actual != s['sha256']:
            bad.append(f"{s['file']}: sha256 {actual} does not match sources.json")
    for b in bad:
        print(b, file=sys.stderr)
    if bad:
        print("Originals must match the published downloads. Put corrections in "
              "manual/overrides.csv; if you downloaded a new version, update "
              "sources.json (version, url, sha256).", file=sys.stderr)
        return 1
    return 0


# The CSV layout the app expects. Raise it only when the columns change in a
# way an older app can't read; older apps then ignore the database
# (APP_CONFIG.TARGET_DATA_FORMAT in astryx).
# 2: Pos_angle, which the desktop app stores from Astryx 1.113.0 (astryx #467).
# 3: Group, each target's group of twins, from Astryx 1.116.0 (astryx #477).
FORMAT = 3


def load_renames(path, objects):
    """Old name -> name in this database, following a renamed target's later
    renames; None, after printing the problems, if a rename doesn't fit."""
    with open(path, newline='', encoding='utf-8') as f:
        direct = {r['Old']: r['New'] for r in csv.DictReader(f)}
    renames, problems = {}, []
    for old in direct:
        new, seen = direct[old], {old}
        while new in direct and new not in seen:
            seen.add(new)
            new = direct[new]
        renames[old] = new
        if old in objects:
            problems.append(f'{old} is renamed but is still a target')
        if new not in objects:
            problems.append(f'{old} is renamed to {new}, which is not a target')
    for problem in problems:
        print(f'sources.py meta: {path}: {problem}', file=sys.stderr)
    return None if problems else renames


def meta(sources_path, table_path, renames_path, notes_path, targets_path, version):
    with open(targets_path, newline='', encoding='utf-8') as f:
        rows = list(csv.DictReader(f))
    catalogues = Counter(r['Catalogue'] for r in rows)
    renames = load_renames(renames_path, {r['Object'] for r in rows})
    notes = target_notes.load(notes_path, rows)
    if renames is None or notes is None:
        return 1
    out = {
        'format': FORMAT,
        'filename': os.path.basename(targets_path),
        'version': int(version),
        'count': len(rows),
        'generated': datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC'),
        'catalogues': catalogue_table.for_app(catalogue_table.load(table_path), catalogues),
        'renames': renames,
        'notes': notes,
        'sources': {k: s['version'] for k, s in load_sources(sources_path).items()},
    }
    print(json.dumps(out, indent=4, ensure_ascii=False))
    return 0


def main():
    if len(sys.argv) == 3 and sys.argv[1] == 'check':
        return check(sys.argv[2])
    if len(sys.argv) == 3 and sys.argv[1] == 'stages':
        print('\n'.join(stages(load_sources(sys.argv[2]))))
        return 0
    if len(sys.argv) == 4 and sys.argv[1] == 'convert':
        return convert(sys.argv[2], sys.argv[3])
    if len(sys.argv) == 8 and sys.argv[1] == 'meta':
        return meta(*sys.argv[2:])
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == '__main__':
    sys.exit(main())
