#!/usr/bin/env python3
"""
Apply manual/overrides.csv to one stage of the build.

Usage:
    apply_overrides.py --stage STAGE --overrides manual/overrides.csv INPUT.csv > OUTPUT.csv

Why: the merge only fills fields that earlier files left empty, so an
addendum cannot correct a value OpenNGC already has. Overrides replace
values, delete records, or rename them, without editing the files in
original/ (which stay identical to the published downloads; see
original/SOURCES.md).

overrides.csv columns:
    Stage   openngc, openngc_addendum or sac (a converted source, before the
            merge) or merged (the merged file, before the scrubber)
    Object  the Object name as it appears at that stage
    Field   one of the 12 database fields (Object renames the record), or
            DELETE to remove the record
    Value   the new value (ignored for DELETE)
    Reason  why; shown nowhere else, so be specific

Every override must match a record. One that matches nothing stops the build,
because it means the source changed and the override needs a second look.
Uses only the Python standard library.
"""

import argparse
import csv
import sys

FIELDS = ['Object', 'Catalogue', 'Type', 'RA', 'Dec', 'Const', 'Mag', 'Subr',
          'Size_max', 'Size_min', 'Common', 'Other']
STAGES = {'openngc', 'openngc_addendum', 'sac', 'merged'}


def load_overrides(path, stage):
    with open(path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        expected = ['Stage', 'Object', 'Field', 'Value', 'Reason']
        if reader.fieldnames != expected:
            sys.exit(f"Error: {path} header is {reader.fieldnames}, expected {expected}")
        result = []
        for line, row in enumerate(reader, start=2):
            if row['Stage'] not in STAGES:
                sys.exit(f"Error: {path}:{line}: unknown Stage '{row['Stage']}' (use {sorted(STAGES)})")
            if row['Field'] not in FIELDS and row['Field'] != 'DELETE':
                sys.exit(f"Error: {path}:{line}: unknown Field '{row['Field']}'")
            if not row['Reason'].strip():
                sys.exit(f"Error: {path}:{line}: Reason is empty")
            if row['Stage'] == stage:
                result.append((line, row))
        return result


def main():
    ap = argparse.ArgumentParser(description='Apply manual overrides to one build stage.')
    ap.add_argument('--stage', required=True, choices=sorted(STAGES))
    ap.add_argument('--overrides', required=True)
    ap.add_argument('input')
    args = ap.parse_args()

    overrides = load_overrides(args.overrides, args.stage)

    with open(args.input, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != FIELDS:
            sys.exit(f"Error: {args.input} header is {reader.fieldnames}, expected {FIELDS}")
        rows = list(reader)

    # Overrides apply in file order, so a rename can be followed by more
    # overrides that use the new name.
    index = {r['Object']: r for r in rows}
    for line, o in overrides:
        row = index.get(o['Object'])
        if row is None:
            sys.exit(f"Error: {args.overrides}:{line}: no record '{o['Object']}' at stage "
                     f"{args.stage}. The source may have changed; review this override.")
        if o['Field'] == 'DELETE':
            rows.remove(row)
            del index[o['Object']]
            print(f"override: deleted {o['Object']}", file=sys.stderr)
            continue
        print(f"override: {o['Object']} {o['Field']} {row[o['Field']]!r} -> {o['Value']!r}",
              file=sys.stderr)
        row[o['Field']] = o['Value']
        if o['Field'] == 'Object':
            del index[o['Object']]
            index[o['Value']] = row

    writer = csv.writer(sys.stdout, quoting=csv.QUOTE_ALL)
    writer.writerow(FIELDS)
    for r in rows:
        writer.writerow([r[f] for f in FIELDS])


if __name__ == '__main__':
    main()
