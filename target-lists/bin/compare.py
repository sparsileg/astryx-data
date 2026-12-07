#!/usr/bin/env python3
"""
Compare a newly built target database with the previous one and check it.

Usage:
    compare.py NEW.csv [--previous OLD.csv] [--report FILE] [--max-drop-pct N]

Prints a summary (totals, counts per catalogue and type, added / removed /
changed objects) and writes the full detail to --report. Exits 1 if a check
fails, so a broken build is not installed:

  * the file has the wrong header, no records, or duplicate Object names
  * a record has RA outside 0-24 or Dec outside -90..+90, or a Pos_angle
    that is not whole degrees 0-180
  * a Group names no target, or a target that isn't in its own group
  * Messier or Caldwell lost any objects (closed catalogues)
  * the total, or any other catalogue, shrank by more than --max-drop-pct
  * a catalogue disappeared, or a Type value appeared that the previous
    database did not have (usually an unmapped type from a source file)

With --expect FILE..., also lists objects from those files (the manual
lists) that are not in the new database. That is a warning, not a failure:
the scrubber drops some on purpose, but a target you just added should not
be among them.

Uses only the Python standard library.
"""

import argparse
import csv
import sys
from collections import Counter

FIELDS = ['Object', 'Catalogue', 'Type', 'RA', 'Dec', 'Const', 'Mag', 'Subr',
          'Size_max', 'Size_min', 'Common', 'Other', 'Pos_angle', 'Group']
# A database built before Pos_angle (Issue #468) or Group (astryx #477) is
# read with them empty
LEGACY_HEADERS = (FIELDS[:-2], FIELDS[:-1])
CLOSED_CATALOGUES = ['Messier', 'Caldwell']
SUMMARY_LIST_LIMIT = 25


