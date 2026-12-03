# Data decisions

Why particular objects or catalogues are handled the way they are, and what
is left out on purpose. Read this before changing an override, a manual
list or a scrubber option. How the build works is in
[Creating-Target-Database.md](Creating-Target-Database.md).

## Sources and precedence

OpenNGC is the baseline: it is more current than SAC. SAC and the manual
lists only fill gaps (see the merge rules). As a result some SAC type codes
never reach the database, because OpenNGC classified the object
differently. Values that must replace OpenNGC's go in
`target-lists/manual/overrides.csv`, never in the files in `original/`,
which stay identical to the published downloads so a newer release can be
dropped in.

## Overrides in use

These were originally hand edits to the OpenNGC files. In November 2026 the
files were restored to the published v20231203 release and the edits
became rows in `overrides.csv`, with identical results.

**M 73 (NGC 6994): type set to open cluster.** M 73 is a small group of
stars, typed as an asterism on the Messier side. OpenNGC types NGC 6994 as
`Other`. Because
NGC ranks above Messier in `--prefer`, `--fill` copied `OTHER` onto M 73,
and `--rm-unknown` then deleted M 73, leaving the Messier catalogue
incomplete. The override types NGC 6994 as `OPNCL`.

**M 102 is NGC 5866.** The identification is disputed. OpenNGC's addendum
lists M 102 as a duplicate of M 101, following NED; most observing guides
and planetarium programs take it to be NGC 5866, the Spindle Galaxy, and
Astryx does too. OpenNGC's M 102 record is deleted and M 102 comes from
`messier_addendum.csv`, cross-referenced to NGC 5866. (Before November 2026
M 102 sat at M 101's position and the two objects' names were mixed
together.)

**IC 4606 is the Antares Nebula.** OpenNGC types it `Other` at the nominal
IC position, about 35' from Antares, where there is nothing. The overrides
make it a reflection nebula centred on Antares, 30' across (approximate).

**Collinder 399 renamed.** OpenNGC names Brocchi's Cluster (the Coathanger)
`Cl399`; it is renamed to `Cr 399`, catalogue `Cr`, the prefix the converter
uses for Collinder objects.

## Catalogues

**Kept:** Messier, Caldwell, NGC, IC, Sharpless, Barnard, LDN, Abell, Arp,
Exotic, Minor Planet, Planet and Extra. Everything else (UGC, PGC, ESO, MWSC, ...)
is used only to cross-fill data and then dropped by `--keep`.

**Extra.** A virtual catalogue for small catalogues that would clutter the
catalogue filter: Pal, RCW and vdB are folded into it by `--to-extra`, and
one-off objects such as Ou 4 (Squid Nebula) and WPS 46 (Vulcan Nebula) are
entered directly as `Extra` in `misc_addendum.csv`.

**Stars.** Single stars, double stars and asterisms (types 1STAR, 2STAR,
ASTER) are given type `Stars` by `--to-stars`, with Common names "Single
Star", "Double Star" or "Asterism". This replaced an earlier
`--no-sparse-stars` option that deleted them, which couldn't be used
because M 40 is a double star.

**Exotic.** Quasars, black holes and similar objects, from
`manual/exotic.csv`.

**Minor Planet.** Thirteen asteroids in `manual/minor_planets.csv`, added
mainly so Ceres could be logged. Object names are `MP <number>`. Their
positions change, so RA and Dec are 0 (see "Point sources and nominal
sizes" below). The dwarf planets bright enough to image, down to Eris
(mag 18.7), were added with them (astryx #464): MP 134340 Pluto, MP 136108
Haumea, MP 136199 Eris and MP 136472 Makemake. Ceres was already in. The
app works out their positions from Minor Planet Center orbits, as for the
other minor planets.

**Planet.** The seven major planets, Mercury to Neptune, in
`manual/planets.csv` (astryx #464), type `PLNET`. The Object is the
planet's name, with no Common name. RA and Dec are 0 and Const is empty:
the app works out their positions from JPL's approximate planetary
elements. Mag is the planet at its brightest.

## Objects deliberately left out

The build lists these as "not in the database" warnings each time. They
are expected.

| Objects | Why |
|---|---|
| **NGC 1554** (Struve's Lost Nebula) | A nebula Struve reported next to T Tauri that has not been seen since. OpenNGC types it as a star with no size, so the scrubber removes it. The real nebula there is NGC 1555 (Hind's Variable Nebula), which is in the database. |
| **NGC 7088** (Baxendell's Nebula) | Baxendell's "unphotographable" nebula near M 2; OpenNGC types it `Other` ("nothing at this position"), so `--rm-unknown` removes it. There is nothing to image. |

## Point sources and nominal sizes

The scrubber removes anything without a size, so objects that have no
meaningful size get a nominal one:

- **M 40** (Winnecke 4, a double star): 0.8', the pair's separation.
- **Minor planets** and the point-like **Exotic** objects (Cygnus X-1,
  APM 08279+5255): 0.1'.
- **Planets:** the largest apparent diameter, rounded up to 0.1'
  (Saturn's with its rings; Uranus and Neptune 0.1').

Minor planets and planets move, so their RA and Dec are 0 and Const is
empty. The app treats their types (`MPLAN`, `PLNET`) as having no fixed
position (`APP_CONFIG.NO_FIXED_POSITION_TYPES`) and never uses that 0, 0.

## History of fixes

- M 40 and M 73 were found missing from Messier early on. M 73 was fixed
  as above. M 40 was the reason for `--to-stars`, but `--rm-no-size` then
  removed it because it had no size; it was given one in November 2026,
  along with the minor planets, the Exotic point sources and IC 4606,
  which had been dropped the same way.
