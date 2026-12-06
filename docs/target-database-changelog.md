# Target database changelog

One entry per database deployed to Astryx, newest first. The version is
the number in the file name (`astryx-targets-<version>.csv`), the Unix time
of the build. Copy the totals and the added / removed / changed lists from
`target-lists/build/compare-report.txt`.

Changes to the build tools themselves are under "History of the format and
tools" in [Creating-Target-Database.md](Creating-Target-Database.md).

## 1796524730 (2026-12-06)

14,038 targets (+0). Sources: OpenNGC v20231203, SAC 8.1.

- IC 447 named Dreyer's Nebula (`ic_addendum.csv`). IC 2169, which OpenNGC
  lists as the same nebula, takes the name too (cross-fill).

## 1796319229 (2026-12-03)

14,038 targets (+11). Sources: OpenNGC v20231203, SAC 8.1. Built with
`--force`: the new type `PLNET` fails the "new type" check on purpose.

- Added the major planets Mercury, Venus, Mars, Jupiter, Saturn, Uranus and
  Neptune, catalogue Planet, new type `PLNET` (Planet), RA/Dec 0
  (`planets.csv`, astryx #464). Needs an app that knows `PLNET` (has it in
  `NO_FIXED_POSITION_TYPES`); an older app would plan them at RA 0h, Dec 0°.
- Added the dwarf planets MP 134340 Pluto, MP 136108 Haumea, MP 136199 Eris
  and MP 136472 Makemake, nominal size 0.1' (`minor_planets.csv`, astryx #464).

## 1795404695 (2026-11-22)

14,027 targets (+17). Sources: OpenNGC v20231203, SAC 8.1. First build
with the extended `targets-meta.json` (catalogue counts, source versions).

Objects that were in the manual lists but removed by the scrubber:

- Added M 40 (Winnecke 4), size 0.8' (`messier_addendum.csv`). Messier is
  complete (110).
- Added the 13 minor planets, MP 1 Ceres to MP 99942 Apophis, nominal size
  0.1' (`minor_planets.csv`). New type `MPLAN` (Minor planet). RA/Dec are 0.
- Added 4U 1956+35 (Cygnus X-1) and APM 08279+5255, nominal size 0.1'
  (`exotic.csv`). New type `QUASR`.
- Added IC 4606 (Antares Nebula) as a reflection nebula at Antares,
  30' x 30' (`overrides.csv`).

M 102 is now NGC 5866 (Spindle Galaxy) instead of a copy of M 101:

- M 102: moved to NGC 5866's position (DRA), names Spindle Galaxy / NGC 5866.
- M 101, NGC 5457, NGC 5866: the mixed-in M 101 / M 102 names removed.

## 1795403520 (2026-11-22)

14,010 targets (+1). Sources: OpenNGC v20231203, SAC 8.1.

- Added WPS 46 (Vulcan Nebula), catalogue Extra (`misc_addendum.csv`).
- No other changes. First database built with `build.sh` (tools v6).

## 1783038311 (2026-07-02)

14,009 targets (+1). Sources: OpenNGC v20231203, SAC 8.1.

- Added SNR G179.+02.6, catalogue Exotic (`exotic.csv`).
- New common names (`ic_addendum.csv`, `misc_addendum.csv`), which the
  scrubber also copied to cross-referenced objects:
  - Hidden Galaxy: IC 342, C 5
  - Seahorse Nebula: B 150, LDN 1082
  - Caroline's Rose: NGC 7789
  - Question Mark Nebula: NGC 7822, Sh 2-171

## 1772949001 (2026-03-08)

14,008 targets. The first version recorded in the astryx repo; changes
before it were not logged.