def load(path, legacy=False):
    with open(path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != FIELDS and not (legacy and reader.fieldnames in LEGACY_HEADERS):
            return None, [f"{path}: header is {reader.fieldnames}, expected {FIELDS}"]
        rows, errors, seen = {}, [], set()
        for line, row in enumerate(reader, start=2):
            obj = row['Object']
            if obj in seen:
                errors.append(f"{path}:{line}: duplicate Object '{obj}'")
            seen.add(obj)
            for field in FIELDS:
                row.setdefault(field, '')
            rows[obj] = row
    if not rows:
        errors.append(f"{path}: no records")
    return rows, errors


def coordinate_errors(rows):
    errors = []
    for obj, r in rows.items():
        try:
            if r['RA'] != '' and not 0 <= float(r['RA']) < 24:
                errors.append(f"{obj}: RA {r['RA']} outside 0-24")
            if r['Dec'] != '' and not -90 <= float(r['Dec']) <= 90:
                errors.append(f"{obj}: Dec {r['Dec']} outside -90..+90")
        except ValueError:
            errors.append(f"{obj}: RA/Dec not a number ({r['RA']!r}, {r['Dec']!r})")
        pa = r['Pos_angle']
        if pa != '' and not (pa.isdigit() and int(pa) <= 180):
            errors.append(f"{obj}: Pos_angle {pa!r} not whole degrees 0-180")
    return errors


def group_errors(rows):
    """A Group names a target in the database whose own Group is itself."""
    errors = []
    for obj, r in rows.items():
        g = r['Group']
        if g and (g not in rows or rows[g]['Group'] != g):
            errors.append(f"{obj}: Group {g!r} is not a target heading its own group")
    return errors


def count_table(title, old_counts, new_counts):
    keys = sorted(set(old_counts) | set(new_counts),
                  key=lambda k: (-new_counts.get(k, 0), k))
    lines = [f"{title:<16}{'previous':>10}{'new':>10}{'change':>10}"]
    for k in keys:
        o, n = old_counts.get(k, 0), new_counts.get(k, 0)
        delta = f"{n - o:+d}" if n != o else ''
        lines.append(f"  {k:<14}{o:>10}{n:>10}{delta:>10}")
    return lines


def pct_drop(old, new):
    return 0.0 if old == 0 or new >= old else (old - new) * 100.0 / old


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('new', help='newly built CSV')
    ap.add_argument('--previous', help='previous CSV to compare against')
    ap.add_argument('--report', help='write the full report to this file')
    ap.add_argument('--expect', nargs='+', default=[], metavar='FILE',
                    help='warn about objects in these CSV files missing from the new database')
    ap.add_argument('--max-drop-pct', type=float, default=2.0,
                    help='largest allowed shrink of the total or a catalogue, in percent (default 2)')
    args = ap.parse_args()

    new, failures = load(args.new)
    if new is None:
        print('\n'.join(failures), file=sys.stderr)
        return 1
    failures += coordinate_errors(new) + group_errors(new)

    summary, detail = [], []
    new_cat = Counter(r['Catalogue'] for r in new.values())
    new_type = Counter(r['Type'] for r in new.values())

    if not args.previous:
        summary.append(f"No previous database to compare with. New total: {len(new)}")
        summary += count_table('Catalogue', {}, new_cat)
    else:
        old, old_errors = load(args.previous, legacy=True)
        if old is None:
            print('\n'.join(old_errors), file=sys.stderr)
            return 1
        old_cat = Counter(r['Catalogue'] for r in old.values())
        old_type = Counter(r['Type'] for r in old.values())

        added = sorted(set(new) - set(old))
        removed = sorted(set(old) - set(new))
        changed = sorted(k for k in set(old) & set(new) if old[k] != new[k])

        summary.append(f"Previous: {args.previous}")
        summary.append(f"New:      {args.new}")
        summary.append('')
        summary.append(f"Total: {len(old)} -> {len(new)} ({len(new) - len(old):+d})   "
                       f"added {len(added)}, removed {len(removed)}, changed {len(changed)}")
        summary.append('')
        summary += count_table('Catalogue', old_cat, new_cat)
        if new_type != old_type:
            summary.append('')
            summary += count_table('Type', old_type, new_type)

        def listing(label, items, fmt):
            out = [f"{label} ({len(items)}):"] + [f"  {fmt(k)}" for k in items]
            return out if items else []

        added_fmt = lambda k: f"{k}  [{new[k]['Catalogue']}, {new[k]['Type']}] {new[k]['Common']}".rstrip()
        removed_fmt = lambda k: f"{k}  [{old[k]['Catalogue']}, {old[k]['Type']}] {old[k]['Common']}".rstrip()

        def changed_fmt(k):
            diffs = [f"{f}: {old[k][f]!r} -> {new[k][f]!r}" for f in FIELDS if old[k][f] != new[k][f]]
            return f"{k}  " + '; '.join(diffs)

        for label, items, fmt in (('Added', added, added_fmt),
                                  ('Removed', removed, removed_fmt),
                                  ('Changed', changed, changed_fmt)):
            full = listing(label, items, fmt)
            if full:
                detail += [''] + full
                summary.append('')
                summary += full[:SUMMARY_LIST_LIMIT + 1]
                if len(items) > SUMMARY_LIST_LIMIT:
                    summary.append(f"  ... {len(items) - SUMMARY_LIST_LIMIT} more in the report")

        # Checks against the previous database
        drop = pct_drop(len(old), len(new))
        if drop > args.max_drop_pct:
            failures.append(f"Total shrank {drop:.1f}% ({len(old)} -> {len(new)})")
        for cat, o in old_cat.items():
            n = new_cat.get(cat, 0)
            if n == 0:
                failures.append(f"Catalogue {cat} disappeared (had {o})")
            elif cat in CLOSED_CATALOGUES and n < o:
                failures.append(f"{cat} lost {o - n} object(s) ({o} -> {n})")
            elif pct_drop(o, n) > args.max_drop_pct:
                failures.append(f"Catalogue {cat} shrank {pct_drop(o, n):.1f}% ({o} -> {n})")
        for t in sorted(set(new_type) - set(old_type)):
            failures.append(f"New Type '{t}' ({new_type[t]} records) not in previous database")

    missing = []
    for path in args.expect:
        with open(path, newline='', encoding='utf-8') as f:
            missing += [f"{r['Object']}  ({path.rsplit('/', 1)[-1]})"
                        for r in csv.DictReader(f) if r['Object'] not in new]
    if missing:
        summary.append('')
        summary.append(f"Warning: {len(missing)} object(s) in the manual lists are not in the "
                       f"database (usually removed by the scrubber; see build/scrubber.log):")
        summary += [f"  {m}" for m in missing]

    summary.append('')
    if failures:
        summary.append(f"CHECKS FAILED ({len(failures)}):")
        summary += [f"  {f}" for f in failures]
    else:
        summary.append('All checks passed.')

    print('\n'.join(summary))
    if args.report:
        with open(args.report, 'w', encoding='utf-8') as f:
            f.write('\n'.join(summary + ['', '=' * 60, 'FULL DETAIL'] + detail) + '\n')
    return 1 if failures else 0


if __name__ == '__main__':
    sys.exit(main())
