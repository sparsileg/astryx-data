#!/usr/bin/env python3
"""
Convert Green's catalogue of Galactic supernova remnants to the 12-field CSV
the merge reads, keeping only the remnants listed in manual/snr_optical.csv.

Usage: process_raw_green.py GREEN_DAT OPTICAL_CSV BOUNDARIES_TSV > OUT_CSV

    GREEN_DAT       VII/297 snrs.dat, Green's catalogue (2024 October
                    version), fixed-width (see original/SOURCES.md)
    OPTICAL_CSV     manual/snr_optical.csv: the remnants to keep, those seen
                    optically, with the note that says so
    BOUNDARIES_TSV  VI/42/data, the constellation boundaries (Roman 1987)

Most of Green's 310 remnants are found only in radio or X-rays and show
nothing in a camera, so only the listed ones become targets: catalogue SNR,
type SNREM, named as SIMBAD does (SNR G206.9+02.3). Green's position is a
point inside the remnant, taken from radio maps. A single size is a circle.
Green's other names go to Common when they are words (Cygnus Loop, Puppis A)
and to Other when they contain a digit (W28, 3C461); a name in parentheses
is a larger source the remnant is only part of, and is left out. Const is
worked out from the position: precessed to B1875 (IAU 1976), then looked up
in the boundaries. Mag stays empty: Green gives none.

Uses only the Python standard library.
"""

import csv
import re
import sys

from common import FIELDS, constellation, fmt, load_boundaries

CATALOGUE = 'SNR'
TYPE = 'SNREM'
RA_PLACES = 4
DEC_PLACES = 4


# --- Green's catalogue --------------------------------------------------------

def parse_green(path):
    """The fixed-width records of snrs.dat (byte positions from the VizieR ReadMe)."""
    rows = []
    with open(path, encoding='utf-8') as f:
        for line in f:
            line = line.rstrip('\n').ljust(88)
            rows.append({
                'snr': line[0:11].strip(),
                'ra_h': int(line[13:15]) + int(line[16:18]) / 60 + int(line[19:21]) / 3600,
                'dec': (-1 if line[23] == '-' else 1) * (int(line[24:26]) + int(line[27:29]) / 60),
                'maj': float(line[30:35]),
                'min': float(line[36:41]) if line[36:41].strip() else None,
                'names': line[62:88].strip(),
            })
    return rows


def split_names(text):
    common, other = [], []
    for name in (n.strip() for n in text.split(',')):
        if not name or name == '?' or (name.startswith('(') and name.endswith(')')):
            continue
        (other if re.search(r'\d', name) else common).append(name)
    return common, other


def main(argv):
    if len(argv) != 4:
        sys.exit(__doc__)
    green_path, optical_path, bounds_path = argv[1:]
    with open(optical_path, newline='', encoding='utf-8') as f:
        keep = {r['SNR'] for r in csv.DictReader(f)}
    bounds = load_boundaries(bounds_path)
    remnants = parse_green(green_path)
    unknown = keep - {g['snr'] for g in remnants}
    if unknown:
        sys.exit(f"process_raw_green: {optical_path} names remnants not in Green: {', '.join(sorted(unknown))}")

    w = csv.DictWriter(sys.stdout, fieldnames=FIELDS, quoting=csv.QUOTE_ALL, lineterminator='\n')
    w.writeheader()
    for g in remnants:
        if g['snr'] not in keep:
            continue
        common, other = split_names(g['names'])
        w.writerow({
            'Object': f"SNR {g['snr']}", 'Catalogue': CATALOGUE, 'Type': TYPE,
            'RA': fmt(g['ra_h'], RA_PLACES), 'Dec': fmt(g['dec'], DEC_PLACES),
            'Const': constellation(bounds, g['ra_h'] * 15, g['dec']),
            'Mag': '', 'Subr': '',
            'Size_max': fmt(g['maj'], 1), 'Size_min': fmt(g['min'] or g['maj'], 1),
            'Common': ', '.join(common), 'Other': ', '.join(other),
        })
    print(f'Processed Green: {len(keep)} of {len(remnants)} remnants kept (seen optically)',
          file=sys.stderr)


if __name__ == '__main__':
    main(sys.argv)
