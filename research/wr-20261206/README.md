# Wolf-Rayet ring nebulae, December 2026

Which nebulae blown by Wolf-Rayet stars are worth having as targets. Used by
hand, not by the build: the results are rows in `target-lists/manual/`
(see "Wolf-Rayet ring nebulae" in `docs/data-decisions.md`).

- `raw/`: the downloads, with where and when in `raw/SOURCES.txt`.

## Already in the database: the star's WR number added to Other

From van der Hucht's table 14 (ring-nebula column), matched to the database:

| Nebula | Star | File |
|---|---|---|
| Sh 2-308 | WR 6 | sharpless.csv |
| NGC 2359 | WR 7 | misc_addendum.csv |
| NGC 3199 | WR 18 | misc_addendum.csv |
| RCW 58 | WR 40 | misc_addendum.csv |
| RCW 104 | WR 75 | misc_addendum.csv |
| Sh 2-80 (M1-67) | WR 124 | sharpless.csv |
| NGC 6888 | WR 136 | misc_addendum.csv |
| Sh 2-132 | WR 152, WR 153 | sharpless.csv |
| Sh 2-157 | WR 157 | sharpless.csv |

M1-67 isn't put in Other: the scrubber would read it as `M 1-67`.

## Added as Extra rows (misc_addendum.csv)

Named after the star, type BRTNB, at the star's J2000 position from Toalá
et al. (2015), size a circle for the ring:

| Row | Position (J2000) | Size | Derivation |
|---|---|---|---|
| WR 8 | 07 44 58.22 −31 54 29.6 | 3.8′ | Stock & Barlow: radius 1.9′ |
| WR 16 | 09 54 52.91 −57 43 38.3 | 7.4′ | Stock & Barlow: radius 3.7′ |
| WR 102 | 17 45 47.00 −26 10 29.0 | 6.2′ | Stock & Barlow: radius 3.1′ (G2.4+1.4) |
| WR 128 | 19 48 32.20 +18 12 03.7 | 10.7′ | Gruendl et al.: radius 6.2 pc at 4.0 kpc |
| WR 134 | 20 10 14.20 +36 10 35.1 | 21.6′ | Gruendl et al.: radius 6.6 pc at 2.1 kpc |

Size from pc: twice r / D × 3438′ (r the radius, D the distance).
Const from the position, as `process_raw_green.py` works it out.

## Left out

RCW 78 (WR 55): no published size found. RCW 118, RCW 130 and RCW 167 are
not in the database either and weren't looked into.
