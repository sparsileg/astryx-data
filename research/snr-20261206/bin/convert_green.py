#!/usr/bin/env python3
"""
Trial: turn Green's catalogue of Galactic supernova remnants (2024 October
version, VizieR VII/297) into the database's CSV format, keeping only the
remnants Green's detailed listing says are seen optically, and report how
they overlap the installed database.

Usage: python3 -I convert_green.py RAW_DIR DATABASE_CSV OUT_DIR

RAW_DIR holds original_VII_297/snrs.dat, green_web/snrs.G*.html (Green's
per-remnant pages, whose "Optical:" line decides what is kept) and
constellation_bounds_VI_42.tsv. Writes snr.csv, dropped.txt and
overlap-report.txt to OUT_DIR.

Uses only the Python standard library.
"""

import csv
import html
import math
import os
import re
import sys

FIELDS = ['Object', 'Catalogue', 'Type', 'RA', 'Dec', 'Const', 'Mag', 'Subr',
          'Size_max', 'Size_min', 'Common', 'Other']
CATALOGUE = 'SNR'
TYPE = 'SNREM'
JD_J2000 = 2451545.0
JD_B1875 = 2405889.258550475
RA_PLACES = 4
DEC_PLACES = 4
# An "Optical:" line that only hopes for a detection doesn't count.
HEDGED = re.compile(r'\bpossibl[ey]\b', re.I)
# Database types that can't be a remnant's counterpart.
NOT_COUNTERPARTS = ('GALXY', 'GALCL', 'MPLAN', 'PLNET', 'QUASR')
NEAR_LIMIT = 6


def read_vizier_tsv(path):
    with open(path, encoding='utf-8') as f:
        body = [line.rstrip('\n') for line in f if not line.startswith('#') and line.strip()]
    header = body[0].split('\t')
    return [dict(zip(header, (c.strip() for c in line.split('\t')))) for line in body[3:]]


def fmt(x, places):
    s = f'{x:.{places}f}'.rstrip('0').rstrip('.')
    return '0' if s == '-0' else s


def precess_j2000_to_b1875(ra_deg, dec_deg):
    t = (JD_B1875 - JD_J2000) / 36525.0
    asec = math.pi / (180 * 3600)
    zeta = (2306.2181 * t + 0.30188 * t * t + 0.017998 * t ** 3) * asec
    z = (2306.2181 * t + 1.09468 * t * t + 0.018203 * t ** 3) * asec
    theta = (2004.3109 * t - 0.42665 * t * t - 0.041833 * t ** 3) * asec
    ra, dec = math.radians(ra_deg), math.radians(dec_deg)
    a = math.cos(dec) * math.sin(ra + zeta)
    b = math.cos(theta) * math.cos(dec) * math.cos(ra + zeta) - math.sin(theta) * math.sin(dec)
    c = math.sin(theta) * math.cos(dec) * math.cos(ra + zeta) + math.cos(theta) * math.sin(dec)
    return ((math.degrees(math.atan2(a, b)) + math.degrees(z)) % 360,
            math.degrees(math.asin(max(-1.0, min(1.0, c)))))


def load_boundaries(path):
    return [(float(r['RA_low']), float(r['RA_up']), float(r['DE_low']), r['const'].upper())
            for r in read_vizier_tsv(path)]


def constellation(bounds, ra_deg, dec_deg):
    ra, dec = precess_j2000_to_b1875(ra_deg, dec_deg)
    ra /= 15
    for low, up, dec_low, const in bounds:
        if dec_low <= dec and low <= ra < up:
            return const
    return ''


def short_name(green):
    """G006.4-00.1 -> G6.4-0.1, the form Green's pages and most papers use."""
    m = re.match(r'G(\d+\.\d)([+-])(\d+\.\d)$', green)
    return f'G{float(m.group(1)):.1f}{m.group(2)}{float(m.group(3)):.1f}'


def optical_line(page):
    text = re.sub(r'<[^>]*>', '', open(page, encoding='utf-8').read())
    for line in text.splitlines():
        if line.startswith('Optical:'):
            return html.unescape(line[len('Optical:'):]).replace('\xa0', ' ').strip()
    return ''


def split_names(text):
    """Green's names: commas between names; a name in parentheses covers more than the remnant."""
    common, other = [], []
    for name in (n.strip() for n in text.split(',')):
        if not name or name == '?':
            continue
        if name.startswith('(') and name.endswith(')'):
            continue  # a larger source the remnant is part of
        # A word name with no digits (Cassiopeia A, Cygnus Loop, Puppis A) is a common name.
        (other if re.search(r'\d', name) else common).append(name)
    return common, other


