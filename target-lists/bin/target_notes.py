#!/usr/bin/env python3
"""Imaging notes on targets, shipped with the target database (astryx #530).

    target_notes.py check manual/target-notes.md TARGETS.csv
        Check the notes against TARGETS.csv, the finished database, and
        print how many there are. Exit 1, listing every problem, if one
        names no target, has no text or no source, or two are on one object
        (one Group).

    target_notes.py export manual/target-notes.md TARGETS.csv
        Check them the same way and print them as the JSON the app reads,
        {designation: text}, a line of text to a paragraph or bullet.

The file is Markdown. Each note starts with a "## " heading, the target's
designation, and runs to the next one:

    ## IC 63
    Sources: https://..., https://...

    A paragraph, on one line or wrapped over several.

    - A bullet, which may be wrapped too, its other lines indented.

"Sources:" is where the note's facts were checked; it isn't shipped. What is
above the first heading is for people and is ignored. The app shows each
paragraph and bullet as plain text, with no other Markdown.

Uses only the Python standard library.
"""

import csv
import json
import re
import sys

HEADING = re.compile(r'##\s+(.+?)\s*$')
SOURCES = 'Sources:'
BULLET = '- '


def parse(path):
    """[(designation, sources, text)], the text one line to a paragraph or bullet."""
    records = []
    with open(path, encoding='utf-8') as f:
        for line in f:
            heading = HEADING.match(line)
            if heading:
                records.append((heading.group(1), []))
            elif records:
                records[-1][1].append(line.rstrip())
    return [(designation, *_split(lines)) for designation, lines in records]


def _split(lines):
    sources, text, joins = '', [], False
    for line in lines:
        stripped = line.strip()
        if stripped.startswith(SOURCES):
            sources, joins = stripped[len(SOURCES):].strip(), False
        elif not stripped:
            joins = False
        elif joins and not stripped.startswith(BULLET):
            text[-1] += ' ' + stripped
        else:
            text.append(stripped)
            joins = True
    return sources, '\n'.join(text)


def load(path, rows):
    """{designation: text} for the database's rows; None, after printing the
    problems, if a note doesn't fit."""
    groups = {r['Object']: r['Group'] or r['Object'] for r in rows}
    notes, on_object, problems = {}, {}, []
    for designation, sources, text in parse(path):
        if designation not in groups:
            problems.append(f'{designation} is not a target')
            continue
        if not text:
            problems.append(f'{designation} has no text')
        if not sources:
            problems.append(f'{designation} has no "{SOURCES}" line')
        other = on_object.setdefault(groups[designation], designation)
        if designation in notes:
            problems.append(f'{designation} has two notes')
        elif other != designation:
            problems.append(f'{designation} and {other} are one object, with a note each')
        notes[designation] = text
    for problem in problems:
        print(f'target_notes.py: {path}: {problem}', file=sys.stderr)
    return None if problems else notes


def main():
    if len(sys.argv) != 4 or sys.argv[1] not in ('check', 'export'):
        print(__doc__, file=sys.stderr)
        return 2
    with open(sys.argv[3], newline='', encoding='utf-8') as f:
        notes = load(sys.argv[2], list(csv.DictReader(f)))
    if notes is None:
        return 1
    if sys.argv[1] == 'export':
        print(json.dumps(notes, indent=4, ensure_ascii=False))
    else:
        print(f'   {len(notes)} imaging notes')
    return 0


if __name__ == '__main__':
    sys.exit(main())
