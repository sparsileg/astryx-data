"""
Code the two Lynds converters share (astryx #487, #489): what the database
already holds when they run, and the test for a Lynds object and a target
being one object.

Both catalogues add only what the database doesn't have. build.sh finishes
each stage (convert, overrides, SAC's link check) before converting the
next, so a Lynds converter reads the earlier stages' CSVs and the manual
lists and sees the names they hold: every Object, and every name in an
Other field (the scrubber makes a record for those, as a twin).

Uses only the Python standard library.
"""

import csv
import math
import re
import sys

from common import FIELDS

ARCMIN_PER_DEGREE = 60
# A Lynds object and a target are one object only if their largest
# dimensions are within this factor of each other (astryx #487)
TWIN_SIZE_FACTOR = 3
POSITION_FIELDS = ('Type', 'RA', 'Dec', 'Size_max', 'Size_min')


def designation(name):
    """The scrubber's form of a name: single spaces, a space between
    catalogue and number ('LDN   66', 'NGC1952' -> 'LDN 66', 'NGC 1952')."""
    name = re.sub(r'\s+', ' ', name.strip())
    return re.sub(r'([A-Za-z])(\d)', r'\1 \2', name)


def split_names(value):
    return [designation(n) for n in (value or '').split(',') if n.strip()]


def number(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def separation(ra1_h, dec1, ra2_h, dec2):
    """Arcminutes between two positions (RA in hours, Dec in degrees)."""
    a1, d1, a2, d2 = (math.radians(x) for x in (ra1_h * 15, dec1, ra2_h * 15, dec2))
    c = math.sin(d1) * math.sin(d2) + math.cos(d1) * math.cos(d2) * math.cos(a1 - a2)
    return math.degrees(math.acos(max(-1.0, min(1.0, c)))) * ARCMIN_PER_DEGREE


def comparable(a, b):
    """Whether two sizes are within TWIN_SIZE_FACTOR of each other."""
    return bool(a and b) and max(a, b) / min(a, b) <= TWIN_SIZE_FACTOR


class Known:
    """The records and names the given database-format CSVs hold, as the
    merge would combine them: the first file with a value for a field wins."""

    def __init__(self, paths):
        self.records = {}
        self.holders = {}
        for path in paths:
            with open(path, newline='', encoding='utf-8') as f:
                for row in csv.DictReader(f):
                    obj = designation(row['Object'])
                    record = self.records.setdefault(obj, {'Object': obj, 'Catalogue': row['Catalogue'],
                                                           'Other': []})
                    for field in POSITION_FIELDS:
                        if not record.get(field) and (row.get(field) or '').strip():
                            record[field] = row[field].strip()
                    for name in split_names(row.get('Other')):
                        if name != obj:
                            record['Other'].append(name)
                            self.holders.setdefault(name, set()).add(obj)

    def has(self, name):
        return name in self.records or name in self.holders

    def size(self, obj):
        return number(self.records[obj].get('Size_max'))

    def position(self, obj):
        record = self.records[obj]
        ra, dec = number(record.get('RA')), number(record.get('Dec'))
        return None if ra is None or dec is None else (ra, dec)

    def inside(self, ra_h, dec, types):
        """The records of the given types whose extent (half the largest
        dimension) holds the position, nearest first, with the distance."""
        found = []
        for obj, record in self.records.items():
            size, pos = self.size(obj), self.position(obj)
            if record.get('Type') in types and size and pos:
                d = separation(ra_h, dec, *pos)
                if d <= size / 2:
                    found.append((d, obj))
        return sorted(found)


def write_rows(rows, known, additions_path):
    """Write a converter's rows: new records to stdout, the stage's CSV, and
    the names added to records the database holds already to additions_path,
    which build.sh merges after the manual lists. The merge fills only empty
    Size and Mag fields from a later file, so a row with only Other merged
    before the manual list that holds its target (sharpless.csv) would leave
    the target without a type or position."""
    def write(f, objects):
        w = csv.DictWriter(f, fieldnames=FIELDS, quoting=csv.QUOTE_ALL, lineterminator='\n')
        w.writeheader()
        for obj in sorted(objects, key=natural_key):
            w.writerow(rows[obj])

    write(sys.stdout, [obj for obj in rows if obj not in known.records])
    with open(additions_path, 'w', newline='', encoding='utf-8') as f:
        write(f, [obj for obj in rows if obj in known.records])


def natural_key(text):
    return [int(c) if c.isdigit() else c.lower() for c in re.split(r'(\d+)', text)]


def read_names(path, simbad_path, prefix):
    """manual/<catalogue>_names.csv: Object -> Common. A row that gives a
    SIMBAD identifier must match a NAME identifier SIMBAD gives that object
    (simbad_path, a TAP result with the object's identifier first and the
    name second); a row without one is a name imagers use, which needs none."""
    simbad = set()
    with open(simbad_path, newline='', encoding='utf-8') as f:
        for row in csv.reader(f, delimiter='\t'):
            if row and row[0].startswith(prefix):
                simbad.add((designation(row[0]), row[1]))
    names, problems = {}, []
    with open(path, newline='', encoding='utf-8') as f:
        for row in csv.DictReader(f):
            obj = designation(row['Object'])
            if row['SIMBAD'] and (obj, row['SIMBAD']) not in simbad:
                problems.append(f"{path}: SIMBAD gives {obj} no identifier '{row['SIMBAD']}'")
            names.setdefault(obj, []).append(row['Common'])
    return names, problems
