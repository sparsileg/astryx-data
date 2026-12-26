#!/usr/bin/env python3
"""
Convert Lynds' Catalogue of Bright Nebulae to the 12-field CSV the merge
reads: the nebulae worth imaging that the database doesn't cover, and the
LBN names of the targets that are Lynds nebulae (astryx #489).

Usage: process_raw_lbn.py LBN_TSV SIMBAD_POSITIONS_TSV SIMBAD_NAMES_TSV NAMES_CSV
                          BOUNDARIES_TSV REPORT ADDITIONS KNOWN_CSV... > OUT_CSV

    LBN_TSV               VII/9, Lynds (1965), with VizieR's J2000 positions
    SIMBAD_POSITIONS_TSV  SIMBAD's position of each object with an LBN identifier
    SIMBAD_NAMES_TSV      SIMBAD's NAME identifiers of objects with an LBN one
    NAMES_CSV             manual/lbn_names.csv: the common names, each from
                          SIMBAD (checked against SIMBAD_NAMES_TSV) or one
                          imagers use
    BOUNDARIES_TSV        VI/42/data, the constellation boundaries (Roman 1987)
    REPORT                where to write the report of what was added and why
    ADDITIONS             where to write the names added to targets the database
                          holds already, merged after the manual lists
    KNOWN_CSV             the earlier stages' CSVs and the manual lists: what
                          the database holds already (see lynds.py)

A nebula the database already holds by name, as a target or in a target's
Other, isn't added again: LBN is a kept catalogue, so the scrubber makes the
LBN twin of a target that names it. The others:

- Lynds' other name (S n, NGC, IC, C n for Cederblad, DG) or, failing
  that, the nearest bright, reflection, planetary or supernova nebula
  whose extent holds the position says which target it may be. Most
  are parts of a larger region, so the LBN name goes in that target's
  Other (a row with only Other) only for a one-to-one pairing: the
  target has no LBN name yet, no other nebula claims it (Lynds' other
  name outranks lying inside), and the largest dimensions are within a
  factor of 3. A nebula whose other name is a target and that isn't
  paired is left out: Lynds says it is that target, or part of it.
- Every other nebula is added if it is brightness 1-4 and its largest
  dimension is 10' or more, or it has a common name: catalogue LBN,
  Lynds' two dimensions, no position angle. SIMBAD's position where it has
  one (Lynds' is to the nearest minute of RA and arcminute of Dec);
  REFNB if SIMBAD calls it a reflection nebula, otherwise BRTNB.

Mag stays empty: Lynds gives none. Uses only the Python standard library.
"""

import csv
import sys

from common import FIELDS, constellation, fmt, load_boundaries, read_vizier_tsv
from lynds import Known, comparable, designation, number, read_names, write_rows

CATALOGUE = 'LBN'
TYPE = 'BRTNB'
REFLECTION_TYPE = 'REFNB'
SIMBAD_REFLECTION = 'RNe'
RA_PLACES = 4
DEC_PLACES = 4
SIZE_PLACES = 1
# Brightness 1 (brightest) to 6; nebulae fainter than this, or smaller,
# aren't added unless named (astryx #489)
FAINTEST = 4
MIN_SIZE = 10
# Rival claims listed in the report before 'and n more'
MAX_LISTED = 5
# The target types a Lynds bright nebula can be part of
NEBULA_TYPES = {'BRTNB', 'REFNB', 'CL+EN', 'CL+RN', 'PLNNB', 'SNREM'}
# Lynds' prefixes for other names -> the database's
OTHER_PREFIXES = {'S': 'Sh 2-', 'C': 'Ced ', 'NGC': 'NGC ', 'IC': 'IC ', 'DG': 'DG '}


def other_name(field):
    """Lynds' other name in the database's form ('S 17' -> 'Sh 2-17')."""
    parts = field.split()
    if len(parts) != 2 or parts[0] not in OTHER_PREFIXES:
        return None
    return designation(OTHER_PREFIXES[parts[0]] + parts[1])


def read_simbad(path):
    """LBN name -> (RA hours, Dec, SIMBAD type), from the 'LBN n' identifiers."""
    found = {}
    with open(path, newline='', encoding='utf-8') as f:
        for row in csv.DictReader(f, delimiter='\t'):
            name = designation(row['lbn'])
            if name.split()[1].isdigit():
                found[name] = (float(row['ra']) / 15, float(row['dec']), row['otype'])
    return found


def read_nebulae(path, simbad):
    nebulae = []
    for r in read_vizier_tsv(path):
        if not r['Seq']:
            continue
        name = f"{CATALOGUE} {int(r['Seq'])}"
        ra, dec, otype = simbad.get(name, (float(r['_RAJ2000']) / 15, float(r['_DEJ2000']), ''))
        d1, d2 = number(r['Diam1']) or 0, number(r['Diam2']) or 0
        nebulae.append({
            'name': name, 'ra': ra, 'dec': dec, 'simbad': name in simbad,
            'type': REFLECTION_TYPE if otype == SIMBAD_REFLECTION else TYPE,
            'size': d1, 'size_min': d2 or d1,
            'bright': int(r['Bright']) if r['Bright'] else None,
            'other': other_name(r['Name']),
        })
    return nebulae


def passes_cut(n):
    return n['bright'] is not None and n['bright'] <= FAINTEST and n['size'] >= MIN_SIZE


