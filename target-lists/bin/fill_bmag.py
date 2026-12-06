#!/usr/bin/env python3
"""
Fill an empty Mag with OpenNGC's B-band magnitude, for galaxies only.

Usage: fill_bmag.py MERGED_CSV OPENNGC_TXT [OPENNGC_TXT ...] > OUT_CSV

Runs after the merge, so a galaxy takes a B magnitude only when OpenNGC's
V-Mag and every secondary input (SAC's MAG first) left Mag empty, and when
no twin has a Mag: no object it names in Other, and no object naming it in
theirs. The scrubber copies a twin's V magnitude across later, and a V
magnitude wins over a converted B. (SAC's "NGC 3667A" is NGC 3667, and its
MAG lands on OpenNGC's NGC 3667A, whose Other then links back.) Mag is a
V magnitude everywhere else, so the B magnitude is shifted onto that scale
by the median B - V of the OpenNGC galaxies that have both, worked out here
from the data, and written to 0.1 mag. Objects other than galaxies keep an
empty Mag: B magnitudes of nebulae and clusters are too few and too unlike
V to shift by one number. The offset and the count go to stderr.

Why: the app's Limiting Mag filter keeps every target with no magnitude, so
thousands of faint galaxies without one passed every limit (astryx #467
discussion; see docs/data-decisions.md, "Magnitude").
"""

import csv
import statistics
import sys

from process_raw_openngc import clean_object_name, read_semicolon_table

GALAXY_OPENNGC = 'G'
GALAXY = 'GALXY'


def main(argv):
    if len(argv) < 3:
        print(__doc__.strip().splitlines()[2], file=sys.stderr)
        return 2
    merged_path, openngc_paths = argv[1], argv[2:]

    b_mags = {}
    b_minus_v = []
    for path in openngc_paths:
        _, rows = read_semicolon_table(path)
        for row in rows:
            if row['Type'] != GALAXY_OPENNGC or row['B-Mag'] is None:
                continue
            b_mags[clean_object_name(row['Name'])] = float(row['B-Mag'])
            if row['V-Mag'] is not None:
                b_minus_v.append(float(row['B-Mag']) - float(row['V-Mag']))
    if not b_minus_v:
        print('fill_bmag: no galaxy has both B-Mag and V-Mag', file=sys.stderr)
        return 1
    offset = statistics.median(b_minus_v)

    with open(merged_path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        fields = reader.fieldnames
        rows = list(reader)

    with_mag = {row['Object'] for row in rows if row['Mag'].strip()}
    twin_has_mag = set()
    for row in rows:
        others = {' '.join(name.split()) for name in row['Other'].split(',')} - {''}
        if row['Mag'].strip():
            twin_has_mag |= others
        if others & with_mag:
            twin_has_mag.add(row['Object'])
    filled = 0
    for row in rows:
        if (row['Mag'].strip() or row['Type'] != GALAXY or row['Object'] not in b_mags
                or row['Object'] in twin_has_mag):
            continue
        row['Mag'] = f"{b_mags[row['Object']] - offset:.1f}"
        filled += 1

    writer = csv.DictWriter(sys.stdout, fieldnames=fields, quoting=csv.QUOTE_ALL)
    writer.writeheader()
    writer.writerows(rows)
    print(f"fill_bmag: median B - V {offset:.2f} from {len(b_minus_v)} galaxies; "
          f"filled Mag for {filled} galaxies from B-Mag", file=sys.stderr)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
