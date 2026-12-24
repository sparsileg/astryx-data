#!/usr/bin/env python3
"""
Compare the nebula types in the target database with the specialist catalogues
(astryx #526). Reads only; writes catalogue-comparison.csv beside this folder.

Usage: compare_catalogues.py [DATABASE_CSV]      (Python 3, standard library)

Rows joined by the database's Group column are one nebula. For each nebula:

  WISE       Anderson et al. 2014, class K (measured RRL or H-alpha)  -> emission
  WR         Wolf-Rayet rings of research/wr-20261206                 -> emission
  Magakian   2003: C = continuous spectrum (reflection), CN = cometary,
             C+E = combined spectrum, ? = uncertain
  vdB        van den Bergh 1966                                       -> reflection
  Cederblad  1946: E, C = spectrum of the nebula OBSERVED; e, c only
             inferred from the star, so shown but never counted
  HASH       planetary nebulae (T true, L likely, P possible)
  Green      supernova remnants

MATCHING. First by designation; an LBN row also has the name Lynds gives it
(DG 174, S 249), and any row the PN G name SIMBAD gives it. Then by position
AND size: centres no farther apart than SEP_FRAC of the larger radius or
SEP_MIN, whichever is more, and radii within a factor RATIO.
An object of another size at the same place is only noted ("inside" /
"contains") and never decides. Magakian gives no sizes: position alone
counts only within max(1', a quarter of the nebula's radius), at most 3', and
only for nebulae up to 30' across.
A designation match whose centres are farther apart than the two radii
together plus 5' is flagged "far".
"""

import collections
import csv
import gzip
import io
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
REPO = os.path.dirname(os.path.dirname(OUT))
ORIG = os.path.join(REPO, 'target-lists', 'original')
CED = os.path.join(REPO, 'research', 'ced-lbn-20261206', 'raw', 'ced_VII_231.tsv')
WISE = os.path.join(OUT, 'raw', 'wise_J_ApJS_212_1_wisecat.tsv.gz')
SIMBAD = os.path.join(OUT, 'raw', 'simbad_sesame.tsv')

SEP_FRAC = 0.5
SEP_MIN = 1.5
RATIO = 3.0
MAGA_MAX_SIZE = 30.0
NEBULA = ('BRTNB', 'REFNB', 'CL+NB')
WR_RINGS = {  # database name: star (README of research/wr-20261206)
    'Sh 2-308': 'WR 6', 'NGC 2359': 'WR 7', 'NGC 3199': 'WR 18', 'RCW 58': 'WR 40',
    'RCW 104': 'WR 75', 'Sh 2-80': 'WR 124', 'NGC 6888': 'WR 136',
    'Sh 2-132': 'WR 152, WR 153', 'Sh 2-157': 'WR 157', 'WR 8': 'WR 8',
    'WR 16': 'WR 16', 'WR 102': 'WR 102', 'WR 128': 'WR 128', 'WR 134': 'WR 134'}


def sep(ra1, de1, ra2, de2):
    """Separation in arcminutes; degrees in."""
    a1, d1, a2, d2 = map(math.radians, (ra1, de1, ra2, de2))
    h = (math.sin((d2 - d1) / 2) ** 2
         + math.cos(d1) * math.cos(d2) * math.sin((a2 - a1) / 2) ** 2)
    return math.degrees(2 * math.asin(min(1, math.sqrt(h)))) * 60


def fnum(s):
    try:
        return float(s)
    except ValueError:
        return None


def vizier(path):
    op = gzip.open if path.endswith('.gz') else open
    with op(path, 'rb') as f:
        text = io.TextIOWrapper(f, encoding='utf-8')
        lines = [x for x in text if x.strip() and not x.startswith('#')]
    return [{k: (v or '').strip() for k, v in r.items()}
            for r in list(csv.DictReader(lines, delimiter='\t'))[2:]]


def names(row):
    out = {row['Object']}
    out.update(n.strip() for n in row['Other'].split(',') if n.strip())
    return out


# --- the catalogues: dicts with id, ra, dec, r (radius, arcmin), names, says -------

