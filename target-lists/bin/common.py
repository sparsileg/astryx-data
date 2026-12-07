"""
Code the source converters share (astryx #477): the 12-field layout the
merge reads, VizieR TSV reading, number formatting, and the constellation
of a position from Roman's boundaries (VizieR VI/42).

Uses only the Python standard library.
"""

import math

FIELDS = ['Object', 'Catalogue', 'Type', 'RA', 'Dec', 'Const', 'Mag', 'Subr',
          'Size_max', 'Size_min', 'Common', 'Other']
JD_J2000 = 2451545.0
JD_B1875 = 2405889.258550475


def read_vizier_tsv(path):
    """Rows of a VizieR TSV: '#' comments, a header, a units row and a dashes row."""
    with open(path, encoding='utf-8') as f:
        body = [line.rstrip('\n') for line in f if not line.startswith('#') and line.strip()]
    header = body[0].split('\t')
    return [dict(zip(header, (c.strip() for c in line.split('\t')))) for line in body[3:]]


def fmt(x, places):
    """x to at most `places` decimals, without trailing zeros or a minus zero."""
    s = f'{x:.{places}f}'.rstrip('0').rstrip('.')
    return '0' if s == '-0' else s


# --- Constellation from position --------------------------------------------

def precess_j2000_to_b1875(ra_deg, dec_deg):
    """IAU 1976 precession, J2000 to B1875, degrees in and out."""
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
    """(RA low h, RA up h, Dec low deg, constellation), in the file's search order."""
    return [(float(r['RA_low']), float(r['RA_up']), float(r['DE_low']), r['const'].upper())
            for r in read_vizier_tsv(path)]


def constellation(bounds, ra_deg, dec_deg):
    """The constellation a J2000 position (degrees) lies in, upper case."""
    ra, dec = precess_j2000_to_b1875(ra_deg, dec_deg)
    ra /= 15
    for low, up, dec_low, const in bounds:
        if dec_low <= dec and low <= ra < up:
            return const
    return ''
