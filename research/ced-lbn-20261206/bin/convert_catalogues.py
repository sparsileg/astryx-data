#!/usr/bin/env python3
"""
Convert the vdB and Ced catalogues (VizieR TSV downloads in ../raw) to
Astryx's target-database CSV format, fill what blanks other sources can
(Magakian 2003 and SIMBAD cross-references, Ced sizes from SIMBAD, LBN or a
database twin, SIMBAD common names), and report how each overlaps the
installed database. LBN is used only as a source of sizes.

Usage: python3 -I convert_catalogues.py RAW_DIR DATABASE_CSV OUT_DIR

Writes OUT_DIR/vdb.csv, ced.csv (13 columns), fill-report.txt (each value
filled and its source) and overlap-report.txt. Nothing here touches astryx-data.

Const is worked out from the J2000 position with the Delporte boundaries
(VizieR VI/42, Roman 1987), after precessing to B1875 (IAU 1976).
"""

import csv
import math
import os
import re
import sys

HEADER = ['Object', 'Catalogue', 'Type', 'RA', 'Dec', 'Const', 'Mag', 'Subr',
          'Size_max', 'Size_min', 'Common', 'Other', 'Pos_angle']
MATCH_MIN_ARCMIN = 5.0          # position match radius, at least
JD_J2000 = 2451545.0
JD_B1875 = 2405889.258550475


def read_vizier_tsv(path):
    body = [l.rstrip('\n') for l in open(path, encoding='utf-8')
            if not l.startswith('#') and l.strip()]
    header = body[0].split('\t')
    # body[1] is units, body[2] dashes
    return [dict(zip(header, [c.strip() for c in l.split('\t')])) for l in body[3:]]


# --- Constellation from position -------------------------------------------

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
    ra1 = (math.degrees(math.atan2(a, b)) + math.degrees(z)) % 360
    return ra1, math.degrees(math.asin(max(-1, min(1, c))))


def load_boundaries(raw_dir):
    rows = read_vizier_tsv(os.path.join(raw_dir, 'constellation_bounds_VI_42.tsv'))
    return [(float(r['RA_low']), float(r['RA_up']), float(r['DE_low']), r['const'].upper())
            for r in rows]


def constellation(bounds, ra_hours, dec_deg):
    ra, dec = precess_j2000_to_b1875(ra_hours * 15, dec_deg)
    ra /= 15
    for lo, up, de, const in bounds:
        if de <= dec and lo <= ra < up:
            return const
    return ''


# --- Shared helpers ---------------------------------------------------------

def fmt(x, places=4):
    s = f'{x:.{places}f}'.rstrip('0').rstrip('.')
    return '0' if s == '-0' else s


def size(x):
    return fmt(float(x), 1) if x not in ('', None) else ''


def base_row(obj, catalogue, typ, r, bounds):
    ra = float(r['_RAJ2000']) / 15
    dec = float(r['_DEJ2000'])
    row = dict.fromkeys(HEADER, '')
    row.update(Object=obj, Catalogue=catalogue, Type=typ, RA=fmt(ra), Dec=fmt(dec),
               Const=constellation(bounds, ra, dec))
    return row


CATALOGUE_NAME = re.compile(r'^(NGC|IC|M)\s*(\d+)$')


def catalogue_name(name):
    """NGC / IC / M names as the database writes them; others ('' for none)."""
    m = CATALOGUE_NAME.match(name.strip())
    return f'{m.group(1)} {int(m.group(2))}' if m else ''


# --- The three catalogues ---------------------------------------------------

def convert_vdb(raw_dir, bounds):
    """vdB: reflection nebulae; the catalogue gives the largest radius seen on
    the blue and red plates, so the size is a circle twice the larger one."""
    out = []
    for r in read_vizier_tsv(os.path.join(raw_dir, 'vdb_VII_21.tsv')):
        row = base_row(f"vdB {int(r['VdB'])}", 'vdB', 'REFNB', r, bounds)
        radii = [float(x) for x in (r['BRadMax'], r['RRadMax']) if x]
        if radii:
            row['Size_max'] = row['Size_min'] = fmt(2 * max(radii), 1)
        out.append(row)
    return out