def load_wise():
    out = []
    for r in vizier(WISE):
        if r['Cl'] != 'K':
            continue
        ns = set()
        for t in (x.strip() for x in r['HIIName'].split(';')):
            m = re.match(r'^S(\d+)$', t)
            if m:
                ns.add('Sh 2-' + m.group(1))
            m = re.match(r'^RCW\s*(\d+)$', t)
            if m:
                ns.add('RCW ' + m.group(1))
        out.append(dict(id='WISE ' + r['WISE'], ra=float(r['_RA.icrs']), dec=float(r['_DE.icrs']),
                        r=float(r['Rad']) / 60, names=ns, says='K',
                        extra=r['HIIName']))
    return out


def ngcic(text):
    ns = set()
    for t in re.split(r'[,=]', text.replace('(?)', '')):
        t = t.strip()
        m = re.match(r'^(N|IC)?\s*(\d+)(?:-(\d+))?\w*$', t)
        if not m:
            continue
        cat = 'NGC' if m.group(1) == 'N' else 'IC'
        ns.add('%s %s' % (cat, m.group(2)))
        if m.group(3):
            ns.add('%s %s' % (cat, m.group(2)[:-len(m.group(3))] + m.group(3)))
    return ns


def load_magakian():
    out = []
    for r in vizier(os.path.join(ORIG, 'magakian_J_AA_399_141.tsv')):
        ns = ngcic(r['NGC/IC'])
        m = re.match(r'^(\d+)', r['VdB'])
        if m:
            ns.add('vdB ' + m.group(1))
        if r['DG']:
            ns.add('DG ' + r['DG'])
        for c in r['Ced'].split(','):
            m = re.match(r'^\d+[a-z]?$', c.strip())
            if m:
                ns.add('Ced ' + c.strip())
        for t in re.findall(r'(?:^|[ ,])Sh\s?(\d+)', r['Other']):
            ns.add('Sh 2-' + t)
        out.append(dict(id='Mag ' + r['Seq'], ra=float(r['_RAJ2000']), dec=float(r['_DEJ2000']),
                        r=None, names=ns, says=r['Class'] or '(blank)'))
    return out


def load_vdb():
    out = []
    for r in vizier(os.path.join(ORIG, 'vdb_VII_21.tsv')):
        rad = max(fnum(r['BRadMax']) or 0, fnum(r['RRadMax']) or 0) or None
        out.append(dict(id='vdB ' + r['VdB'], ra=float(r['_RAJ2000']), dec=float(r['_DEJ2000']),
                        r=rad, names={'vdB ' + r['VdB']}, says='refl'))
    return out


def load_ced():
    out = []
    for r in vizier(CED):
        ns = {'Ced ' + r['Ced'] + r['m_Ced']}
        m = re.match(r'^(NGC|IC)\s*(\d+)$', r['Name'])
        if m:
            ns.add('%s %s' % m.groups())
        dim = max(fnum(r['Dim1']) or 0, fnum(r['Dim2']) or 0)
        ra, de = fnum(r['_RAJ2000']), fnum(r['_DEJ2000'])
        if ra is None or de is None:
            continue
        out.append(dict(id='Ced ' + r['Ced'] + r['m_Ced'], ra=ra, dec=de, r=dim / 2 or None,
                        names=ns, says=r['SpNeb'] or '-'))
    return out


def load_hash():
    out = {}
    with open(os.path.join(ORIG, 'hash_pn.csv'), encoding='utf-8') as f:
        for r in csv.DictReader(f):
            d = fnum(r['MajDiam'])
            if r['idPNMain'] in out:
                continue
            nm = re.sub(r'^Abell\s*', 'Abell ', r['Name'].strip())
            nm = re.sub(r'^(NGC|IC)\s*0*', r'\1 ', nm)
            ns = {'PN G' + r['PNG'], nm}
            m = re.match(r'^Sh\s*2-(\d+)$', nm)
            if m:
                ns.add('Sh 2-' + m.group(1))
            out[r['idPNMain']] = dict(id='PN G%s %s' % (r['PNG'], r['Name'].strip()),
                                      ra=float(r['DRAJ2000']), dec=float(r['DDECJ2000']),
                                      r=d / 120 if d else None, names=ns, says=r['PNstat'])
    return list(out.values())


