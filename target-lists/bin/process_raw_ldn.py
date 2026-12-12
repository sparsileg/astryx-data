#!/usr/bin/env python3
"""
Convert Lynds' Catalogue of Dark Nebulae to the 12-field CSV the merge
reads: the clouds worth imaging that the database doesn't have, and the
LDN names and common names of the ones it does (astryx #487).

Usage: process_raw_ldn.py LDN_TSV SIMBAD_TSV NAMES_CSV BOUNDARIES_TSV REPORT ADDITIONS KNOWN_CSV... > OUT_CSV

    LDN_TSV         VII/7A/ldn, Lynds (1962), with VizieR's J2000 positions
    SIMBAD_TSV      SIMBAD's NAME identifiers of objects with an LDN one
    NAMES_CSV       manual/ldn_names.csv: the common names, each from SIMBAD
                    (checked against SIMBAD_TSV) or one imagers use
    BOUNDARIES_TSV  VI/42/data, the constellation boundaries (Roman 1987)
    REPORT          where to write the report of what was added and why
    ADDITIONS       where to write the names added to targets the database
                    holds already, merged after the manual lists
    KNOWN_CSV       the earlier stages' CSVs and the manual lists: what the
                    database holds already (see lynds.py)

A cloud the database already holds by name, as a target or in a target's
Other, isn't added again. The others:

- Lynds' Barnard column names the Barnard objects inside the cloud, not
  the same object. A cloud that lists exactly one Barnard object, listed
  by no other cloud, is that object's twin if the database has the
  Barnard object, with no other LDN name, and their sizes are within a
  factor of 3: its LDN name goes in the Barnard target's Other (a row
  with only Other), and the scrubber makes the LDN twin.
- Every other cloud is added if it is opacity 5-6 and 5' or more,
  opacity 4 and 10' or more, or has a common name: catalogue LDN, type
  DRKNB, Lynds' position, a circle with the cloud's area. A one-to-one
  Barnard object the database lacks goes in its Other. Several Barnard
  objects, or a pairing that failed the size test, give no link.
- A common name goes on the record the build reads it from: the cloud's
  own new record, the Barnard target it is paired with, or the target
  that already holds the LDN name.

Mag stays empty: Lynds gives none. Uses only the Python standard library.
"""

import math
import re
import sys

from common import FIELDS, constellation, fmt, load_boundaries, read_vizier_tsv
from lynds import Known, comparable, read_names, write_rows

CATALOGUE = 'LDN'
BARNARD = 'B'
TYPE = 'DRKNB'
RA_PLACES = 4
DEC_PLACES = 4
SIZE_PLACES = 1
# Opacity class -> the smallest size (arcmin) added; classes not listed
# (1-3, the faint dust lanes) aren't added unless named (astryx #487)
MIN_SIZE_BY_OPACITY = {6: 5, 5: 5, 4: 10}


def barnard_names(field):
    """Lynds' Barnard column, up to eight numbers, some run together
    ('111 108 119A117A323 325' -> B 111, B 108, B 119a, B 117a, B 323, B 325)."""
    return [f'{BARNARD} {n.lower()}' for n in re.findall(r'\d+[A-Za-z]?', field)]


def read_clouds(path):
    clouds = []
    for r in read_vizier_tsv(path):
        if not r['LDN']:
            continue    # the appendix entries have no LDN number
        area = float(r['Area'])
        clouds.append({
            'name': f"{CATALOGUE} {int(r['LDN'])}",
            'ra': float(r['_RAJ2000']) / 15, 'dec': float(r['_DEJ2000']),
            'opacity': int(r['Opacity']) if r['Opacity'] else None,
            'size': 2 * math.sqrt(area / math.pi) * 60,
            'barnard': barnard_names(r['Barn']),
        })
    return clouds


def passes_cut(cloud):
    limit = MIN_SIZE_BY_OPACITY.get(cloud['opacity'])
    return limit is not None and cloud['size'] >= limit


