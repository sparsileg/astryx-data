#!/usr/bin/env python3
"""
The catalogue table, manual/catalogues.csv: one row per catalogue the build
acts on (astryx #477).

    Catalogue     the Catalogue column's value
    Prefixes      designation prefixes, space-separated (M for Messier)
    Keep          yes: in the database; no: dropped by the scrubber;
                  Extra: its targets join the Extra catalogue
    Fill_rank     when twins fill each other's empty fields, the order of
                  preference (the scrubber's --prefer); blank ranks last
    Display_rank  which twin the app's filter shows (TargetFilter); blank
                  ranks last
    Twin_size     yes: its sizes and position angle give way to a
                  better-ranked twin's (the scrubber's --twin-size), for a
                  list of other catalogues' objects (Messier, Caldwell) or
                  one with coarse sizes (vdB); blank: a twin keeps its own

    catalogues.py option TABLE keep|prefer|to-extra|twin-size
        Print the scrubber option's comma-separated list.

The build writes the kept catalogues into targets-meta.json (sources.py
meta); validate.py accepts the table's names and prefixes.

Uses only the Python standard library.
"""

import csv
import os
import sys

TABLE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'manual', 'catalogues.csv')
KEEP_VALUES = ('yes', 'no', 'Extra')
EXTRA = 'Extra'


def load(path=TABLE):
    with open(path, newline='', encoding='utf-8') as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        if r['Keep'] not in KEEP_VALUES:
            sys.exit(f"{path}: {r['Catalogue']}: Keep is {r['Keep']!r}, not one of {', '.join(KEEP_VALUES)}")
        if r['Twin_size'] not in ('yes', ''):
            sys.exit(f"{path}: {r['Catalogue']}: Twin_size is {r['Twin_size']!r}, not yes or empty")
        r['Prefixes'] = r['Prefixes'].split()
        for rank in ('Fill_rank', 'Display_rank'):
            r[rank] = int(r[rank]) if r[rank] else None
    return rows


def ranked(rows, rank):
    return [r['Catalogue'] for r in sorted((r for r in rows if r[rank] is not None), key=lambda r: r[rank])]


def option(rows, name):
    if name == 'keep':
        return [r['Catalogue'] for r in rows if r['Keep'] == 'yes']
    if name == 'prefer':
        return ranked(rows, 'Fill_rank')
    if name == 'to-extra':
        return [r['Catalogue'] for r in rows if r['Keep'] == EXTRA]
    if name == 'twin-size':
        return [r['Catalogue'] for r in rows if r['Twin_size'] == 'yes']
    sys.exit(f'catalogues.py: unknown option {name!r}')


def for_app(rows, counts):
    """The kept catalogues as targets-meta.json lists them, in display order:
    Extra takes the prefixes of the catalogues that become Extra."""
    extra_prefixes = [p for r in rows if r['Keep'] == EXTRA for p in r['Prefixes']]
    kept = [r for r in rows if r['Keep'] == 'yes']
    kept.sort(key=lambda r: (r['Display_rank'] is None, r['Display_rank'] or 0,
                             -counts.get(r['Catalogue'], 0), r['Catalogue']))
    return [{'name': r['Catalogue'],
             'prefixes': r['Prefixes'] + (extra_prefixes if r['Catalogue'] == EXTRA else []),
             'rank': r['Display_rank'],
             'count': counts.get(r['Catalogue'], 0)}
            for r in kept]


def main():
    if len(sys.argv) == 4 and sys.argv[1] == 'option':
        print(','.join(option(load(sys.argv[2]), sys.argv[3])))
        return 0
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == '__main__':
    sys.exit(main())