def load_green():
    out = []
    with open(os.path.join(ORIG, 'green_VII_297.dat'), encoding='utf-8') as f:
        for x in f:
            x = x.rstrip('\n').ljust(88)
            if not x.startswith('G'):
                continue
            ra = 15 * (int(x[13:15]) + int(x[16:18]) / 60 + int(x[19:21]) / 3600)
            de = (-1 if x[23] == '-' else 1) * (int(x[24:26]) + int(x[27:29]) / 60)
            g = x[0:11].strip()
            m = re.match(r'G(\d+)\.(\d)([+-])(\d+)\.(\d)', g)
            sim = 'SNR G%03d.%s%s%02d.%s' % (int(m.group(1)), m.group(2), m.group(3),
                                           int(m.group(4)), m.group(5))
            out.append(dict(id=g, ra=ra, dec=de, r=float(x[30:35]) / 2, names={sim},
                            says='SNR', extra=x[62:88].strip()))
    return out


def load_simbad():
    with open(SIMBAD, encoding='utf-8') as f:
        return {r['Object']: r for r in
                csv.DictReader((x for x in f if not x.startswith('#')), delimiter='\t')}


def load_lbn():
    """Lynds 1965: {LBN name: (colour index, the other name as a designation)}.
    Colour 1 is brightest on the blue plate, 4 on the red."""
    out = {}
    for r in vizier(os.path.join(ORIG, 'lbn_VII_9.tsv')):
        n = re.sub(r'\s+', ' ', r['Name'])
        n = re.sub(r'^S (\d+)$', r'Sh 2-\1', n)
        out['LBN ' + r['Seq']] = (r['Color'], n if re.match(r'^(DG|IC|NGC|Sh)', n) else '')
    return out


# --- matching ----------------------------------------------------------------------

def match(neb, cat, sizeless=False):
    """(kind, entry, separation) for each entry that touches the nebula.
    kind: desig, far, pos (position and size), inside, contains, near."""
    hits = []
    for e in cat:
        by_name = bool(e['names'] & neb['names'])
        best = None
        for m in neb['members']:
            if m['r'] is None and not by_name:
                continue
            if abs(m['dec'] - e['dec']) * 60 > (m['r'] or 0) + (e['r'] or 0) + 400 and not by_name:
                continue
            s = sep(m['ra'], m['dec'], e['ra'], e['dec'])
            r = m['r'] or 0
            if by_name:
                kind = 'far' if s > r + (e['r'] or 0) + 5 else 'desig'
            elif sizeless or e['r'] is None:
                if 2 * r <= MAGA_MAX_SIZE and s <= min(3, max(1, r / 4)):
                    kind = 'pos'
                elif s <= r:
                    kind = 'contains'
                else:
                    continue
            else:
                big, small = max(r, e['r']), min(r, e['r'])
                if s <= max(SEP_FRAC * big, SEP_MIN) and small and big / small <= RATIO:
                    kind = 'pos'
                elif s <= big:
                    kind = 'contains' if r >= e['r'] else 'inside'
                else:
                    continue
            rank = ('desig', 'far', 'pos', 'contains', 'inside').index(kind)
            if best is None or (rank, s) < best[0]:
                best = ((rank, s), kind)
        if best:
            hits.append((best[1], e, best[0][1]))
    hits.sort(key=lambda h: (('desig', 'far', 'pos', 'contains', 'inside').index(h[0]), h[2]))
    return hits


def show(hits, limit=3):
    main = [h for h in hits if h[0] in ('desig', 'pos', 'far')]
    other = [h for h in hits if h[0] in ('contains', 'inside')]
    parts = ['%s=%s (%s %.1f\')' % (h[1]['id'], h[1]['says'], h[0], h[2]) for h in main[:limit]]
    if len(main) > limit:
        parts.append('+%d more' % (len(main) - limit))
    for kind in ('contains', 'inside'):
        n = [h for h in other if h[0] == kind]
        if n:
            parts.append('%s %d: %s' % (kind, len(n), ', '.join(h[1]['id'] for h in n[:2])))
    return '; '.join(parts)


