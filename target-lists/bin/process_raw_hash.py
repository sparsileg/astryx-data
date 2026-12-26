#!/usr/bin/env python3
"""
Convert a HASH planetary nebula export to the 12-field CSV the merge reads:
the planetaries worth imaging that the database doesn't cover, and the
PN G names of the planetaries it holds (astryx #492).

Usage: process_raw_hash.py HASH_CSV BOUNDARIES_TSV REPORT ADDITIONS KNOWN_CSV... > OUT_CSV

    HASH_CSV        the HASH PN database's self-service export (hashpn.space):
                    PN G name, usual name, status, J2000 position in degrees,
                    and major and minor diameters in arcseconds
    BOUNDARIES_TSV  VI/42/data, the constellation boundaries (Roman 1987)
    REPORT          where to write the report of what was added and why
    ADDITIONS       where to write the names added to targets the database
                    holds already, merged after the manual lists
    KNOWN_CSV       the earlier stages' CSVs and the manual lists: what the
                    database holds already (see lynds.py)

Only HASH's True and Likely planetaries are read; Possible ones are left
out. Each is matched to a target the database holds:

- by name: its usual name (NGC 6543, Abell 39, Sh 2-216) is a target's
  Object or in a target's Other;
- failing that, by position: a nebula target whose extent, or the
  planetary's, holds the other's centre, the two largest dimensions
  within a factor of 3 (NGC 650-1 is M 76; HaWe 4 is HDW 3).

A matched planetary's PN G name goes in the target's Other, with its usual
name when the match was by position and the name's first word is no
catalogue's prefix (NGC 650-1 would become an NGC record of its own). The
catalogue is PNe, not PN: the scrubber makes a record for every name in
Other whose first word is a kept catalogue, which would make a twin for
every PN G name. An unmatched one at Dec -30 or north
and 1' or larger is added: catalogue PNe, type PLNNB, HASH's position and
diameters, no position angle and no magnitude. Its Object is HASH's usual
name, with PN in front when the name's first word is another catalogue's
prefix (Minkowski's M 1-41 would be filed under Messier, Sharpless' 1953
Sh 1-89 under Sharpless) or the name is a bare PN G one.

Uses only the Python standard library.
"""

import csv
import re
import sys

from common import FIELDS, constellation, fmt, load_boundaries
from lynds import Known, comparable, designation, number, separation, write_rows

sys.path.insert(0, __file__.rsplit('/', 1)[0])
import catalogues as catalogue_table  # noqa: E402

CATALOGUE = 'PNe'
TYPE = 'PLNNB'
STATUSES = {'T': 'True', 'L': 'Likely'}
MIN_DEC = -30
MIN_SIZE = 1
ARCSEC_PER_ARCMIN = 60
RA_PLACES = 5
DEC_PLACES = 4
SIZE_PLACES = 2
NAME_PREFIX = 'PN'
PNG_PREFIX = 'PN G'
# The target types a planetary can already be in the database as
NEBULA_TYPES = {'PLNNB', 'BRTNB', 'REFNB', 'CL+EN', 'CL+RN', 'SNREM'}


def app_prefix(name):
    """The prefix the app files a designation under: its first word without
    digits and hyphens (ImagingLogManager.getCatalogueFromDesignation)."""
    return re.sub(r'[0-9-]', '', name.split()[0])


def object_name(name, png, taken):
    """The Object a new planetary gets: HASH's name, or PN in front of it."""
    name = re.sub(r'\s+', ' ', name.strip())
    if re.fullmatch(r'PN ?G\s*\d.*', name) or re.fullmatch(r'PNG\d.*', name):
        return PNG_PREFIX + png
    if app_prefix(name) in taken and not name.startswith(NAME_PREFIX + ' '):
        return f'{NAME_PREFIX} {name}'
    return name


def read_hash(path):
    planetaries = []
    with open(path, newline='', encoding='utf-8') as f:
        for r in csv.DictReader(f):
            if r['PNstat'] not in STATUSES:
                continue
            major = (number(r['MajDiam']) or 0) / ARCSEC_PER_ARCMIN
            minor = (number(r['MinDiam']) or 0) / ARCSEC_PER_ARCMIN
            planetaries.append({
                'png': PNG_PREFIX + r['PNG'], 'name': re.sub(r'\s+', ' ', r['Name'].strip()), 'stat': r['PNstat'],
                'ra': float(r['DRAJ2000']) / 15, 'dec': float(r['DDECJ2000']),
                'size': major, 'size_min': minor or major, 'raw_png': r['PNG'],
            })
    return planetaries


def match_by_position(known, p):
    """The nearest nebula target that is the same object, or None."""
    found = []
    for obj, record in known.records.items():
        size, pos = known.size(obj), known.position(obj)
        if record.get('Type') not in NEBULA_TYPES or not size or not pos:
            continue
        d = separation(p['ra'], p['dec'], *pos)
        if d <= max(size, p['size']) / 2 and comparable(size, p['size']):
            found.append((d, obj))
    return min(found) if found else None