def convert_ced(raw_dir, bounds):
    """Ced: class A (nebulous cluster) is CL+NB, B 6 (quasi-planetary) PLNNB;
    otherwise an emission spectrum (E/e) is BRTNB, a continuous one (C/c)
    REFNB, and an unknown one BRTNB."""
    out = []
    for r in read_vizier_tsv(os.path.join(raw_dir, 'ced_VII_231.tsv')):
        cls, sp = r['Class'], r['SpNeb']
        if cls.startswith('A'):
            typ = 'CL+NB'
        elif cls == 'B 6':
            typ = 'PLNNB'
        elif 'E' in sp.upper() or not sp:
            typ = 'BRTNB'
        else:
            typ = 'REFNB'
        row = base_row(f"Ced {int(r['Ced'])}{r['m_Ced']}", 'Ced', typ, r, bounds)
        row['Size_max'] = size(r['Dim1'])
        row['Size_min'] = size(r['Dim2']) or row['Size_max']
        row['Other'] = catalogue_name(r['Name'])
        out.append(row)
    return out


# --- Filling the blanks -----------------------------------------------------

LETTERED = re.compile(r'[a-z]$')
SIZE_OTYPES_SKIP = {'OpC', 'Cl*', '**', '*', 'As*'}   # a star or cluster's size isn't the nebula's
NAME_WORDS = ('Nebula', 'Cloud', 'Loop')
NEBULA_OTYPES = {'RNe'}                # vdB are reflection nebulae
NAME_MATCH_ARCMIN = 1.0       # a SIMBAD name is the vdB's only at its position


def norm_id(raw):
    """A SIMBAD or Magakian identifier as the database writes it, or ''."""
    s = ' '.join(raw.strip().strip('"').split())
    m = re.match(r'^(NGC|IC|M|LBN|DG|Ced)\s*(\d+[a-z]?)$', s)
    if m:
        return f'{m.group(1)} {m.group(2).lstrip("0")}'
    m = re.match(r'^SH\s*2-\s*(\d+)$', s, re.IGNORECASE)
    if m:
        return f'Sh 2-{int(m.group(1))}'
    return ''


def magakian_ngc_ic(text):
    """'N1435,IC349', 'IC446=IC2167', 'N6726-7' -> NGC/IC names; '(?)' ones dropped."""
    out = []
    for part in re.split(r'[,=]', text):
        part = part.strip()
        if not part or '?' in part:
            continue
        m = re.match(r'^(N|IC)(\d+)([a-z]?)(?:-(\d+))?$', part)
        if not m:
            continue
        cat = 'NGC' if m.group(1) == 'N' else 'IC'
        out.append(f'{cat} {m.group(2)}{m.group(3)}')
        if m.group(4):   # N6726-7: NGC 6726 and NGC 6727
            first = m.group(2)
            out.append(f'{cat} {first[:len(first) - len(m.group(4))]}{m.group(4)}')
    return out


def add_other(row, names):
    have = [n.strip() for n in row['Other'].split(',') if n.strip()]
    for n in names:
        if n and n != row['Object'] and n not in have and not LETTERED.search(n):
            have.append(n)
    row['Other'] = ', '.join(have)


def add_common(row, names):
    have = [n.strip() for n in row['Common'].split(',') if n.strip()]
    lower = {n.lower() for n in have}
    for n in names:
        if n.lower() not in lower:
            have.append(n)
            lower.add(n.lower())
    row['Common'] = ', '.join(have)