def main(argv):
    if len(argv) < 9:
        sys.exit(__doc__)
    lbn_path, positions_path, simbad_names_path, names_path, bounds_path, report_path, additions_path, *known_paths = argv[1:]
    known = Known(known_paths)
    bounds = load_boundaries(bounds_path)
    nebulae = read_nebulae(lbn_path, read_simbad(positions_path))
    names, problems = read_names(names_path, simbad_names_path, CATALOGUE)
    problems += [f'{names_path}: {n} is not in Lynds' for n in names if n not in {x['name'] for x in nebulae}]
    if problems:
        sys.exit('process_raw_lbn: ' + '\n'.join(problems))

    def resolve(name):
        """The record a name stands for: its own, or the one target naming it."""
        if name in known.records:
            return name
        holders = sorted(known.holders.get(name, ()))
        return holders[0] if len(holders) == 1 else None

    # The target each nebula not already in the database may be, and how.
    # Lynds' own identification outranks lying inside a target.
    candidates = {}
    for n in nebulae:
        if known.has(n['name']):
            continue
        if n['other'] and known.has(n['other']):
            candidates[n['name']] = (resolve(n['other']), f"Lynds' other name {n['other']}", True)
        else:
            inside = known.inside(n['ra'], n['dec'], NEBULA_TYPES)
            if inside:
                candidates[n['name']] = (inside[0][1], f"inside it, {inside[0][0]:.0f}' from its centre", False)
    claimed = {}
    for name, (obj, _, named) in candidates.items():
        claimed.setdefault(obj, {True: [], False: []})[named].append(name)

    rows = {}
    report = {'new': [], 'paired': [], 'declined': [], 'known': 0, 'identified': 0, 'cut': 0}

    def add_to(obj, catalogue, common=(), other=()):
        row = rows.setdefault(obj, {f: '' for f in FIELDS} | {'Object': obj, 'Catalogue': catalogue})
        for field, values in (('Common', common), ('Other', other)):
            row[field] = ', '.join([v for v in row[field].split(', ') if v] + list(values))

    for n in nebulae:
        name, common = n['name'], names.get(n['name'], [])
        size = f"{fmt(n['size'], SIZE_PLACES)}' x {fmt(n['size_min'], SIZE_PLACES)}'"
        if known.has(name):
            report['known'] += 1
            continue
        if name in candidates:
            obj, why, named = candidates[name]
            if obj is None:
                reason = f"{why} is in several targets' Other"
            else:
                tsize = known.size(obj)
                test = f"{fmt(n['size'], SIZE_PLACES)}' against {obj}'s {fmt(tsize, SIZE_PLACES) if tsize else 'no size'}"
                lbn_names = [x for x in known.records[obj]['Other'] if x.startswith(CATALOGUE + ' ')]
                # Other nebulae Lynds identifies with the target, or (for one
                # that only lies inside it) any other claim
                rivals = [x for x in claimed[obj][True] + ([] if named else claimed[obj][False]) if x != name]
                if lbn_names:
                    reason = f'{obj} ({why}) already has {", ".join(lbn_names)}'
                elif rivals:
                    reason = (f'{obj} ({why}) is also claimed by {", ".join(rivals[:MAX_LISTED])}'
                              + (f' and {len(rivals) - MAX_LISTED} more' if len(rivals) > MAX_LISTED else ''))
                elif not comparable(n['size'], tsize):
                    reason = f'{obj} ({why}): {test}, not within a factor of 3'
                else:
                    add_to(obj, known.records[obj]['Catalogue'], common=common, other=[name])
                    report['paired'].append(f'{obj}: + {name} ({why}; {test}, brightness {n["bright"]})')
                    continue
            # A nebula Lynds identifies with a target is part of it, never a
            # target of its own
            adding = not named and (passes_cut(n) or common)
            report['declined'].append(f'{name}: {reason}' + ('; added by the cut' if adding else ''))
            if named:
                report['identified'] += 1
                continue

        if not (passes_cut(n) or common):
            report['cut'] += 1
            continue
        add_to(name, CATALOGUE, common=common)
        rows[name].update({
            'Type': n['type'], 'RA': fmt(n['ra'], RA_PLACES), 'Dec': fmt(n['dec'], DEC_PLACES),
            'Const': constellation(bounds, n['ra'] * 15, n['dec']),
            'Size_max': fmt(n['size'], SIZE_PLACES), 'Size_min': fmt(n['size_min'], SIZE_PLACES),
        })
        report['new'].append(f"{name}: brightness {n['bright']}, {size}, {rows[name]['Const']}, {n['type']}"
                             + ('' if n['simbad'] else ", Lynds' position")
                             + ('' if passes_cut(n) else ', named')
                             + (f'; Common {", ".join(common)}' if common else '')
                             + (f"; Lynds' other name {n['other']}" if n['other'] else '')
                             + (f'; inside {candidates[name][0]}' if name in candidates else ''))

    write_rows(rows, known, additions_path)

    with open(report_path, 'w', encoding='utf-8') as f:
        f.write(f"Lynds' bright nebulae (process_raw_lbn.py, astryx #489)\n\n"
                f"{len(nebulae)} nebulae: {report['known']} already in the database, "
                f"{len(report['paired'])} paired with a target, {report['identified']} identified "
                f"with a target but not paired, {len(report['new'])} added, "
                f"{report['cut']} below the cut.\n")
        for title, key in (('Added', 'new'), ('LBN names added to targets', 'paired'),
                           ('Pairings turned down', 'declined')):
            f.write(f'\n{title} ({len(report[key])}):\n')
            f.writelines(f'  {line}\n' for line in report[key])
    print(f"Processed LBN: {len(report['new'])} nebulae added, {len(report['paired'])} LBN names added "
          f"to targets (report: {report_path})", file=sys.stderr)


if __name__ == '__main__':
    main(sys.argv)
