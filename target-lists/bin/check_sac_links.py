#!/usr/bin/env python3
"""
Drop SAC cross-references that OpenNGC contradicts.

Usage: check_sac_links.py SAC_CSV OPENNGC_TXT [OPENNGC_TXT ...] > OUT_CSV

Other lists an object's other names, and the scrubber and the app treat
every name there as the same object: the scrubber copies fields across and
merges the Other lists, and the app shows linked targets once. SAC's OTHER
column sometimes names a different object: an older identification (SAC's
NGC 558 = IC 117, where OpenNGC has IC 117 = NGC 560), a neighbour or a
component (NGC 1516A in NGC 1516), or a mistyped UGC or OCL number shared
by two unrelated objects (UGC 10353 on both NGC 6126 and NGC 6162, 228'
apart). OpenNGC (Corwin's identifications) is the reference for M, NGC and
IC, so two names are the same object when OpenNGC's Name and M/NGC/IC
columns, its Dup records included, join them; a NonEx record is no object.

  1. An M, NGC or IC name is dropped from a SAC record's Other when OpenNGC
     has both and calls them different objects.
  2. Any other name (UGC, OCL, ...) is dropped from every SAC record that
     lists it when OpenNGC calls two of those records different objects.
     Where OpenNGC knows only one of the records or neither (Barnard nebulae,
     say), they are different objects when they lie farther apart than half
     the larger one's size: LDN 1472 is on both B 1 and B 2, 69' apart. A
     group name goes too: Arp 331 on NGC 375, 382, 384 and 385 would make
     the app show the four galaxies as one target.

Each name dropped goes to stderr. Uses only the Python standard library.
"""

import csv
import math
import re
import sys

OPENNGC_NONEX = 'NonEx'
CROSS_COLUMNS = ('M', 'NGC', 'IC')
ARCMIN_PER_DEGREE = 60


def key(name):
    """'NGC0618', 'NGC  618', 'NGC 3058 NED 02' -> 'NGC 618', 'NGC 3058NED02'."""
    name = ' '.join(name.split())
    m = re.match(r'^(M|NGC|IC)\s*0*(\d+)\s*(.*)$', name, re.IGNORECASE)
    if m:
        return f'{m.group(1).upper()} {m.group(2)}{m.group(3).replace(" ", "").upper()}'
    return name


class OpenNGC:
    """Which M, NGC and IC names OpenNGC treats as one object."""

    def __init__(self, paths):
        self.parent = {}
        self.nonex = set()
        for path in paths:
            with open(path, newline='', encoding='utf-8') as f:
                for row in csv.DictReader(f, delimiter=';'):
                    name = key(row['Name'])
                    if row['Type'] == OPENNGC_NONEX:
                        self.nonex.add(name)
                        continue
                    self.find(name)
                    for column in CROSS_COLUMNS:
                        for number in (row[column] or '').split(','):
                            if number.strip():
                                self.union(name, key(f'{column} {number.strip()}'))

    def find(self, name):
        root = self.parent.setdefault(name, name)
        while root != self.parent[root]:
            root = self.parent[root]
        self.parent[name] = root
        return root

    def union(self, a, b):
        self.parent[self.find(a)] = self.find(b)

    def knows(self, name):
        return key(name) in self.parent or key(name) in self.nonex

    def different(self, a, b):
        a, b = key(a), key(b)
        if a == b or not (self.knows(a) and self.knows(b)):
            return False
        return a in self.nonex or b in self.nonex or self.find(a) != self.find(b)


def apart(a, b):
    """Whether two SAC rows lie farther apart than half the larger one's size."""
    try:
        ra1, dec1, ra2, dec2 = (math.radians(float(x)) for x in
                                (float(a['RA']) * 15, a['Dec'], float(b['RA']) * 15, b['Dec']))
    except ValueError:
        return False
    sizes = [float(r['Size_max']) for r in (a, b) if r['Size_max'].strip()]
    cos_sep = (math.sin(dec1) * math.sin(dec2)
               + math.cos(dec1) * math.cos(dec2) * math.cos(ra1 - ra2))
    separation = math.degrees(math.acos(max(-1.0, min(1.0, cos_sep)))) * ARCMIN_PER_DEGREE
    return separation > max(sizes, default=0) / 2


def split_other(value):
    return [name.strip() for name in value.split(',') if name.strip()]


def main(argv):
    if len(argv) < 3:
        print(__doc__.strip().splitlines()[2], file=sys.stderr)
        return 2
    sac_path, openngc_paths = argv[1], argv[2:]
    openngc = OpenNGC(openngc_paths)

    with open(sac_path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        fields = reader.fieldnames
        rows = list(reader)

    dropped = {}   # Object -> names dropped from its Other
    # 1. M, NGC and IC names OpenNGC calls a different object
    for row in rows:
        for name in split_other(row['Other']):
            if openngc.different(row['Object'], name):
                dropped.setdefault(row['Object'], []).append(name)

    # 2. Other names shared by records OpenNGC calls different objects
    def different(a, b):
        if openngc.knows(a['Object']) and openngc.knows(b['Object']):
            return openngc.different(a['Object'], b['Object'])
        return apart(a, b)

    holders = {}
    for row in rows:
        for name in split_other(row['Other']):
            if key(name).split(' ')[0] not in CROSS_COLUMNS:
                holders.setdefault(key(name), []).append(row)
    for name, held_by in holders.items():
        if any(different(a, b) for i, a in enumerate(held_by) for b in held_by[i + 1:]):
            for row in held_by:
                dropped.setdefault(row['Object'], []).append(name)

    for row in rows:
        if row['Object'] in dropped:
            gone = {key(n) for n in dropped[row['Object']]}
            kept = [n for n in split_other(row['Other']) if key(n) not in gone]
            print(f"check_sac_links: {row['Object']}: dropped {', '.join(dropped[row['Object']])} "
                  f"(Other was '{row['Other']}')", file=sys.stderr)
            row['Other'] = ', '.join(kept)

    writer = csv.DictWriter(sys.stdout, fieldnames=fields, quoting=csv.QUOTE_ALL)
    writer.writeheader()
    writer.writerows(rows)
    print(f"check_sac_links: dropped {sum(len(v) for v in dropped.values())} names "
          f"from {len(dropped)} SAC records", file=sys.stderr)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