def main(argv):
    if len(argv) < 8:
        sys.exit(__doc__)
    ldn_path, simbad_path, names_path, bounds_path, report_path, additions_path, *known_paths = argv[1:]
    known = Known(known_paths)
    bounds = load_boundaries(bounds_path)
    clouds = read_clouds(ldn_path)
    names, problems = read_names(names_path, simbad_path, CATALOGUE)
    problems += [f'{names_path}: {n} is not in Lynds' for n in names if n not in {c['name'] for c in clouds}]
    if problems:
        sys.exit('process_raw_ldn: ' + '\n'.join(problems))

    listed_by = {}
    for c in clouds:
        for b in c['barnard']:
            listed_by.setdefault(b, []).append(c['name'])

    rows = {}           # Object -> row written
    report = {'new': [], 'paired': [], 'declined': [], 'named': [], 'known': 0, 'cut': 0}

    def add_to(obj, catalogue, common=(), other=()):
        row = rows.setdefault(obj, {f: '' for f in FIELDS} | {'Object': obj, 'Catalogue': catalogue})
        for field, values in (('Common', common), ('Other', other)):
            row[field] = ', '.join([v for v in row[field].split(', ') if v] + list(values))

    def holder(name):
        if name in known.records:
            return name
        return sorted(known.holders[name])[0]

    for c in clouds:
        name, common = c['name'], names.get(c['name'], [])
        if known.has(name):
            report['known'] += 1
            if common:
                obj = holder(name)
                add_to(obj, known.records[obj]['Catalogue'], common=common)
                report['named'].append(f'{name}: {", ".join(common)} on {obj}')
            continue

        link = []
        barnard = c['barnard']
        if len(barnard) > 1:
            in_db = [b for b in barnard if known.has(b)]
            if in_db:
                report['declined'].append(f'{name}: lists {len(barnard)} Barnard objects ({", ".join(barnard)}); '
                                          f'none linked')
        elif barnard:
            b = barnard[0]
            others = [n for n in listed_by[b] if n != name]
            if others:
                report['declined'].append(f'{name}: {b} is also listed by {", ".join(others)}')
            elif b not in known.records:
                if known.has(b):
                    report['declined'].append(f'{name}: {b} is only in the Other of '
                                              f'{", ".join(sorted(known.holders[b]))}')
                else:
                    link = [b]
            else:
                ldn_names = [n for n in known.records[b]['Other'] if n.startswith(CATALOGUE + ' ')]
                bsize = known.size(b)
                test = f"{fmt(c['size'], SIZE_PLACES)}' against {b}'s {fmt(bsize, SIZE_PLACES) if bsize else 'no size'}"
                if ldn_names:
                    report['declined'].append(f'{name}: {b} already has {", ".join(ldn_names)}')
                elif not comparable(c['size'], bsize):
                    report['declined'].append(f'{name}: {test}, not within a factor of 3')
                else:
                    add_to(b, known.records[b]['Catalogue'], common=common, other=[name])
                    report['paired'].append(f'{b}: + {name} ({test}, opacity {c["opacity"]})'
                                            + (f'; Common {", ".join(common)}' if common else ''))
                    continue

        if not (passes_cut(c) or common):
            report['cut'] += 1
            continue
        add_to(name, CATALOGUE, common=common, other=link)
        rows[name].update({
            'Type': TYPE, 'RA': fmt(c['ra'], RA_PLACES), 'Dec': fmt(c['dec'], DEC_PLACES),
            'Const': constellation(bounds, c['ra'] * 15, c['dec']),
            'Size_max': fmt(c['size'], SIZE_PLACES), 'Size_min': fmt(c['size'], SIZE_PLACES),
        })
        inside = known.inside(c['ra'], c['dec'], {TYPE})
        report['new'].append(f"{name}: opacity {c['opacity']}, {fmt(c['size'], SIZE_PLACES)}', "
                             f"{rows[name]['Const']}"
                             + ('' if passes_cut(c) else ', named') + (f'; Other {link[0]}' if link else '')
                             + (f'; Common {", ".join(common)}' if common else '')
                             + (f"; inside {inside[0][1]} ({fmt(inside[0][0], 0)}' from its centre)" if inside else ''))

    write_rows(rows, known, additions_path)

    with open(report_path, 'w', encoding='utf-8') as f:
        f.write(f"Lynds' dark nebulae (process_raw_ldn.py, astryx #487)\n\n"
                f"{len(clouds)} clouds: {report['known']} already in the database, "
                f"{len(report['paired'])} paired with a Barnard target, {len(report['new'])} added, "
                f"{report['cut']} below the cut.\n")
        for title, key in (('Added', 'new'), ('LDN names added to Barnard targets', 'paired'),
                           ('Pairings turned down', 'declined'), ('Common names on existing targets', 'named')):
            f.write(f'\n{title} ({len(report[key])}):\n')
            f.writelines(f'  {line}\n' for line in report[key])
    print(f"Processed LDN: {len(report['new'])} clouds added, {len(report['paired'])} LDN names added "
          f"to Barnard targets (report: {report_path})", file=sys.stderr)


if __name__ == '__main__':
    main(sys.argv)