def parse_green(path):
    rows = []
    for line in open(path, encoding='utf-8'):
        line = line.rstrip('\n').ljust(88)
        rows.append({
            'snr': line[0:11].strip(),
            'ra_h': int(line[13:15]) + int(line[16:18]) / 60 + int(line[19:21]) / 3600,
            'dec': (-1 if line[23] == '-' else 1) * (int(line[24:26]) + int(line[27:29]) / 60),
            'maj': float(line[30:35]),
            'min': float(line[36:41]) if line[36:41].strip() else None,
            'type': line[43:45].strip(),
            'names': line[62:88].strip(),
        })
    return rows


def separation_arcmin(ra1, dec1, ra2, dec2):
    a1, d1, a2, d2 = map(math.radians, (ra1 * 15, dec1, ra2 * 15, dec2))
    c = math.sin(d1) * math.sin(d2) + math.cos(d1) * math.cos(d2) * math.cos(a1 - a2)
    return math.degrees(math.acos(max(-1, min(1, c)))) * 60


def main(argv):
    raw_dir, db_path, out_dir = argv[1:4]
    bounds = load_boundaries(os.path.join(raw_dir, 'constellation_bounds_VI_42.tsv'))
    db = list(csv.DictReader(open(db_path, encoding='utf-8')))
    kept, dropped = [], []
    for g in parse_green(os.path.join(raw_dir, 'original_VII_297', 'snrs.dat')):
        short = short_name(g['snr'])
        optical = optical_line(os.path.join(raw_dir, 'green_web', f'snrs.{short}.html'))
        if not optical or HEDGED.search(optical):
            dropped.append((g['snr'], optical or '(no optical entry)'))
            continue
        common, other = split_names(g['names'])
        row = {
            'Object': f"SNR {g['snr']}", 'Catalogue': CATALOGUE, 'Type': TYPE,
            'RA': fmt(g['ra_h'], RA_PLACES), 'Dec': fmt(g['dec'], DEC_PLACES),
            'Const': constellation(bounds, g['ra_h'] * 15, g['dec']),
            'Mag': '', 'Subr': '',
            'Size_max': fmt(g['maj'], 1), 'Size_min': fmt(g['min'] if g['min'] else g['maj'], 1),
            'Common': ', '.join(common), 'Other': ', '.join([short] + other),
        }
        kept.append((row, g, optical))

    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, 'snr.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        for row, _, _ in kept:
            w.writerow(row)
    with open(os.path.join(out_dir, 'dropped.txt'), 'w', encoding='utf-8') as f:
        f.write(f'{len(dropped)} remnants left out: no optical detection in Green\'s listing\n\n')
        for snr, why in dropped:
            f.write(f'{snr}\t{why}\n')

    candidates = [t for t in db if t['Type'] not in NOT_COUNTERPARTS]
    with open(os.path.join(out_dir, 'overlap-report.txt'), 'w', encoding='utf-8') as f:
        f.write(f'{len(kept)} optically detected remnants. For each: Green\'s optical note, then the\n'
                'database objects whose centre lies inside the remnant (SNREM first, then\n'
                f'nebulae nearest the centre, at most {NEAR_LIMIT}).\n\n')
        for row, g, optical in kept:
            ra, dec = float(row['RA']), float(row['Dec'])
            radius = g['maj'] / 2
            inside = sorted(((separation_arcmin(ra, dec, float(t['RA']), float(t['Dec'])), t)
                            for t in candidates
                            if abs(float(t['Dec']) - dec) * 60 <= radius
                            and separation_arcmin(ra, dec, float(t['RA']), float(t['Dec'])) <= radius),
                            key=lambda x: x[0])
            snrem = [(d, t) for d, t in inside if t['Type'] == 'SNREM']
            rest = [(d, t) for d, t in inside if t['Type'] != 'SNREM'][:NEAR_LIMIT]
            f.write(f"{row['Object']}  {row['Const']}  {row['Size_max']}x{row['Size_min']}'  "
                    f"{row['Common'] or '-'}  [{row['Other']}]\n    optical: {optical}\n")
            for d, t in snrem + rest:
                f.write(f"    {d:6.1f}'  {t['Object']} ({t['Catalogue']}, {t['Type']})"
                        f"{'  ' + t['Common'] if t['Common'] else ''}\n")
            f.write('\n')
    print(f'kept {len(kept)}, dropped {len(dropped)}')


if __name__ == '__main__':
    main(sys.argv)