def enrich(vdb, ced, raw_dir, db, notes):
    """Cross-references from Magakian (2003) and SIMBAD; Ced sizes from SIMBAD,
    LBN and database twins; common names from SIMBAD. notes gets one line
    per value filled, with its source."""
    by_ced = {r['Object']: r for r in ced}
    by_vdb = {r['Object']: r for r in vdb}
    db_by = {t['Object']: t for t in db}

    # Magakian: vdB -> NGC/IC, Ced, DG
    for r in read_vizier_tsv(os.path.join(raw_dir, 'magakian_J_A+A_399_141.tsv')):
        if not r['VdB'].isdigit():
            continue
        row = by_vdb.get(f"vdB {int(r['VdB'])}")
        if row is None:
            continue
        names = magakian_ngc_ic(r['NGC/IC'])
        ceds = []
        if r['Ced']:
            m = re.match(r'^(\d+)([a-z]?)((?:,[a-z])*)$', r['Ced'].replace(' ', ''))
            if m:
                ceds.append(f'Ced {m.group(1)}{m.group(2)}')
                ceds += [f'Ced {m.group(1)}{x}' for x in m.group(3).split(',') if x]
        names += ceds
        names += [f"DG {r[k]}" for k in ('DG', 'DG2') if r[k]]
        before = row['Other']
        add_other(row, names)
        for c in ceds:
            if c in by_ced:
                add_other(by_ced[c], [row['Object']])
        if row['Other'] != before:
            notes.append(f"{row['Object']}: Other += {row['Other'][len(before):].lstrip(', ')} (Magakian)")

    # SIMBAD: every identifier of each Ced object
    simbad = {}
    with open(os.path.join(raw_dir, 'simbad_ced_identifiers.tsv'), encoding='utf-8') as f:
        next(f)
        for line in f:
            c = [x.strip().strip('"') for x in line.rstrip('\n').split('\t')]
            key = norm_id(c[0])
            e = simbad.setdefault(key, {'otype': c[2], 'maj': c[5], 'min': c[6], 'pa': c[7],
                                         'ids': [], 'names': []})
            if c[8].startswith('NAME '):
                name = c[8][5:].strip()
                if name.endswith(NAME_WORDS):
                    name = name[4:] if name.startswith('the ') else name
                    e['names'].append(name[0].upper() + name[1:])
            else:
                n = norm_id(c[8])
                if n and n != key:
                    e['ids'].append(n)

    # SIMBAD: a named nebula at a vdB's own position (vdB's SIMBAD identifiers
    # are the illuminating stars, so names come by position instead)
    named = []
    with open(os.path.join(raw_dir, 'simbad_nebula_names.tsv'), encoding='utf-8') as f:
        next(f)
        for line in f:
            c = [x.strip().strip('"') for x in line.rstrip('\n').split('\t')]
            name = c[7][5:].strip()
            if c[2] and c[1] in NEBULA_OTYPES and name.endswith(NAME_WORDS):
                name = name[4:] if name.startswith('the ') else name
                named.append((float(c[2]) / 15, float(c[3]), name[0].upper() + name[1:]))
    for row in vdb:
        ra, dec = float(row['RA']), float(row['Dec'])
        hits = [n for a, d, n in named if abs(d - dec) * 60 <= NAME_MATCH_ARCMIN
                and separation_arcmin(ra, dec, a, d) <= NAME_MATCH_ARCMIN]
        if hits:
            add_common(row, hits)
            notes.append(f"{row['Object']}: Common = {row['Common']} (SIMBAD, by position)")

    lbn = {f"LBN {int(r['Seq'])}": r for r in read_vizier_tsv(os.path.join(raw_dir, 'lbn_VII_9.tsv'))}

    for row in ced:
        e = simbad.get(row['Object'])
        if e:
            before = row['Other']
            add_other(row, e['ids'])
            if row['Other'] != before:
                notes.append(f"{row['Object']}: Other += {row['Other'][len(before):].lstrip(', ')} (SIMBAD)")
            if e['names']:
                add_common(row, e['names'])
                notes.append(f"{row['Object']}: Common = {row['Common']} (SIMBAD)")
        if row['Size_max']:
            continue
        # Size, best source first
        if e and e['maj'] and e['otype'] not in SIZE_OTYPES_SKIP:
            row['Size_max'] = size(e['maj'])
            row['Size_min'] = size(e['min']) or row['Size_max']
            if e['pa'] and e['maj'] != e['min']:
                row['Pos_angle'] = str(int(float(e['pa'])))
            notes.append(f"{row['Object']}: size {row['Size_max']}x{row['Size_min']} PA {row['Pos_angle'] or '-'} (SIMBAD, {e['otype']})")
            continue
        others = [n.strip() for n in row['Other'].split(',')]
        lbns = [lbn[n] for n in others if n in lbn]
        if len(lbns) == 1:
            row['Size_max'] = size(lbns[0]['Diam1'])
            row['Size_min'] = size(lbns[0]['Diam2']) or row['Size_max']
            notes.append(f"{row['Object']}: size {row['Size_max']}x{row['Size_min']} (LBN {int(lbns[0]['Seq'])})")
            continue
        twins = [db_by[n] for n in others if n in db_by and db_by[n]['Size_max']]
        if twins:
            t = twins[0]
            row['Size_max'], row['Size_min'] = t['Size_max'], t['Size_min'] or t['Size_max']
            row['Pos_angle'] = t.get('Pos_angle', '')
            notes.append(f"{row['Object']}: size {row['Size_max']}x{row['Size_min']} (database twin {t['Object']})")


