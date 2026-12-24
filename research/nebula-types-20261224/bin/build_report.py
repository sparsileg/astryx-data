#!/usr/bin/env python3
"""
Merge the catalogue comparison with the individual lookups and write the
report files of astryx #526. Changes nothing outside this folder.

Usage: build_report.py [DATABASE_CSV]      (Python 3, standard library)

Reads  lookups.txt, names.txt (made by hand, beside this script), ../raw/ and
       the catalogues, through compare_catalogues.py
Writes ../catalogue-comparison.csv, all-nebulae.csv, proposed-changes.csv,
       common-names.csv, lookups.md
"""

import collections
import csv
import os
import sys

import compare_catalogues as cc

OUT = cc.OUT
REFS = {
    'Magakian': 'Magakian 2003, 2003A&A...399..141M (VizieR J/A+A/399/141)',
    'vdB': 'van den Bergh 1966, 1966AJ.....71..990V (VizieR VII/21)',
    'WISE': 'Anderson et al. 2014, 2014ApJS..212....1A (VizieR J/ApJS/212/1)',
    'HASH': 'HASH PN database (hashpn.space, export 2026-12-17)',
    'GREEN': 'Green 2024 (VizieR VII/297)',
    'CED': 'Cederblad 1946 (VizieR VII/231), spectrum of the nebula',
    'SIMBAD': 'SIMBAD (Sesame, 2026-12-24)',
    'NED': 'NED (2026-12-24)',
    'WR': 'research/wr-20261206',
    'Bica': 'Bica et al. 1999, 1999AJ....117..238B; Bica & Dutra 2000, 2000AJ....119.1214B',
}
URLS = {'W': 'https://en.wikipedia.org/wiki/%s', 'D': 'https://www.deepskycorner.ch/obj/%s.en.php',
        'C': 'https://www.constellation-guide.com/%s/', 'G': 'https://www.go-astronomy.com/%s'}


def tsv(name):
    with open(os.path.join(OUT, 'raw', name), encoding='utf-8') as f:
        return list(csv.DictReader((x for x in f if not x.startswith('#')), delimiter='\t'))


def hand(name, n):
    out = []
    with open(os.path.join(cc.HERE, name), encoding='utf-8') as f:
        for i, x in enumerate(f, 1):
            if x.startswith('#') or not x.strip():
                continue
            p = [q.strip() for q in x.rstrip('\n').split('|')]
            if len(p) != n:
                sys.exit('%s line %d: %d fields, not %d' % (name, i, len(p), n))
            out.append(p)
    return out