def main(argv):
    if len(argv) < 6:
        sys.exit(__doc__)
    hash_path, bounds_path, report_path, additions_path, *known_paths = argv[1:]
    known = Known(known_paths)
    bounds = load_boundaries(bounds_path)
    table = catalogue_table.load()
    taken = {p for r in table if r['Catalogue'] != CATALOGUE for p in r['Prefixes']}
    # Records of a catalogue the scrubber drops (SAC's PK planetaries) are
    # not in the database, but the scrubber makes a record for a name of a
    # kept catalogue in their Other (Abell 3 in PK 131+ 2.1's) and fills it
    # from them, Other included. A planetary matching a dropped record only
    # by position, or by a name of no kept catalogue, is added.
    kept = {r['Catalogue'] for r in table if r['Keep'] != 'no'}
    every_record = known.records
    known.records = {obj: r for obj, r in every_record.items() if r['Catalogue'] in kept}

    def resolve(name):
        if name in known.records:
            return name
        holders = sorted(known.holders.get(name, ()))
        held = [h for h in holders if h in known.records]
        if held:
            return held[0]
        return holders[0] if holders and name.split()[0] in kept else None

    rows = {}
    report = {'new': [], 'named': [], 'placed': [], 'cut': 0, 'cut_south': 0}

    def add_to(obj, catalogue, other):
        row = rows.setdefault(obj, {f: '' for f in FIELDS} | {'Object': obj, 'Catalogue': catalogue})
        names = [v for v in row['Other'].split(', ') if v]
        row['Other'] = ', '.join(names + [o for o in other if o not in names and o != obj])

    for p in read_hash(hash_path):
        obj = resolve(designation(p['name']))
        if obj:
            add_to(obj, every_record[obj]['Catalogue'], [p['png']])
            report['named'].append(f"{obj}: + {p['png']} ({p['name']})")
            continue
        found = match_by_position(known, p)
        if found:
            d, obj = found
            add_to(obj, known.records[obj]['Catalogue'], [p['png']] + ([] if app_prefix(p['name']) in taken else [p['name']]))
            report['placed'].append(f"{obj}: + {p['png']}, {p['name']} ({d:.2f}' apart; "
                                    f"{fmt(p['size'], SIZE_PLACES)}' against {fmt(known.size(obj), SIZE_PLACES)}')")
            continue
        if p['dec'] < MIN_DEC:
            report['cut_south'] += 1
            continue
        if p['size'] < MIN_SIZE:
            report['cut'] += 1
            continue
        name = object_name(p['name'], p['raw_png'], taken)
        if resolve(designation(name)) or name in rows:
            sys.exit(f'process_raw_hash: {name} ({p["png"]}) is already a name in the database')
        add_to(name, CATALOGUE, [p['png']] + ([p['name']] if name != p['name'] else []))
        rows[name].update({
            'Type': TYPE, 'RA': fmt(p['ra'], RA_PLACES), 'Dec': fmt(p['dec'], DEC_PLACES),
            'Const': constellation(bounds, p['ra'] * 15, p['dec']),
            'Size_max': fmt(p['size'], SIZE_PLACES), 'Size_min': fmt(p['size_min'], SIZE_PLACES),
        })
        report['new'].append(f"{name}: {STATUSES[p['stat']]}, {fmt(p['size'], SIZE_PLACES)}' x "
                             f"{fmt(p['size_min'], SIZE_PLACES)}', {rows[name]['Const']}, {p['png']}")

    known.records = every_record
    write_rows(rows, known, additions_path)

    prefixes = sorted({app_prefix(r['Object']) for r in rows.values() if r['Catalogue'] == CATALOGUE})
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write(f"HASH planetary nebulae (process_raw_hash.py, astryx #492)\n\n"
                f"True and Likely planetaries: {len(report['named'])} in the database by name, "
                f"{len(report['placed'])} by position, {len(report['new'])} added, "
                f"{report['cut_south']} south of Dec {MIN_DEC}, {report['cut']} under {MIN_SIZE}'.\n"
                f"\nPrefixes of the added planetaries (catalogues.csv, PNe): {' '.join(prefixes)}\n")
        for title, key in (('Added', 'new'), ('Matched by position', 'placed'), ('Matched by name', 'named')):
            f.write(f'\n{title} ({len(report[key])}):\n')
            f.writelines(f'  {line}\n' for line in report[key])
    print(f"Processed HASH: {len(report['new'])} planetaries added, "
          f"{len(report['named']) + len(report['placed'])} PN G names added to targets "
          f"(report: {report_path})", file=sys.stderr)


if __name__ == '__main__':
    main(sys.argv)
