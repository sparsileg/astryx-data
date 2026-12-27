# Target database changelog

One entry per database deployed to Astryx, newest first. The version is
the number in the file name (`astryx-targets-<version>.csv`), the Unix time
of the build. Copy the totals and the added / removed / changed lists from
`target-lists/build/compare-report.txt`.

Changes to the build tools themselves are under "History of the format and
tools" in [Creating-Target-Database.md](Creating-Target-Database.md).

## 1798412126 (2026-12-27)

15,690 targets (0). Sources unchanged. Compared with 1798343549: added 0,
removed 0, changed 0.

- An imaging note for each of the 7 planets and 24 minor planets, which had
  none: 529 notes in all (astryx #547).
- `targets-meta.json` has the diameters of the planets and minor planets, for
  their angular size in Target Details (astryx #548; "v17" in
  [Creating-Target-Database.md](Creating-Target-Database.md)). MP 137108
  (1999 AN10) has none, as it hasn't been measured.

## 1798343549 (2026-12-26)

15,690 targets (+7). Sources unchanged. Compared with 1798264866: added 7,
removed 0, changed 0.

Seven asteroids worth imaging for themselves (`minor_planets.csv`):

- Flybys of the Earth: MP 4953 (1990 MU) in June 2027, MP 137108 (1999 AN10)
  in August 2027 and MP 35396 (1997 XF11) in October 2028. They have no
  name, so Common is the provisional designation.
- Bright in the main belt: MP 3 Juno, MP 6 Hebe and MP 15 Eunomia; and
  MP 16 Psyche, which NASA's Psyche spacecraft is to reach in 2029.

Mag is the brightest JPL Horizons gives from 2000 to 2050.

## 1798264866 (2026-12-26)

15,683 targets (0). Sources unchanged. Compared with 1798260612: added 0,
removed 0, changed 2.

NGC 2359 and its twin LBN 1041 give Thor's Helmet, the usual name, before
Duck Nebula, as Sh 2-298 already did.

## 1798260612 (2026-12-26)

15,683 targets (+2). Sources unchanged. Compared with 1798245086: added 5,
removed 3, changed 199 (astryx #533).

*Clusters with nebula* (`CL+NB`) are now two types: 90 targets are `CL+EN`,
with an emission nebula, and 22 `CL+RN`, with a reflection nebula: IC 348,
IC 446, IC 1985, IC 2167, NGC 1333, 1579, 1977 (the Running Man), 1981,
2071, 6250 and 7129, and their LBN, vdB and Sharpless twins ("Nebula types"
in [data-decisions.md](data-decisions.md); "v16" in
[Creating-Target-Database.md](Creating-Target-Database.md)). IC 1310,
NGC 1981 and NGC 6250 may be plain open clusters.

Records of one object that weren't linked now are, through Other, and take
its type, position and names. Most are Sharpless entries of an NGC or IC
object: the Lagoon, Trifid, Eagle, Swan, North America, California, Pacman,
Heart, Soul, Cocoon, Flaming Star, Crescent and Orion nebulae among them.

- *Corrected*: IC 2177 is Sh 2-292, not the whole Seagull (Sh 2-296), which
  is RCW 1 and LBN 1033; IC 2162 is Sh 2-255, not 2-256; the Rosette's
  cluster is no longer LBN 949; LBN 428 is Sh 2-126, not 2-129; LBN 543 is
  Sh 2-159, not 2-158; LBN 149 is the planetary NGC 6842; IC 63 is LBN 622,
  and LBN 623 is Sh 2-185.
- *Renamed*, so data saved under the old number is found: LBN 470 is
  LBN 473 (Sh 2-132), LBN 866 is LBN 867 (Sh 2-263), LBN 74 is LBN 73
  (Sh 2-55).
- *New*: LBN 139 (Sh 2-88) and LBN 622.

498 imaging notes, one more.

## 1798245086 (2026-12-26)

15,681 targets (0). Sources unchanged. Compared with 1798132078: added 0,
removed 0, changed 0 (astryx #530).

426 more imaging notes, now 497: nebulae, planetary nebulae, supernova
remnants, galaxies and star clusters. They are in their own file,
`astryx-target-notes-1798245086.json` ("v15" in
[Creating-Target-Database.md](Creating-Target-Database.md)).

## 1798132078 (2026-12-24)

15,681 targets (0). Sources unchanged. Compared with 1798130832: added 0,
removed 0, changed 0 (astryx #530).

The first imaging notes, on 71 objects, in `targets-meta.json` ("v14" in
[Creating-Target-Database.md](Creating-Target-Database.md)).

## 1798130832 (2026-12-24)

15,681 targets (−1). Sources unchanged. Compared with 1797702593: added 0,
removed 1, changed 277 (astryx #526).

Every nebula's type was checked against the specialist catalogues and
papers ("Nebula types" in [data-decisions.md](data-decisions.md)). 117
targets, 66 objects, have a new type:

- *Emission to reflection* (32): C 4 (NGC 7023, the Iris), C 68 (NGC 6729),
  IC 420, 423, 424, 426, 430, 447 (IC 2169), 448, 2087, 2144, 2631, 4591,
  4601, 4603, 4604, 4605, 4690 (NGC 6589), 4954, 4955 and 5134, LBN 472,
  770, 788, 814 and 879, NGC 1432 (Maia), 1435 (Merope), 2183 and 2185,
  Sh 2-222 and 2-238.
- *Emission to planetary* (16): Sh 2-6, 2-42, 2-52, 2-71, 2-78, 2-95, 2-116,
  2-123, 2-176, 2-188, 2-189, 2-200, 2-215, 2-216, 2-274 and 2-290.
- *Reflection to emission* (8): IC 2177 (Sh 2-296, the Seagull), NGC 3503,
  Sh 2-185 (vdB 5), Sh 2-249, vdB 88, 90, 93 and 94.
- *Planetary to emission* (3): Abell 35, Abell 77 and NGC 6813.
- *Emission to supernova remnant* (2): Sh 2-94 and 2-221.
- *Emission to galaxy* (2): Sh 2-191 (Maffei 1) and 2-197 (Maffei 2).
- *Others*: HDW 3, remnant to planetary; Sh 2-223, remnant to emission;
  IC 1318, star to emission.

Also:

- Eleven Sharpless regions became twins of the same object in another
  catalogue ("False cross-references" in data-decisions.md). Sh 2-249 and
  IC 444 are no longer one object.
- Common names added to about 85 nebulae, and wrong ones removed or moved:
  "Eagle" from IC 2177, "Sunflower" from the Helix, "Dragon" from M 8,
  "Crescent" from NGC 6445, "Cygnus Loop" from NGC 6960, "Apple Core" from
  M 76.
- IC 1318 has magnitude 14.9 (SAC's), not Gamma Cygni's 2.23.
- Removed: LBN 663, wrongly tied to Maffei 1 and otherwise below the LBN
  catalogue's cut.

## 1797702593 (2026-12-19)

15,682 targets (+0). Sources unchanged. Compared with 1797558320: added 0,
removed 0, changed 2 (astryx #511).

- Sh 2-173 and its twin LBN 593 have the common name Phantom of the Opera
  Nebula.

## 1797558320 (2026-12-18)

15,682 targets (+270). New source: the HASH PN database
(`original/hash_pn.csv`). Compared with 1797557615: added 270, removed 0,
changed 246 (astryx #492).

- A new catalogue, PNe: the 270 True and Likely planetary nebulae in HASH
  at Dec −30° or north, 1′ or larger, that the database didn't have
  ("PNe" in [data-decisions.md](data-decisions.md)). Each has HASH's
  position and size and its PN G name; names another catalogue's prefix
  would claim have `PN` in front (`PN M 1-41`, `PN Ou 7`).
- 209 planetaries already in the database (244 records, with their
  twins) gained their PN G name in Other; Abell 33's `PNG 238.0+34.8` is now written `PN G238.0+34.8`.
  HDW 3 also has HaWe 4, HASH's name for it.
- Sh 2-80 and its twin LBN 127 have M 1-67 in Other.

## 1797557615 (2026-12-18)

15,412 targets (+18). Sources unchanged. Compared with 1797554955: added 18,
removed 0, changed 6 (astryx #492).

- Nine large northern open clusters, in Extra ("Large open clusters" in
  [data-decisions.md](data-decisions.md)): Cr 69 (Lambda Orionis Cluster),
  Cr 70 (Orion's Belt), Cr 350, Cr 399 (Brocchi's Cluster, the
  Coathanger), Cr 464, Mel 20 (Alpha Persei Cluster), Mel 111 (Coma Star
  Cluster), Stock 2 (Muscleman Cluster) and Stock 23 (Pazmino's Cluster).
- Nine northern Hickson Compact Groups, in Extra, type GALCL: HCG 7, 10,
  16, 44, 57 (Copeland's Septet), 61 (The Box), 68, 79 (Seyfert's Sextet)
  and 92 (Stephan's Quintet). NGC 3745, NGC 6027 and NGC 7317, members of
  the named groups, no longer carry the group's name.
- C 41 (the Hyades) has Mel 25 in Other; IC 1396 and its twin Sh 2-131
  have Tr 37 and Cr 439.

## 1797554955 (2026-12-17)

15,394 targets (+0). Sources unchanged. Compared with 1797487321: added 0,
removed 0, changed 1.

- NGC 864, a galaxy in Cetus, no longer carries the Double Cluster's common
  names ("Double Cluster, Perseus Double Cluster, C 14, h Persei"): its row
  in `misc_addendum.csv` was a mistyped copy of NGC 869's and is removed.

## 1797487321 (2026-12-17)

15,394 targets (+0). Sources unchanged. Compared with 1797486360: added 0,
removed 0, changed 39.

- Twins keep their own sizes ("Twin sizes" in
  [data-decisions.md](data-decisions.md)): 36 targets (18 Sharpless, 9 LBN,
  6 SNR, IC 3115, Abell 33, B 347) take back the size their own catalogue
  gives, among them Sh 2-162 40′ (was NGC 7635's 15′ × 8′), Sh 2-236 55′,
  Sh 2-131 170′, Sh 2-86 40′ and SNR G184.6-05.8 7′ × 5′. IC 2118,
  LBN 959 and vdB 36 keep 180′ × 60′, written `180` in place of `180.0`.
  Messier, Caldwell and vdB still take a better-ranked twin's size.

## 1797486360 (2026-12-17)

15,394 targets (+4). Sources unchanged. Compared with 1797483829: added 4,
removed 0, changed 0.

- NGC 5447, NGC 5450, NGC 5453 and NGC 5458, H II regions in M 101, added
  with sizes measured from Hodge et al. 1990 (1.3′, 1.3′, 1.0′, 1.3′);
  NGC 5450 is a twin of NGC 5447. Why: "H II regions in M 101" in
  [data-decisions.md](data-decisions.md). NGC 2404 and four stars
  catalogued as nebulae (IC 3310, NGC 4322, NGC 4327, NGC 6199) are listed
  there as left out.

## 1797483829 (2026-12-17)

15,390 targets (+0). Sources unchanged. Compared with 1797055062: added 0,
removed 0, changed 4.

- Sh 2-162 is the Bubble Nebula, a twin of NGC 7635: it joins the
  NGC 7635 group, takes the group's position, magnitude and size
  (15' x 8' in place of Sharpless's 40'), and its name is added to the
  Other of NGC 7635, LBN 549 and C 11.

## 1797055062 (2026-12-12)

15,390 targets (+1,157). Sources: OpenNGC v20231203, SAC 8.1, vdB, Green's
SNR catalogue, Lynds' Catalogue of Dark Nebulae (VizieR VII/7A, new) and
of Bright Nebulae (VizieR VII/9, new), SIMBAD names and LBN positions.
Compared with 1796794040: added 1,157, removed 0, changed 352. Why each
change: "LDN" and "LBN" in [data-decisions.md](data-decisions.md).

- LDN 127 → 659 targets (astryx #487): 523 clouds added by the opacity
  and size cut or by name (Toast Nebula LDN 1221, Shark Nebula LDN 1235,
  Wolf's Cave LDN 1217, IC 1396 North LDN 1121, Rho Ophiuchi Cloud
  LDN 1688, ...), and nine LDN names added to the Barnard targets they
  are twins of (B 13, 18, 20, 21, 23, 24, 25, 39, 225). Snake Nebula on
  B 72, Parrot's Head Nebula on B 87, Kutner's Cloud on B 18, Gulf of
  Mexico on LDN 935, Wolf's Cave on vdB 152.
- LBN is a new kept catalogue, 623 targets (astryx #489): 286 nebulae
  added by the brightness and size cut or by name (Gecko Nebula LBN 437,
  Baby Eagle Nebula LBN 777), 243 LBN names added to the targets they are
  twins of, and twin records for the 95 LBN names SAC and OpenNGC already
  gave.
- IC 1396A (Elephant's Trunk Nebula, LBN 452) and IC 1396B (LBN 451) are
  new IC targets; IC 1396 and Sh 2-131 no longer carry the name.
- No existing target's type, position or size changed.

## 1796794040 (2026-12-09)

14,233 targets (+0). Sources: OpenNGC v20231203, SAC 8.1.

- M 35 named Shoe Buckle Cluster (`messier_addendum.csv`). NGC 2168, the
  same cluster, takes the name too (cross-fill).

## 1796614669 (2026-12-06)

14,233 targets (+0), format 3 (needs Astryx 1.116.0). Same sources as
1796608109, compared with it: added 0, removed 0, changed 2,399.

- New column `Group`: 2,395 targets in 1,161 groups of twins (the same
  object under several names) carry the name of the group's member that
  ranks first in `Fill_rank`; the app shows a group as one object
  (astryx #477).
- The scrubber creates records from `Other` only for catalogues in
  `manual/catalogues.csv` that are kept. Without a record for the shared
  `MCG - 1-13- 45` and `UGC 8420`, NGC 1741A / NGC 1741B and NGC 5144A /
  NGC 5144B (two pairs of galaxies, not twins) no longer list each other,
  and the app shows all four.
- `targets-meta.json` renames: SNR G179.+02.6 is SNR G179.0+02.6.

## 1796608109 (2026-12-06)

14,233 targets (+99). Sources: OpenNGC v20231203, SAC 8.1, vdB (VizieR
VII/21), Green's SNR catalogue 2024 October (VizieR VII/297, new).
Compared with 1796534818. Built with `--force`: Exotic shrinking (4 → 2)
fails the catalogue check on purpose. Why each change: "SNR", "Wolf-Rayet
ring nebulae" and "Supernova remnants typed as such" in
[data-decisions.md](data-decisions.md).

- New catalogue SNR: 96 supernova remnants from Green's catalogue, those
  seen optically (`manual/snr_optical.csv`, `process_raw_green.py`), named
  `SNR G206.9+02.3`. Type SNREM: 22 → 120 targets.
  - Linked to the same object already in the database: the Crab (M 1,
    NGC 1952, Sh 2-244), IC 443 / Sh 2-248, the Cygnus Loop (Sh 2-103),
    Simeis 147 (Sh 2-240), CTB 1 (Abell 85), RCW 103.
  - The two SNRs in Exotic moved to SNR; SNR G179.+02.6 is now
    SNR G179.0+02.6 (removed under its old name), SNR G181.1+09.5 takes
    Green's position and size.
  - M 1's size is 7′ × 5′ (was 8′ × 4′): `--fill` takes an empty field
    from the last twin.
- Wolf-Rayet nebulae: 5 rings added as Extra (WR 8, WR 16, WR 102, WR 128,
  WR 134); 9 nebulae take their star's WR number in Other (NGC 2359,
  NGC 3199, NGC 6888 and C 27, RCW 58, RCW 104, Sh 2-80, Sh 2-132,
  Sh 2-157, Sh 2-308).
- Types: NGC 2736 / RCW 37 (Pencil Nebula), Sh 2-103, Sh 2-244 and
  Sh 2-248 are supernova remnants (were bright nebulae); NGC 6334 (Cat's
  Paw) is a bright nebula (was a supernova remnant).
- Sh 2-240's `Other` had "SNG G180.0-01.7"; now SNR G180.0-01.7.

## 1796534818 (2026-12-06)

14,134 targets (−33). Sources unchanged. Compared with 1796533372. Built
with `--force`: Arp, Extra and LDN shrinking fails the catalogue check on
purpose. Why each change: "False cross-references" in
[data-decisions.md](data-decisions.md).

- False cross-references removed. A wrong name in `Other` made the app
  show two different objects as one target and copied one's values onto
  the other. Shared targets drop from 2,625 to 2,386; linked pairs farther
  apart than half the larger size from 124 to 1 (NGC 5504A, 1′ from
  NGC 5504).
  - SAC (`check_sac_links.py`, new): 208 names dropped, M/NGC/IC names
    OpenNGC calls another object, and UGC, OCL, LDN, Arp and other names
    shared by different objects.
  - OpenNGC (`overrides.csv`): NGC 755, NGC 6851, NGC 7368, NGC 7418.
  - Manual lists: M 24 is IC 4715, not NGC 6603, and takes its position
    and type (`Stars`); Sh 2-185 and vdB 5 no longer join IC 59 and IC 63;
    Sh 2-37 is IC 1284 only; NGC 1893 no longer is Sh 2-236 / IC 410;
    vdB 22 is NGC 1435 only, not IC 349; B 76 is not LDN 93 (B 86 is).
- 33 removed: 23 stars and "nothing here" NGC/IC records that had a
  galaxy's or nebula's values through a wrong link (IC 1126, IC 4681,
  NGC 764, NGC 1855, ...), and 10 records made only from a shared name:
  LDN 1450, 1470, 1472, 1583, 509, 534, 906, Arp 331 and RCW 60.
- 319 changed, most by losing a wrong name from `Other`; those that took a
  wrong twin's values now have the right ones (IC 117 has NGC 560's size
  and magnitude, not NGC 558's; NGC 1893 6′, not 55′; NGC 6603 4.2′, not
  60′).
  11,584 targets have a position angle (was 11,626).
- IC 349's size override is gone: without the vdB 22 link it keeps
  25.7′ × 25.7′ by itself.

## 1796533372 (2026-12-06)

14,167 targets (+129). Sources: OpenNGC v20231203, SAC 8.1, and from VizieR
the vdB catalogue (VII/21), Magakian 2003 (J/A+A/399/141) and the
constellation boundaries (VI/42). Compared with 1796524730, the last
database deployed. Built with `--force`: Extra shrinking 38% fails the
catalogue check on purpose.

- New catalogue vdB: van den Bergh's 158 reflection nebulae
  (`process_raw_vdb.py`), 157 kept (vdB 76 has no size; it lies in
  IC 2169). Its 29 records in Extra move to vdB, now typed reflection
  nebulae with the catalogue's positions and sizes; 129 are new. NGC/IC,
  Ced and DG numbers from Magakian in `Other`; 36 have an NGC/IC twin and
  take its values and names. Extra drops from 73 to 45. Why each choice:
  "vdB" in [data-decisions.md](data-decisions.md).
- NGC/IC records gain their vdB number (and Ced, DG) in `Other`: 81 changed.
- SAC errors fixed (`overrides.csv`): vdB 20 no longer linked to IC 349,
  vdB 126 no longer to Ced 16, NGC 2149's "VdB 66" is vdB 66, and the
  stars' magnitudes on vdB 20 and 23 are blanked. IC 349 is 25.7′ × 25.7′
  (it was 60′ × 25.7′, SAC's vdB 20 size mixed in); IC 2118, IC 420 and
  NGC 7129 keep their sizes through overrides.
- New last column `Pos_angle`: the position angle of the major axis, from
  OpenNGC's `PosAng` (astryx #468). 11,626 targets have one, Messier and
  Caldwell from their NGC/IC twin. NGC 2736 with RCW 37 (20°) takes SAC's
  angle through `overrides.csv`. IC 443 has none: it is a round shell, and
  SAC's 170°, tried in a test build, didn't fit it (astryx #467).
- 3,684 galaxies without a magnitude take OpenNGC's B magnitude converted
  to V (B − 0.76; `fill_bmag.py`): 3,611 from their own B-Mag, the rest
  their twins'. Astryx's Limiting Mag filter kept them at every limit.
  NGC 3058 NED02, IC 573 and NGC 3058 NED 02 change from 15.0 (NGC 3058's,
  the pair) to 13.8, their own. No other magnitude changed. 1,304 targets
  have none, mostly nebulae (151 of them vdB).
- `format` 2: needs Astryx 1.113.0 or later, which stores the angle on
  desktop (astryx #467). Older apps keep the database they have.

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