def verdict(neb, h):
    """What the catalogues together say: emission, reflection, mixed, conflict, none."""
    ok = lambda hits: [x for x in hits if x[0] in ('desig', 'pos')]
    em, refl, mixed, weak = [], [], [], []
    if ok(h['wise']):
        em.append('WISE K')
    if neb['wr']:
        em.append('WR ring')
    for _, e, _s in ok(h['maga']):
        c = e['says']
        if 'E' in c and 'C' in c:
            (weak if '?' in c else mixed).append('Magakian ' + c)
        elif c in ('C', 'CN', 'C+CN', 'C,CN', 'C,CN?'):
            refl.append('Magakian ' + c)
        else:
            weak.append('Magakian ' + c)
    if ok(h['vdb']):
        refl.append('vdB')
    if mixed or (em and refl):
        v = 'both'
    elif em:
        v = 'emission'
    elif refl:
        v = 'reflection'
    else:
        v = 'none'
    return v, sorted(set(em + mixed + refl + weak))


def load_nebulae(path, types):
    with open(path, encoding='utf-8') as f:
        rows = [r for r in csv.DictReader(f)]
    groups = collections.OrderedDict()
    for r in rows:
        groups.setdefault(r['Group'] or r['Object'], []).append(r)
    out = []
    lbn, simbad = load_lbn(), load_simbad()
    for g, rs in groups.items():
        if not any(r['Type'] in types for r in rs):
            continue
        ns = set().union(*(names(r) for r in rs))
        lynds = [lbn[r['Object']] for r in rs if r['Object'] in lbn]
        ns.update(n for _, n in lynds if n.startswith('DG'))
        sim = [simbad[r['Object']] for r in rs if r['Object'] in simbad]
        ns.update(i for x in sim for i in x['Identifiers'].split('; ') if i.startswith('PN G'))
        out.append(dict(
            key=g, rows=rs, names=ns,
            colour=''.join(sorted({c for c, _ in lynds if c})),
            simbad=', '.join('%s=%s' % (x['Object'], x['Otype']) for x in sim if x['Otype']),
            types=sorted({r['Type'] for r in rs}),
            common=sorted({c.strip() for r in rs for c in r['Common'].split(',') if c.strip()}),
            members=[dict(ra=float(r['RA']) * 15, dec=float(r['Dec']),
                          r=(fnum(r['Size_max']) or 0) / 2 or None) for r in rs],
            size=max([fnum(r['Size_max']) or 0 for r in rs]),
            wr=', '.join(sorted({WR_RINGS[n] for n in ns if n in WR_RINGS}))))
    return out


def compare(path, types=NEBULA):
    cats = dict(wise=load_wise(), maga=load_magakian(), vdb=load_vdb(), ced=load_ced(),
                hash=load_hash(), green=load_green())
    out = []
    for n in load_nebulae(path, types):
        h = {k: match(n, c, k == 'maga') for k, c in cats.items()}
        v, why = verdict(n, h)
        out.append((n, h, v, why))
    return out


def current_db():
    d = os.path.join(REPO, 'src', 'data')
    return os.path.join(d, 'astryx-targets-1797702593.csv')


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else current_db()
    res = compare(path)
    with open(os.path.join(OUT, 'catalogue-comparison.csv'), 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['Nebula', 'Designations', 'Common', 'Type_now', 'Size_max', 'Catalogues_say',
                    'Because', 'WISE', 'Magakian', 'vdB', 'Cederblad', 'HASH', 'Green', 'WR', 'Lynds_colour', 'SIMBAD'])
        for n, h, v, why in res:
            w.writerow([n['key'], ', '.join(r['Object'] for r in n['rows']), ', '.join(n['common']),
                        '/'.join(n['types']), '%g' % n['size'], v, '; '.join(why),
                        show(h['wise']), show(h['maga']), show(h['vdb']), show(h['ced']),
                        show(h['hash']), show(h['green']), n['wr'], n['colour'], n['simbad']])
    c = collections.Counter(('/'.join(n['types']), v) for n, h, v, why in res)
    print(len(res), 'nebulae')
    for k in sorted(c):
        print('%-14s %-11s %d' % (k + (c[k],)))


if __name__ == '__main__':
    main()
