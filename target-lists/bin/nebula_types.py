#!/usr/bin/env python3
"""
The nebula types settled from published evidence (astryx #526).

Usage:
    nebula_types.py apply manual/nebula_types.csv MERGED.csv > OUT.csv
        Set the Type of every listed nebula in the merged file, and of the
        records that name one in Other. Run before the
        scrubber, so the twins it creates and fills take the settled type.
    nebula_types.py check manual/nebula_types.csv TARGETS.csv REPORT
        Check the finished database against the list, and write REPORT: the
        nebulae whose type rests on no evidence, and the disputed ones.

Why: the sources type many nebulae by eye, or not at all, and the converters
call an unspecified nebula BRTNB (emission). The list records what the
specialist catalogues and papers say; any other nebula keeps its source's
type but is reported, never silently trusted.

nebula_types.csv columns:
    Objects  the designations of one nebula, separated by commas. Every one
             must be in the finished database.
    Type     the database's type code
    Status   settled, mixed (more than one kind of nebula, typed by its main
             part) or disputed (the sources disagree and no paper settles it)
    Reason   why, where it isn't plain from the Source
    Source   the catalogue or paper that says so

The check fails, and stops the build, when a listed nebula is missing or has
another type, when a cluster with nebula has no kind (CL+NB), or when the twins of a group (one object) are different kinds
of nebula. Uses only the Python standard library.
"""

import csv
import sys
from collections import defaultdict

FIELDS = ['Objects', 'Type', 'Status', 'Reason', 'Source']
STATUSES = {'settled', 'mixed', 'disputed'}
# The types reported when nothing backs them. PLNNB and SNREM come from
# HASH and Green, the specialists, and need no entry here.
UNPROVEN_TYPES = {'BRTNB', 'REFNB', 'CL+EN', 'CL+RN'}
# The sources' cluster with nebulosity: the list must say which kind it is,
# CL+EN (emission) or CL+RN (reflection) (astryx #533)
UNSPLIT_TYPE = 'CL+NB'


def fail(problems):
    for problem in problems:
        print(f'nebula_types: {problem}', file=sys.stderr)
    sys.exit(1)


def load(path):
    """Designation -> its row of the list."""
    listed, problems = {}, []
    with open(path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != FIELDS:
            fail([f'{path}: header is {reader.fieldnames}, expected {FIELDS}'])
        for line, row in enumerate(reader, start=2):
            if row['Status'] not in STATUSES:
                problems.append(f"{path}:{line}: unknown Status '{row['Status']}'")
            if not row['Reason'].strip() and not row['Source'].strip():
                problems.append(f'{path}:{line}: no Reason and no Source')
            for name in (n.strip() for n in row['Objects'].split(',')):
                if name in listed:
                    problems.append(f'{path}:{line}: {name} is listed twice')
                listed[name] = row
    if problems:
        fail(problems)
    return listed


def read_rows(path):
    with open(path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        return reader.fieldnames, list(reader)


def through_other(row, listed):
    """The entry a record not listed itself takes from a listed name in its
    Other (Ced 33 = LBN 788): the scrubber copies its type to that twin. None
    when the names it holds have different types."""
    entries = [listed[n] for n in (n.strip() for n in row['Other'].split(',')) if n in listed]
    return entries[0] if len({e['Type'] for e in entries}) == 1 else None


def apply(list_path, merged_path):
    listed = load(list_path)
    fields, rows = read_rows(merged_path)
    changed = 0
    for row in rows:
        entry = listed.get(row['Object']) or through_other(row, listed)
        if entry and row['Type'] != entry['Type']:
            print(f"type: {row['Object']} {row['Type']!r} -> {entry['Type']!r}", file=sys.stderr)
            row['Type'] = entry['Type']
            changed += 1
    writer = csv.writer(sys.stdout, quoting=csv.QUOTE_ALL)
    writer.writerow(fields)
    for row in rows:
        writer.writerow([row[f] for f in fields])
    print(f'nebula_types: {changed} types set from {list_path}', file=sys.stderr)


def check(list_path, targets_path, report_path):
    listed = load(list_path)
    _, rows = read_rows(targets_path)
    targets = {r['Object']: r for r in rows}

    problems = []
    for name, entry in listed.items():
        if name not in targets:
            problems.append(f'{name} is in {list_path} but not in the database')
        elif targets[name]['Type'] != entry['Type']:
            problems.append(f"{name} is {targets[name]['Type']}, {list_path} says {entry['Type']}")

    problems += [f"{r['Object']} is {UNSPLIT_TYPE}; give it CL+EN or CL+RN in {list_path}"
                 for r in rows if r['Type'] == UNSPLIT_TYPE]

    groups = defaultdict(list)
    for row in rows:
        groups[row['Group'] or row['Object']].append(row)
    unproven, disputed = [], []
    for members in groups.values():
        types = {m['Type'] for m in members}
        names = ', '.join(m['Object'] for m in members)
        if len(types) > 1 and types & UNPROVEN_TYPES:
            problems.append(f"{names}: one object with the types {', '.join(sorted(types))}")
        entries = [listed[m['Object']] for m in members if m['Object'] in listed]
        kind = '/'.join(sorted(types))
        if not entries and types & UNPROVEN_TYPES:
            unproven.append(f"{kind}\t{names}\t{members[0]['Common']}")
        disputed += [f"{kind}\t{names}\t{e['Reason']}" for e in entries[:1]
                     if e['Status'] == 'disputed']

    with open(report_path, 'w', encoding='utf-8') as f:
        f.write(f'{len(unproven)} nebulae whose type rests on no evidence, only on the '
                f'source they came from\n\n')
        f.write('\n'.join(sorted(unproven)))
        f.write(f'\n\n{len(disputed)} disputed nebulae\n\n')
        f.write('\n'.join(sorted(disputed)) + '\n')
    if problems:
        fail(problems)
    print(f'   {len(listed)} designations have a type from published evidence; '
          f'{len(unproven)} nebulae have none')


def main():
    args = sys.argv[1:]
    if len(args) == 3 and args[0] == 'apply':
        return apply(*args[1:])
    if len(args) == 4 and args[0] == 'check':
        return check(*args[1:])
    sys.exit(__doc__)


if __name__ == '__main__':
    main()