# --- Overlap with the installed database -----------------------------------

def separation_arcmin(ra1, dec1, ra2, dec2):
    a1, d1, a2, d2 = map(math.radians, (ra1 * 15, dec1, ra2 * 15, dec2))
    c = math.sin(d1) * math.sin(d2) + math.cos(d1) * math.cos(d2) * math.cos(a1 - a2)
    return math.degrees(math.acos(max(-1, min(1, c)))) * 60


def overlap(rows, db):
    by_object = {t['Object']: t for t in db}
    referenced = {}
    for t in db:
        for name in t['Other'].split(','):
            referenced.setdefault(name.strip(), t['Object'])
    fixed = [t for t in db if t['Type'] not in ('GALXY', 'GALCL', 'MPLAN', 'PLNET', 'QUASR')]
    result = []
    for r in rows:
        if r['Object'] in by_object:
            result.append((r, 'in database', r['Object'], 0)); continue
        if r['Object'] in referenced:
            result.append((r, 'named by', referenced[r['Object']], 0)); continue
        named = [n.strip() for n in r['Other'].split(',') if n.strip() in by_object]
        if named:
            result.append((r, 'names', ', '.join(named), 0)); continue
        ra, dec = float(r['RA']), float(r['Dec'])
        radius = max(MATCH_MIN_ARCMIN, float(r['Size_max'] or 0) / 2)
        best = min(((separation_arcmin(ra, dec, float(t['RA']), float(t['Dec'])), t) for t in fixed
                    if abs(float(t['Dec']) - dec) * 60 <= radius),
                   key=lambda x: x[0], default=(None, None))
        if best[0] is not None and best[0] <= radius:
            result.append((r, 'near', best[1]['Object'], best[0]))
        else:
            result.append((r, 'new', '', 0))
    return result


def main(argv):
    raw_dir, db_path, out_dir = argv[1:4]
    bounds = load_boundaries(raw_dir)
    db = list(csv.DictReader(open(db_path, encoding='utf-8')))

    # Check the constellation lookup against the database's own Const
    checked = [t for t in db if t['Const'] and t['RA'] not in ('0', '')]
    agree = sum(1 for t in checked if constellation(bounds, float(t['RA']), float(t['Dec'])) == t['Const'])

    report = [f'Constellation check: {agree} of {len(checked)} database targets agree '
              f'({100 * agree / len(checked):.2f}%)\n']
    vdb, ced = convert_vdb(raw_dir, bounds), convert_ced(raw_dir, bounds)
    notes = []
    enrich(vdb, ced, raw_dir, db, notes)
    with open(os.path.join(out_dir, 'fill-report.txt'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(notes) + '\n')
    for name, rows in (('vdb', vdb), ('ced', ced)):
        with open(os.path.join(out_dir, f'{name}.csv'), 'w', newline='', encoding='utf-8') as f:
            w = csv.DictWriter(f, fieldnames=HEADER, quoting=csv.QUOTE_ALL)
            w.writeheader()
            w.writerows(rows)
        res = overlap(rows, db)
        kinds = {}
        for _, kind, _, _ in res:
            kinds[kind] = kinds.get(kind, 0) + 1
        types = {}
        for r in rows:
            types[r['Type']] = types.get(r['Type'], 0) + 1
        nosize = sum(1 for r in rows if not r['Size_max'])
        noconst = sum(1 for r in rows if not r['Const'])
        report.append(f'== {name}.csv: {len(rows)} objects; types {types}; '
                      f'no size {nosize}; no Const {noconst}')
        report.append('   ' + ', '.join(f'{k} {v}' for k, v in sorted(kinds.items())))
        for r, kind, other, sep in res:
            extra = f' ({sep:.1f}\')' if kind == 'near' else ''
            report.append(f"   {r['Object']:<10} {r['Type']:<6} {r['Size_max'] or '-':>6}'  {kind} {other}{extra}")
        report.append('')
    with open(os.path.join(out_dir, 'overlap-report.txt'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(report))
    print('\n'.join(l for l in report if not l.startswith('   ') or l.startswith('   ') and ',' in l and "'" not in l))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
