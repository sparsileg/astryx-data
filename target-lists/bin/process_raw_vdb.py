#!/usr/bin/env python3
"""
Convert van den Bergh's Catalogue of Reflection Nebulae (1966) to the
12-field CSV the merge reads.

Usage: process_raw_vdb.py VDB_TSV MAGAKIAN_TSV BOUNDARIES_TSV > OUT_CSV

The inputs are VizieR TSV downloads (see original/SOURCES.md):
    VDB_TSV         VII/21/catalog, with VizieR's J2000 position, which is
                    the illuminating star's (the catalogue itself gives only
                    galactic coordinates to 0.1 deg)
    MAGAKIAN_TSV    J/A+A/399/141, Magakian's 2003 merged catalogue of
                    reflection nebulae, for each vdB's NGC/IC, Ced and DG
                    numbers
    BOUNDARIES_TSV  VI/42/data, the constellation boundaries (Roman 1987)

Every object is a reflection nebula (REFNB). The catalogue gives the largest
radius of nebulosity seen on the blue and the red Sky Survey prints, so the
size is a circle twice the larger one; vdB 76, with neither, has no size and
the scrubber drops it (it lies in IC 2169). Const is worked out from the
position: precessed to B1875 (IAU 1976), then looked up in the boundaries.
Mag stays empty: the catalogue's magnitude is the star's, not the nebula's.
Magakian's lettered parts (Ced 4a, vdB 7a) are left out of Other, because a
vdB covers the whole nebula, and so is a name Magakian gives to more than
one vdB (a region such as DG 20, the Pleiades nebulosity).

Uses only the Python standard library.
"""

import csv
import math
from collections import Counter
import re
import sys

FIELDS = ['Object', 'Catalogue', 'Type', 'RA', 'Dec', 'Const', 'Mag', 'Subr',
          'Size_max', 'Size_min', 'Common', 'Other']
CATALOGUE = 'vdB'
TYPE = 'REFNB'
JD_J2000 = 2451545.0
JD_B1875 = 2405889.258550475
RA_PLACES = 4
DEC_PLACES = 4


def read_vizier_tsv(path):
    """Rows of a VizieR TSV: '#' comments, a header, a units row and a dashes row."""
    with open(path, encoding='utf-8') as f:
        body = [line.rstrip('\n') for line in f if not line.startswith('#') and line.strip()]
    header = body[0].split('\t')
    return [dict(zip(header, (c.strip() for c in line.split('\t')))) for line in body[3:]]


def fmt(x, places):
    s = f'{x:.{places}f}'.rstrip('0').rstrip('.')
    return '0' if s == '-0' else s


# --- Constellation from position --------------------------------------------

def precess_j2000_to_b1875(ra_deg, dec_deg):
    t = (JD_B1875 - JD_J2000) / 36525.0
    asec = math.pi / (180 * 3600)
    zeta = (2306.2181 * t + 0.30188 * t * t + 0.017998 * t ** 3) * asec
    z = (2306.2181 * t + 1.09468 * t * t + 0.018203 * t ** 3) * asec
    theta = (2004.3109 * t - 0.42665 * t * t - 0.041833 * t ** 3) * asec
    ra, dec = math.radians(ra_deg), math.radians(dec_deg)
    a = math.cos(dec) * math.sin(ra + zeta)
    b = math.cos(theta) * math.cos(dec) * math.cos(ra + zeta) - math.sin(theta) * math.sin(dec)
    c = math.sin(theta) * math.cos(dec) * math.cos(ra + zeta) + math.cos(theta) * math.sin(dec)
    return ((math.degrees(math.atan2(a, b)) + math.degrees(z)) % 360,
            math.degrees(math.asin(max(-1.0, min(1.0, c)))))


def load_boundaries(path):
    """(RA low h, RA up h, Dec low deg, constellation), in the file's search order."""
    return [(float(r['RA_low']), float(r['RA_up']), float(r['DE_low']), r['const'].upper())
            for r in read_vizier_tsv(path)]


def constellation(bounds, ra_deg, dec_deg):
    ra, dec = precess_j2000_to_b1875(ra_deg, dec_deg)
    ra /= 15
    for low, up, dec_low, const in bounds:
        if dec_low <= dec and low <= ra < up:
            return const
    return ''


# --- Magakian cross-references -----------------------------------------------

def ngc_ic_names(text):
    """'N1435,IC349', 'IC446=IC2167', 'N6726-7' -> NGC/IC names. Uncertain
    ('(?)') and lettered ones are left out."""
    out = []
    for part in re.split(r'[,=]', text):
        m = re.match(r'^(N|IC)(\d+)(?:-(\d+))?$', part.strip())
        if not m:
            continue
        cat = 'NGC' if m.group(1) == 'N' else 'IC'
        out.append(f'{cat} {m.group(2)}')
        if m.group(3):   # N6726-7: NGC 6726 and NGC 6727
            first = m.group(2)
            out.append(f'{cat} {first[:len(first) - len(m.group(3))]}{m.group(3)}')
    return out


def magakian_others(path):
    """vdB number -> [NGC/IC, Ced, DG names], from Magakian's rows for whole vdB objects."""
    others = {}
    for r in read_vizier_tsv(path):
        if not r['VdB'].isdigit():
            continue
        names = ngc_ic_names(r['NGC/IC'])
        if r['Ced'].isdigit():
            names.append(f"Ced {r['Ced']}")
        names += [f'DG {r[k]}' for k in ('DG', 'DG2') if r[k].isdigit()]
        names_for = others.setdefault(int(r['VdB']), [])
        names_for += [n for n in names if n not in names_for]
    # A name given to several vdB objects (DG 20, the Pleiades nebulosity,
    # covers vdB 20 to 23) is a region, not a twin: in Other it would make
    # the scrubber and the app treat those vdB objects as one
    count = Counter(n for names in others.values() for n in names)
    return {k: [n for n in names if count[n] == 1] for k, names in others.items()}


def main(argv):
    if len(argv) != 4:
        print(__doc__.strip().splitlines()[3], file=sys.stderr)
        return 2
    vdb_path, magakian_path, bounds_path = argv[1:]
    bounds = load_boundaries(bounds_path)
    others = magakian_others(magakian_path)

    writer = csv.DictWriter(sys.stdout, fieldnames=FIELDS, quoting=csv.QUOTE_ALL)
    writer.writeheader()
    count = sized = 0
    for r in read_vizier_tsv(vdb_path):
        number = int(r['VdB'])
        ra_deg, dec = float(r['_RAJ2000']), float(r['_DEJ2000'])
        row = dict.fromkeys(FIELDS, '')
        row.update(Object=f'{CATALOGUE} {number}', Catalogue=CATALOGUE, Type=TYPE,
                   RA=fmt(ra_deg / 15, RA_PLACES), Dec=fmt(dec, DEC_PLACES),
                   Const=constellation(bounds, ra_deg, dec),
                   Other=', '.join(others.get(number, [])))
        radii = [float(x) for x in (r['BRadMax'], r['RRadMax']) if x]
        if radii:
            row['Size_max'] = row['Size_min'] = fmt(2 * max(radii), 1)
            sized += 1
        writer.writerow(row)
        count += 1
    print(f'Processed {count} vdB records ({sized} with a size, '
          f'{sum(1 for v in others.values() if v)} cross-referenced by Magakian)',
          file=sys.stderr)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
