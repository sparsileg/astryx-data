#!/usr/bin/env python3
"""
Source-file checks and database metadata for build.sh.

    sources.py check original/sources.json
        Exit 1 if a file in original/ differs from the checksum recorded in
        sources.json. The originals must stay identical to the published
        downloads; corrections go in manual/overrides.csv.

    sources.py meta original/sources.json TARGETS.csv VERSION
        Print targets-meta.json for TARGETS.csv to stdout. The app reads
        format, filename, version and count; the rest is for people.

Uses only the Python standard library.
"""

import csv
import hashlib
import json
import os
import sys
from collections import Counter
from datetime import datetime, timezone


def load_sources(path):
    with open(path, encoding='utf-8') as f:
        return json.load(f)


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
FORMAT = 2


def meta(sources_path, targets_path, version):
    with open(targets_path, newline='', encoding='utf-8') as f:
        rows = list(csv.DictReader(f))
    catalogues = Counter(r['Catalogue'] for r in rows)
    out = {
        'format': FORMAT,
        'filename': os.path.basename(targets_path),
        'version': int(version),
        'count': len(rows),
        'generated': datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC'),
        'catalogues': dict(sorted(catalogues.items(), key=lambda kv: (-kv[1], kv[0]))),
        'sources': {k: s['version'] for k, s in load_sources(sources_path).items()},
    }
    print(json.dumps(out, indent=4))
    return 0


def main():
    if len(sys.argv) == 3 and sys.argv[1] == 'check':
        return check(sys.argv[2])
    if len(sys.argv) == 5 and sys.argv[1] == 'meta':
        return meta(sys.argv[2], sys.argv[3], sys.argv[4])
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == '__main__':
    sys.exit(main())