def source(text):
    """(label, reference or URL, finding) of one source in lookups.txt."""
    lab, _, q = text.partition('=')
    if lab.startswith('arXiv:'):
        return 'arXiv', 'https://arxiv.org/abs/' + lab[6:], q
    if lab.startswith('PDF:'):
        return 'arXiv (full text)', 'https://arxiv.org/abs/' + lab[4:], q
    if lab.startswith('WEB:'):
        # the URL may hold '=' itself; the finding is after the last one
        u, _, q = text[4:].rpartition('=')
        return 'web', u, q
    return lab, REFS[lab], q


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else cc.current_db()
    sys.argv = [sys.argv[0], path]
    cc.main()
    look = {f[0]: f[1:] for f in hand('lookups.txt', 7)}
    ned = {r['Object']: r for r in tsv('ned_types.tsv')}
    simbad = cc.load_simbad()
    bica = collections.defaultdict(list)
    for r in tsv('magellanic_bica.tsv'):
        bica[r['Object']].append(r)

    res = cc.compare(path)
    keys = {n['key'] for n, *_ in res}
    extra = [k for k in look if k not in keys]
    more = [r for r in cc.compare(path, ('PLNNB', 'SNREM', 'Stars')) if r[0]['key'] in extra]
    missing = set(extra) - {r[0]['key'] for r in more}
    if missing:
        sys.exit('lookups.txt: not a nebula of the database: ' + ', '.join(sorted(missing)))

    allrows, changes, counts = [], [], collections.Counter()
    for n, h, v, why in res + more:
        rows = n['rows']
        now = '/'.join(n['types'])
        outside = [r['Object'] for r in rows if ned.get(r['Object'], {}).get('Type') in ('HII', 'EmLS')
                   or bica.get(r['Object'])]
        new, which, mixed, reason, src, how = '', rows, 'no', '', '', ''
        if n['key'] in look:
            st, typ, only, mixed, sources, reason = look[n['key']]
            how = 'lookup'
            ss = [source(s) for s in sources.split(';;') if s]
            src = '; '.join(b for a, b, _ in ss)
            agree = {'REFNB': ('Magakian', 'vdB'), 'BRTNB': ('WISE', 'WR')}.get(typ, ())
            for k in agree:
                if any(w.startswith(k) for w in why) and REFS[k] not in src:
                    src = '; '.join(filter(None, [REFS[k], src]))
            new = '' if typ == '-' else typ
            if only:
                which = [r for r in rows if r['Object'] in [x.strip() for x in only.split(',')]]
        elif v == 'emission':
            st, how = 'settled', 'catalogue'
        elif v == 'reflection':
            st, how = 'settled', 'catalogue'
            if now == 'BRTNB':
                sys.exit('reflection only in the catalogues, needs a line in lookups.txt: ' + n['key'])
        elif v == 'both':
            sys.exit('catalogues disagree, needs a line in lookups.txt: ' + n['key'])
        elif outside:
            st, how = 'settled', 'other galaxy'
            nt = [ned[r['Object']] for r in rows if ned.get(r['Object'], {}).get('Type') == 'HII']
            bb = [b for r in rows for b in bica.get(r['Object'], []) if b['Class'].startswith('N')]
            if bb:
                reason, src = '%s, class %s (%s)' % (bb[0]['Catalogue'], bb[0]['Class'], bb[0]['Names'][:60]), REFS['Bica']
            elif nt:
                reason, src = 'NED: H II region (%s)' % nt[0]['NED_name'], REFS['NED']
            else:
                b = bica[outside[0]][0]
                st, how = 'no evidence', ''
                reason, src = '%s, class %s: an association, not a nebula' % (b['Catalogue'], b['Class']), REFS['Bica']
        elif any('LHA 1' in simbad[r['Object']]['Identifiers'] for r in rows if r['Object'] in simbad):
            st, how = 'settled', 'other galaxy'
            reason, src = "SIMBAD: has a number in Henize's list of H-alpha emission nebulae", REFS['SIMBAD']
        else:
            st, how = 'no evidence', ''
        ids = {x for r in rows for x in [r['Object']]}
        if not src:
            src = '; '.join(REFS[k] for k in ('Magakian', 'vdB', 'WISE', 'WR')
                            if any(w.startswith(k) or (k == 'WR' and w.startswith('WR')) for w in why))
        desig = ', '.join(r['Object'] for r in rows)
        inbase = n['key'] in keys
        counts[st if inbase else 'extra ' + st] += 1
        nedt = '; '.join('%s: %s' % (r['Object'], ned[r['Object']]['Type']) for r in rows
                         if ned.get(r['Object'], {}).get('Type'))
        allrows.append([desig, ', '.join(n['common']), now, new, st, mixed, how, cc.show(h['wise']),
                        cc.show(h['maga']), cc.show(h['vdb']), cc.show(h['ced']), cc.show(h['hash']),
                        cc.show(h['green']), n['wr'], n['colour'], n['simbad'], nedt, reason, src])
        if new:
            ch = [r for r in which if r['Type'] != new]
            if not ch:
                sys.exit('nothing to change: ' + n['key'])
            kept = [r['Object'] for r in rows if r not in ch and r['Type'] != new]
            changes.append([desig, ', '.join(n['common']), ', '.join(r['Object'] for r in ch),
                            '/'.join(sorted({r['Type'] for r in ch})), new, mixed, src, st, reason])
            if kept and n['key'] != 'IC 444':
                sys.exit('twins with different types: %s keeps %s' % (n['key'], kept))

    order = {'GALXY': 0, 'SNREM': 1, 'PLNNB': 2, 'REFNB': 3, 'BRTNB': 4}
    changes.sort(key=lambda r: (order[r[4]], not r[1], r[0]))
    write('proposed-changes.csv', ['Designations', 'Common', 'Rows_that_change', 'Type_now', 'Proposed',
                                   'Mixed', 'Source', 'Confidence', 'Reason'], changes)
    write('all-nebulae.csv', ['Designations', 'Common', 'Type_now', 'Proposed', 'Status', 'Mixed',
                              'Decided_by', 'WISE', 'Magakian', 'vdB', 'Cederblad', 'HASH', 'Green', 'WR',
                              'Lynds_colour', 'SIMBAD', 'NED', 'Reason', 'Source'], allrows)

    with open(os.path.join(OUT, 'lookups.md'), 'w', encoding='utf-8') as f:
        f.write('# Individual type lookups\n\n'
                'Written by `bin/build_report.py` from `bin/lookups.txt`. Quoted words were found in the\n'
                'abstract or the full text of the source on 2026-12-24. A catalogue is named by what it\n'
                'says about the nebula; references are at the end.\n')
        for title, pick in (('Type should change', lambda k: look[k][1] != '-'),
                            ('No change, evidence found', lambda k: look[k][1] == '-' and look[k][0] != 'no evidence'),
                            ('No evidence found', lambda k: look[k][0] == 'no evidence')):
            f.write('\n## %s\n\n' % title)
            byk = {r[0]['key']: r[0] for r in res + more}
            for k in look:
                if not pick(k):
                    continue
                st, typ, only, mixed, sources, reason = look[k]
                n = byk[k]
                f.write('- **%s**%s: %s. %s.%s' % (
                    ', '.join(r['Object'] for r in n['rows']),
                    ' (%s)' % ', '.join(n['common'][:2]) if n['common'] else '',
                    ('%s → **%s**' % ('/'.join(n['types']), typ)) if typ != '-' else 'stays ' + '/'.join(n['types']),
                    st.capitalize() + (', mixed' if mixed == 'yes' and st != 'mixed' else ''), ' ' + reason.rstrip('.') + '.'))
                for s in (x for x in sources.split(';;') if x):
                    a, b, q = source(s)
                    f.write(' %s.' % ('[%s](%s): "%s"' % (b.split('/abs/')[-1] if 'arxiv' in b else 'web page', b, q)
                                      if b.startswith('http') else '%s: %s' % (a, q)))
                f.write('\n')
        f.write('\n## References\n\n')
        for k, r in REFS.items():
            f.write('- %s: %s\n' % (k, r))

    with open(path, encoding='utf-8') as f:
        db = {r['Object']: r for r in csv.DictReader(f)}
    groups = collections.defaultdict(list)
    for r in db.values():
        groups[r['Group'] or r['Object']].append(r)
    out = []
    norm = lambda s: ''.join(c for c in s.lower().replace('nebula', '') if c.isalnum())
    for o, name, strength, a, b, note in hand('names.txt', 6):
        r = db[o]
        twins = groups[r['Group'] or o]
        have = sorted({c.strip() for t in twins for c in t['Common'].split(',') if c.strip()})
        has = norm(name) in {norm(c) for c in have}
        if (strength == 'suspect') != has:
            sys.exit('names.txt: %s %s: %s' % (o, name, 'there already' if has else 'not there'))
        u = [URLS[s[0]] % s[2:] if s[:2] in ('W:', 'D:', 'C:', 'G:') else s for s in (a, b)]
        if strength == 'good' and not all(u):
            sys.exit('names.txt: a good name needs two sources: ' + o)
        out.append([', '.join(t['Object'] for t in twins), ', '.join(have), name,
                    {'suspect': 'suspect existing name'}.get(strength, strength), u[0], u[1], note])
    write('common-names.csv', ['Designations', 'Names_now', 'Name', 'Strength', 'Source_1', 'Source_2',
                               'Notes'], out)
    print('status', dict(counts))
    print('changes', len(changes), 'nebulae,', sum(len(c[2].split(', ')) for c in changes), 'rows',
          dict(collections.Counter('%s>%s' % (c[3], c[4]) for c in changes)))
    print('names', dict(collections.Counter(r[3] for r in out)))
    print('lookups', len(look))


def write(name, head, rows):
    with open(os.path.join(OUT, name), 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(head)
        w.writerows(rows)


if __name__ == '__main__':
    main()
