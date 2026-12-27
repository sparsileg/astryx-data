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

## Nebula types

OpenNGC and SAC type many nebulae by eye, or not at all, and the converters
call an unspecified nebula `BRTNB` (emission). In December 2026 every nebula
was checked against the specialist catalogues and, where they disagreed,
against papers (astryx #526; the evidence is in
`research/nebula-types-20261224/`). The result is `manual/nebula_types.csv`:
one row per nebula, with its type and the source of it. `bin/nebula_types.py`
applies it after the merge, over whatever the sources say.

The order in which a type is decided:

1. A paper that studied the nebula, where the catalogues conflict.
2. Planetary nebula: HASH. Supernova remnant: Green's catalogue.
3. Reflection nebula: Magakian (2003) and van den Bergh (1966), with
   Cederblad's (1946) observed spectra.
4. Emission nebula: the WISE catalogue of H II regions (Anderson et al.
   2014), class K, a region with measured ionized gas.
5. Otherwise the type its source gives, which the build reports.

- *Mixed nebulae.* Many have both glowing gas and reflecting dust. The
  database has one type per target, so a mixed nebula takes the type of its
  main part, and its row says `mixed` and why.
- *No evidence.* 387 nebulae are in none of these, and keep their source's
  type. Each build lists them, and the disputed ones, in
  `build/nebula-types-report.txt`.
- *Checks.* The build stops when a listed nebula is missing or ends with
  another type, or when two designations of one nebula have different kinds.

Decisions worth knowing:

- IC 63 (LBN 622) is `BRTNB`: hydrogen lit by Gamma Cassiopeiae is its main
  part, though it also reflects the star's blue light.
- vdB 34 (IC 405, the Flaming Star) and vdB 85 stay `BRTNB`: van den Bergh
  lists them for their dust, but vdB 34 is an H II region in WISE and papers
  treat vdB 85 (NGC 2282) as one.
- Abell 35 (Sh 2-313) is `BRTNB`: HASH leaves it out, and its star ionizes
  the gas around it (arXiv 1210.7614). NGC 6813 is `BRTNB` too.
- Sh 2-52 is a planetary, Abell 65.
- Abell 11 is left as it was.
- *Clusters with nebula* (astryx #533). SAC and OpenNGC have one type for
  them, `CL+NB`. The database departs from SAC and has two, `CL+EN` for an
  emission nebula and `CL+RN` for a reflection nebula, because the kind
  decides the filter to image through. `CL+NB` is not in the database.
- NGC 1977, the Running Man, has both kinds and is `CL+RN`: the blue
  reflected light is what makes the figure. NGC 3324 has both and is `CL+EN`.
- NGC 2818A is `CL+EN`: the glowing gas in it is the planetary NGC 2818.
- IC 1310, NGC 6250 and NGC 1981 may be plain open clusters. They keep
  their nebula, as `CL+EN`, `CL+RN` and `CL+RN`, on weak evidence.

## Position angle

`Pos_angle` comes from OpenNGC only (its NGC file and addendum), about
11,500 objects; the scrubber's `--fill` copies it to Messier, Caldwell and
other cross-referenced records. SAC has a `PA` column too, but it isn't
used as a source (astryx #468). Tried in December 2026, it filled 164 gaps,
mostly galaxy groups (where the angle is a member galaxy's) and stars, and
through `--fill` changed 189 of OpenNGC's angles, 42 by more than 15°.
Where both give an angle (4,952 objects), 4,289 agree within 15° and 204
differ by more than 45°.

NGC 2736, the Pencil Nebula, takes SAC's angle (20°, which RCW 37 takes
too) through `overrides.csv`: a long thin filament, and the angle matches
the sky image. IC 443, the Jellyfish Nebula, was given SAC's 170° too, then
left without one: it is a round shell, and the 50′ × 40′ ellipse at 170°
didn't fit it in the Viewfinder (astryx #467). It is drawn as a circle.

## Magnitude

`Mag` is a V (visual) magnitude: OpenNGC's `V-Mag`, then SAC's `MAG` where
OpenNGC has none. That left 4,864 objects without one, 3,762 of them
galaxies, mostly faint NGC and IC galaxies that OpenNGC gives only a B
magnitude. Astryx's Limiting Mag filter keeps a target with no magnitude,
so those galaxies passed every limit, however tight.

Since December 2026 (`bin/fill_bmag.py`, run after the merge) a galaxy
still without a magnitude takes OpenNGC's `B-Mag` shifted onto the V scale:
Mag = B-Mag − 0.76, to 0.1 mag. 0.76 is the median B − V of the 3,328
OpenNGC galaxies with both magnitudes, worked out from the data on each
build (it is in `build/fill_bmag.log`); the middle half of them lie
between 0.53 and 0.96, so a converted value is good to about ±0.2 for most
galaxies, enough for a magnitude limit. Against the database's existing Mag (SAC's
included) the median difference is 0.77, so the two scales agree.

- A V magnitude always wins. The fill runs after the merge, so SAC's MAG
  fills first; and a galaxy is skipped when a twin has a V magnitude (an
  object named in its `Other`, or naming it), because the scrubber's
  `--fill` copies that across. SAC calls NGC 3667 "NGC 3667A", so its MAG
  lands on OpenNGC's NGC 3667A and comes back to NGC 3667 that way.
- Galaxies only. OpenNGC has B magnitudes for a few nebulae and clusters
  (19 bright and 10 reflection nebulae, 7 open clusters, 1 galaxy group),
  but their colours vary too much for one offset.
- 3,611 galaxies take a converted magnitude, 3,684 records with their
  twins. 78 galaxies still have none (no B-Mag either), and 1,180 objects
  in all, mostly bright and dark nebulae, which have no meaningful
  integrated magnitude (1,304 once vdB was added: see "vdB" below).
- One V magnitude changed: NGC 3058 NED02 (IC 573) had 15.0 through its
  link to NGC 3058, the galaxy pair, in SAC; it now has its own, 13.8.

## False cross-references

Every name in `Other` is treated as the same object: the scrubber copies
empty fields across and merges the `Other` lists, and the app shows linked
targets once (since 1796614669 through the `Group` column the scrubber
writes, astryx #477). So one wrong name joins two real objects, and the app
hides one of them behind the other. A name from a catalogue the build drops
(UGC, MCG) no longer joins two records that both list it: the scrubber
creates no record for it, so NGC 1741A and NGC 1741B, one MCG pair, are two
objects again. In 1796533372, 2,625 targets shared an object
with another entry; 124 linked pairs lay farther apart than half the larger
one's size. They came from three places.

**SAC's `OTHER` column** gives older identifications (SAC's NGC 558 is
IC 117, where OpenNGC has IC 117 = NGC 560), neighbours and components
(NGC 1516A in NGC 1516), and mistyped numbers shared by two unrelated
objects (UGC 10353 on NGC 6126 and NGC 6162, 228′ apart). Group names did
the same: Arp 331 on NGC 375, 382, 384 and 385; LDN 1472 on B 1 and B 2,
69′ apart. `check_sac_links.py` (build step 1) drops these, using OpenNGC
(Corwin's identifications) as the reference for M, NGC and IC, its `Dup`
records included and its `NonEx` records as no object:

- an M, NGC or IC name in a SAC record's `Other` that OpenNGC calls a
  different object;
- any other name two SAC records share when OpenNGC calls them different
  objects or, where OpenNGC doesn't know them (Barnard, say), they lie
  farther apart than half the larger one's size. It goes from all of them,
  because the build can't tell which is right.

In December 2026 that dropped 208 names. Records OpenNGC calls stars or
"nothing here" no longer borrow a galaxy's values through a wrong link, so
the scrubber removes them (IC 1126, IC 4681, NGC 1855, ...: 23 targets).
The LDN, Arp and RCW records the scrubber created only from such a shared
name go too: LDN 1450, 1470, 1472, 1583, 509, 534 and 906, Arp 331 and
RCW 60. None had data of its own; each was a copy of one of the objects
that named it. Since the LDN catalogue (below), Lynds' own data brings
some back: LDN 1583 as B 225's twin, LDN 1450, 1470, 1472, 509 and 906 as
clouds of their own with no Barnard link.

**OpenNGC's own NGC/IC columns**, in four cases, name an object far away.
Overrides at stage `openngc` correct them: NGC 755's `0764` (a double star
7° south; its duplicate is NGC 763), NGC 6851's `6861A` (29′ away), and
`1459` on NGC 7368 and NGC 7418 (IC 1459's group, not IC 1459).

**The manual lists** linked a region to the objects inside it:

- M 24 is IC 4715, the Small Sagittarius Star Cloud (OpenNGC), not
  NGC 6603, the small cluster inside it. `messier_addendum.csv` now says
  so, and the star cloud's names (Delle Caustiche, Milky Way Patch,
  Sagittarius Star Cloud) moved from NGC 6603 to IC 4715 in
  `misc_addendum.csv`. M 24 takes IC 4715's position and type (`Stars`,
  an asterism, as OpenNGC has it), and NGC 6603 its own 4.2′.
- Sh 2-185 listed IC 59 and IC 63, which merged the two nebulae. It and
  vdB 5 are now the 120′ region, named Gamma Cassiopeiae Nebula.
- Sh 2-37 listed IC 1283 and IC 1284; it is IC 1284 (same position, same
  size). OpenNGC notes that NGC 6589 "is not IC 1283", and IC 1283 now has
  its own position and size.
- NGC 1893, the cluster, listed Sh 2-236, which is IC 410, the nebula
  around it. NGC 1893 now has its own size (6′, not 55′).
- vdB 22 is NGC 1435, the Merope Nebula; IC 349, Barnard's Merope Nebula,
  is a separate small knot in it.
- B 76 was given LDN 93 in `no-size-nebulae.csv`; LDN 93 is B 86, the Ink
  Spot, 552′ away.

**Sharpless regions that are another object** (December 2026, astryx #526).
`sharpless.csv` now names the other designation, so the two are twins:
Sh 2-6 is NGC 6302, 2-52 Abell 65, 2-95 NGC 6842, 2-128 Abell 77,
2-136 vdB 141, 2-189 Abell 3, 2-221 SNR G160.9+02.6, 2-238 NGC 1555,
2-292 vdB 93, 2-293 vdB 88 and 2-295 vdB 90. Sh 2-52, 2-128 and 2-189 take
the Abell object's position and size.

- 27 more were missed then and linked afterwards: Sh 2-8 (NGC 6334), 2-11
  (NGC 6357), 2-25 (M 8), 2-30 (M 20), 2-44 (IC 4701), 2-45 (M 17), 2-49
  (M 16), 2-105 (NGC 6888), 2-117 (NGC 7000), 2-125 (IC 5146), 2-156
  (IC 1470), 2-158 (NGC 7538), 2-184 (NGC 281), 2-190 (IC 1805), 2-199
  (IC 1848), 2-206 (NGC 1491), 2-212 (NGC 1624), 2-220 (NGC 1499), 2-222
  (NGC 1579), 2-229 (IC 405), 2-237 (NGC 1931), 2-273 (NGC 2264), 2-281
  (M 42), 2-288 (IC 466), 2-298 (NGC 2359) and 2-311 (NGC 2467), and
  2-255 in place of 2-256 as IC 2162. Each identification is SIMBAD's,
  Anderson et al. 2014's (the WISE H II regions) or another published
  source's; lying close together isn't proof.
- One object has one type. Where the NGC, IC or Messier record is a cluster
  with nebula, its Sharpless twin is too.
- A region that takes in several targets is not linked to one of them:
  Sh 2-279 holds NGC 1973, 1975 and 1977.
- IC 2177 is Sh 2-292, the head of the Seagull (vdB 93, LBN 1027), not
  Sh 2-296, the whole of it (RCW 1, LBN 1033), as SAC has it.
- IC 4703 is the nebula of M 16, and NGC 7076 is Abell 75.
- SAC gives five nebulae the LBN number of another: IC 63 is LBN 622,
  Sh 2-55 LBN 73, 2-88 LBN 139, 2-132 LBN 473, 2-263 LBN 867, all by Lynds'
  own names (`overrides.csv`). LBN 428 is Sh 2-126, not 2-129; LBN 543 is
  Sh 2-159, not 2-158, whatever Lynds' name for it says: its position and
  size are 2-159's, and SIMBAD agrees. LBN 623 is Lynds' S 185.
- Sh 2-249 listed IC 444, a separate small reflection nebula inside it.
- Sh 2-191 is Maffei 1 and Sh 2-197 Maffei 2, both galaxies. Sh 2-191 named
  LBN 663, which is not the galaxy; without the link LBN 663 is below the
  LBN catalogue's cut and is no longer a target.

Left as they are: M 102 = NGC 5866 (see "Overrides in use"), and SAC
links OpenNGC can't check between objects that touch, such as NGC 5504A to
NGC 5504, 1′ apart (OpenNGC has no NGC 5504A).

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

**Supernova remnants typed as such** (December 2026). OpenNGC and SAC
call NGC 2736 (the Pencil Nebula, RCW 37), a shock front of the Vela
remnant, a bright nebula; overrides type it `SNREM`. OpenNGC types
NGC 6334 (the Cat's Paw Nebula), an H II region, `SNREM`; an override
makes it `BRTNB`, as SAC has it. In `sharpless.csv`, Sh 2-103 (the Cygnus
Loop), Sh 2-244 (the Crab) and Sh 2-248 (IC 443) are `SNREM`.

**IC 1318 is the nebula, not the star.** OpenNGC gives IC 1318 the names and
magnitude (2.23) of Gamma Cygni, the star in front of it. Overrides blank
them; Mag is now SAC's 14.9.

**Collinder 399 renamed.** OpenNGC names Brocchi's Cluster (the Coathanger)
`Cl399`; it is renamed to `Cr 399`, catalogue `Cr`, the prefix the converter
uses for Collinder objects.

## Catalogues

**Kept:** Messier, Caldwell, NGC, IC, Sharpless, Barnard, vdB, LDN, LBN,
Abell, Arp, Exotic, SNR, PNe, Minor Planet, Planet and Extra. Everything else (UGC, PGC, ESO, MWSC, ...)
is used only to cross-fill data and then dropped by `--keep`.

**Extra.** A virtual catalogue for small catalogues that would clutter the
catalogue filter: Pal and RCW are folded into it by `--to-extra`, and
one-off objects such as Ou 4 (Squid Nebula) and WPS 46 (Vulcan Nebula) are
entered directly as `Extra` in `misc_addendum.csv`.

**Wolf-Rayet ring nebulae** (December 2026). A nebula blown by a
Wolf-Rayet star that is already in the database has the star's WR number
in `Other` (van der Hucht's 7th catalogue, VizieR III/215, table 14): NGC
2359 (WR 7), NGC 3199 (WR 18), NGC 6888 (WR 136), RCW 58 (WR 40), RCW 104
(WR 75), Sh 2-80 (M1-67, WR 124), Sh 2-132 (WR 152, WR 153), Sh 2-157
(WR 157) and Sh 2-308 (WR 6). WR is not a kept catalogue, so the name
only makes the nebula findable by its star. Five rings that weren't in the
database are `Extra` rows named after the star, type `BRTNB`, at the star's
position (Toalá et al. 2015), with a circle for the ring: WR 134 (21.6′)
and WR 128 (10.7′) from Gruendl et al. (2000), twice the ring's radius
in pc at the star's distance; WR 16 (7.4′), WR 102 (6.2′, also G2.4+1.4) and WR 8
(3.8′) from Stock & Barlow (2010), twice their radius. Downloads and
working in `research/wr-20261206/`. RCW 78 (WR 55) was left out: no size
found.

**LDN** (December 2026, astryx #487). Lynds' Catalogue of Dark Nebulae
(1962, VizieR VII/7A, 1,787 clouds). Until then the database's 127 LDN
targets were whatever SAC happened to hold, mostly twins made from LDN
names in Barnard records' `Other`. `process_raw_ldn.py` adds what the
database doesn't have: it reads the earlier stages and the manual lists
(`bin/lynds.py`; build.sh finishes each stage before converting the next)
and writes `build/ldn-report.txt`, listing each cloud added, each pairing
made and each one turned down. The new clouds are the stage's CSV; the
names it adds to targets already in the database go to
`build/ldn-additions.csv`, which build.sh merges after the manual lists
(the merge takes only Size and Mag from a later file, so a row with only
`Other` must follow the file that gives its target a position).

- *The cut.* A cloud not already in the database by name is added if it
  is opacity 5–6 and 5′ or more, or opacity 4 and 10′ or more: 523 in
  database 1797055062. The clouds Barnard also catalogued, the dark
  nebulae people image, are the yardstick: 73% are opacity 4–6, their
  median size is 13.5′, and a dark opacity-5 cloud such as the Ink Spot
  (B 86, 5.7′) stands out where an opacity-4 one needs more area.
  Opacity 1–3, mostly wide faint dust lanes, is left out.
- *Named clouds* get in whatever their opacity or size: LDN 1217, Wolf's
  Cave, is opacity 3. The names are in `manual/ldn_names.csv`: SIMBAD's
  `NAME` identifiers where they are real names (most are designations
  such as `NAME [BM89] L1082C`), checked against the SIMBAD download, and
  names imagers use with no published source (Toast Nebula, Shark Nebula,
  Wolf's Cave). A name goes on the record the build reads it from: the
  new cloud, or the Barnard target that holds or gets the LDN name (Snake
  Nebula on B 72, Parrot's Head Nebula on B 87, Kutner's Cloud on B 18).
  Wolf's Cave is on vdB 152 too, in `misc_addendum.csv`: the reflection
  nebula of the same complex, not a twin of the cloud.
- *Size and position.* A circle with the cloud's area
  (2·√(Area/π) in arcminutes), no position angle; Lynds' position
  (B1950 to the nearest minute, precessed by VizieR). Type DRKNB, Mag
  empty, Const from the IAU boundaries as for vdB.
- *Barnard twins.* Lynds' Barnard column names the Barnard objects inside
  a cloud, not the same object (LDN 1472 lists B 1 and B 2). A cloud's LDN
  name goes in a Barnard target's `Other`, which makes the two twins, only
  when the cloud lists that one Barnard object, no other cloud lists it,
  the Barnard target has no LDN name yet, and the two sizes are within a
  factor of 3 (LDN 239 is 9′ against B 98's 0.3′: a cloud holding a
  knot). Nine pairs passed, among them B 18 = LDN 1529 and B 225 =
  LDN 1583. A one-to-one Barnard object the database lacks goes in the
  new cloud's `Other` (B 175 on LDN 1217); the scrubber makes no B record
  from it. A cloud that fails the test can still be added by the cut,
  with no link.
- *Clouds inside a larger dark nebula* (79, mostly in B 78, the Pipe
  Nebula) are distinct clouds and added like the rest.

**LBN** (December 2026, astryx #489). Lynds' Catalogue of Bright Nebulae
(1965, VizieR VII/9, 1,125 nebulae). Most overlap Sharpless and NGC/IC:
the nebulae people image are already targets, often under several names.
LBN became a kept catalogue (fill rank last, after Messier: Lynds' sizes
and positions are coarse, so a twin never takes them over a better
source), and so the build makes a twin record for each LBN name in a
target's `Other` (95 from SAC and OpenNGC). `process_raw_lbn.py` works
like the LDN converter (`bin/lynds.py`, `build/lbn-report.txt`,
`build/lbn-additions.csv`):

- *Pairings.* Lynds' other name (S n for Sharpless, NGC, IC, C n for
  Cederblad, DG) or, failing that, the nearest bright, reflection,
  planetary or supernova nebula, or cluster with nebula, whose extent
  holds the position says which target a nebula may be. Most are parts
  of a larger region, so the LBN name goes in the target's `Other` (and
  the build makes the twin) only for a one-to-one pairing: the target has
  no LBN name yet, no other nebula claims it, and the largest dimensions
  are within a factor of 3. Lynds' other name outranks lying inside: LBN
  67 is NGC 6611 although other nebulae lie inside it. 243 pairs passed.
- *Nebulae Lynds identifies with a target* that weren't paired are left
  out (36): Lynds says they are that target or part of it. LBN 60 is
  NGC 6618 (M 17) but 40′ against the cluster's 12.6′; LBN 534 names
  DG 191 (vdB 158, 3.4′) but is 90′ long.
- *The cut.* Every other nebula is added if it is brightness 1–4
  (1 is the brightest, 6 barely seen) and its largest dimension is 10′
  or more: 286 in database 1797055062. 54 lie outside every nebula the
  database has: the Orion outskirts (LBN 917, 906, 909), LBN 370, 377
  and 386 in Cygnus, and high-latitude cirrus nothing else covers
  (LBN 801 and 811 in Lynx, LBN 30 in Ophiuchus). 232 lie
  inside a larger region whose pairing failed, 86 of them in Sh 2-109
  (Cygnus X); like the LDN clouds inside larger clouds, they are
  distinct nebulae and added.
- *Named nebulae* get in whatever their brightness or size. SIMBAD's
  `NAME` identifiers for LBN objects all belong to nebulae the database
  has already. `manual/lbn_names.csv` holds names imagers use: Gecko
  Nebula (LBN 437), Baby Eagle or Vulture Head Nebula (LBN 777).
- *Size, position, type.* Lynds' two dimensions, no position angle.
  SIMBAD's position where it has the object (`simbad_lbn_positions.tsv`),
  otherwise Lynds' (B1950 to the nearest minute, precessed by VizieR);
  both are coarse, which the 10′ cut makes matter less. REFNB where
  SIMBAD calls it a reflection nebula, otherwise BRTNB; then
  `nebula_types.csv` decides ("Nebula types" above). Mag empty.
- *IC 1396A and IC 1396B* (LBN 452, 14′ × 2′, and LBN 451, 12′ × 4′,
  both brightness 2), the Elephant's Trunk and its neighbour, are IC
  targets in `ic_addendum.csv`, at Lynds' positions. The name Elephant's
  Trunk Nebula moved there from IC 1396, the whole region.
- *NGC 1554* (LBN 817) stays out: see "Objects deliberately left out"
  (Struve's Lost Nebula). LBN 817 is 7′, brightness 2 and unnamed in
  Lynds, below the cut.

**SNR** (December 2026). Green's catalogue of Galactic supernova remnants
(2024 October version, VizieR VII/297), kept to the 96 remnants listed in
`manual/snr_optical.csv`: the 95 whose entry in Green's detailed listing
(<https://www.mrao.cam.ac.uk/surveys/snrs/>) reports an optical detection
("possible" doesn't count), plus G181.1+09.5, which was in Exotic as an
imaging target. The other 214 are seen only in radio or X-rays.
`process_raw_green.py` converts them:

- *Names.* `SNR G206.9+02.3`, Green's designation, as SIMBAD writes it.
  The short form (G206.9+2.3) isn't put in `Other`: the scrubber would
  split it into `G 206.9+2.3`.
- *Position and size.* Green's: a point inside the remnant from radio
  maps, and its extent in arcminutes (a circle when Green gives one size).
  No position angle. Mag empty.
- *Other and Common.* Green's other names with a digit go to `Other`
  (W28, 3C 461), word names to `Common` (Cygnus Loop, Puppis A); a name in
  parentheses, a larger source the remnant is part of, is left out.
  `green` overrides tidy them: fuller common names (Kepler's Supernova
  Remnant, Vela Supernova Remnant, Monoceros Loop, Manatee Nebula for
  W50), the database's names of the same object (M 1, NGC 1952 and Sh
  2-244 for the Crab; IC 443 and Sh 2-248; Sh 2-103 for the Cygnus Loop;
  Sh 2-240 for Simeis 147; Abell 85 for CTB 1), and no RCW name that isn't
  already an RCW record (RCW 86, 89, 114): the scrubber would make it an
  Extra record, a second copy of the remnant. RCW 103 is in SAC and stays
  linked. SS433 (the star in W50) is left out of W50's names.
- *Twins.* A remnant that is also an NGC, IC, Messier or Sharpless object
  takes that record's position and other values through `--fill` (SNR is
  not in `--prefer`), but keeps its own size (see "Twin sizes"): SNR
  G184.6-05.8 is Green's 7′ × 5′, NGC 1952 (the Crab) OpenNGC's 8′ × 4′.
  M 1, whose own size is empty, takes the last twin's (Green's 7′ × 5′;
  see "Sizes it would have changed" under vdB). Pieces of a larger remnant (the Veil NGCs, NGC 2736)
  are not linked to it.
- The two remnants that were in Exotic (SNR G179.+02.6 and SNR
  G181.1+09.5) are now SNR records; G179.+02.6 is SNR G179.0+02.6.

**vdB.** Van den Bergh's Catalogue of Reflection Nebulae (1966, 158
nebulae around stars north of −33°) is a catalogue of its own since
database 1796533372. Until then SAC's 29 vdB objects were folded into
Extra, typed emission nebulae, and the rest were missing. Why each choice:

- *Source.* VizieR VII/21 (the 2022 corrected version), downloaded as TSV
  because the catalogue itself gives only galactic coordinates to 0.1°;
  VizieR adds the J2000 position of the illuminating star, which is used
  as the nebula's. For a type II nebula, beside its star, the position is
  off-centre by up to the radius.
- *Size.* The catalogue gives the largest radius seen on the blue and the
  red Sky Survey prints; the size is a circle twice the larger one, with no
  position angle. vdB 76 has neither radius and is dropped by
  `--rm-no-size`; it lies within IC 2169, which is in the database.
- *Type* REFNB for all, unless `nebula_types.csv` says otherwise. A vdB that is also an NGC/IC object takes that
  record's position, type, size and names through `--fill`, as Messier and
  Caldwell do (NGC and IC rank above vdB in `--prefer`); the app then shows
  it once, under NGC or IC.
- *Other.* NGC/IC, Ced and DG numbers from Magakian's merged catalogue of
  reflection nebulae (2003, VizieR J/A+A/399/141). Lettered parts (Ced 4a)
  are left out, and so is a name Magakian gives to more than one vdB: DG 20
  covers the whole Pleiades nebulosity, vdB 20 to 23, and in `Other` it
  made the scrubber merge them into one object. Uncertain NGC/IC
  identifications ("N2195(?)") are left out too.
- *Common names* only through twins. SIMBAD's "VDB n" identifiers are the
  illuminating stars, not the nebulae, so SIMBAD names were matched by
  position and rejected: it calls vdB 152 the Cave Nebula, a name the
  database gives to Sh 2-155 (C 9).
- *Mag* empty, as for other nebulae: the catalogue's magnitude is the
  star's. SAC's 11.6 for vdB 20 and 11.9 for vdB 23 (Electra and Alcyone
  are 3.7 and 2.9) are blanked in `overrides.csv`.
- *Constellation* from the position: precessed to B1875 (IAU 1976) and
  looked up in the IAU boundaries (Roman 1987, VizieR VI/42). The lookup
  agrees with OpenNGC's and SAC's `Const` for 14,009 of 14,014 database
  targets.
- *SAC's errors,* fixed in `overrides.csv`: SAC links vdB 20 to IC 349
  (which is vdB 22) and vdB 126 to Ced 16 (which is vdB 17), and writes
  NGC 2149's twin "VdB 66".
- *Sizes it would have changed.* `--fill` takes an empty field from the last
  twin listed in `Other`, whatever `--prefer` says, and fills an empty
  `Size_min` from a twin even when `Size_max` is known, after which the two
  are swapped if min > max. With the vdB links that gave IC 2118 (the
  Witch Head) vdB 36's 820′ circle around Rigel in place of NGC 1909's
  180′ × 60′, and IC 420 and NGC 7129 a vdB circle as their major axis
  (IC 349 too, until it lost its false link to vdB 22). Overrides give
  those three their own sizes. Changing the scrubber rule was tried in
  December 2026 and rejected: it changed about 150 targets, shrinking about
  45 open clusters from SAC's visual sizes to OpenNGC's single axis, and
  the larger visual sizes are kept on purpose.
- *vdB 5 and vdB 22.* Magakian gives each two NGC/IC objects. vdB 5 (with
  Sh 2-185, the region around Gamma Cas) lists IC 59 and IC 63; vdB 22
  lists NGC 1435 and IC 349. Overrides make vdB 5 a twin of Sh 2-185 and
  vdB 22 of NGC 1435 only (see "False cross-references").

Ced (Cederblad 1946) was looked at at the same time and left out: 75 of
its 330 objects have no size anywhere. LBN was left out too, then added
in part (see "LBN"). The trial's downloads, converter and reports are
parked in `research/ced-lbn-20261206/`.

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
Seven more were added on 2026-12-26 as imaging targets in their own right:
MP 3 Juno, MP 6 Hebe, MP 15 Eunomia and MP 16 Psyche, bright in the main
belt, and three that fly past the Earth, MP 4953 (1990 MU), MP 35396
(1997 XF11) and MP 137108 (1999 AN10). Famous but faint ones, such as Bennu,
Ryugu and Didymos (mag 19 or fainter through 2029), were left out.

**PNe** (December 2026, astryx #492). Planetary nebulae from the HASH PN
database (hashpn.space), a self-service export saved as
`original/hash_pn.csv`. `process_raw_hash.py` reads HASH's True and Likely
planetaries (Possible ones are left out; several StDr nebulae imagers
chase are only Likely) and writes `build/pn-report.txt`.

- *Already in the database.* A planetary is one of its targets when its
  usual name is a target's name (NGC 6543, Abell 39, Sh 2-216) or, failing
  that, when one centre lies within the other's extent and the largest
  dimensions are within a factor of 3 (NGC 650-1 is M 76, HaWe 4 is
  HDW 3). Its PN G name goes in the target's `Other`, the name HASH and
  SIMBAD use; the PK names already there stay, and no new ones are added.
  A SAC record of a dropped catalogue (PK) doesn't count, except that a
  kept catalogue's name in its `Other` does (the scrubber makes Abell 3
  from PK 131+ 2.1's). Abell 1, Abell 17, Abell 75, Abell 77, IC 1266,
  NGC 6813 and Sh 2-313 match no True or Likely planetary and have no
  PN G name.
- *The cut.* Every other planetary at Dec −30° or north with a major
  axis of 1′ or more is added: 270 in database 1797558320. Smaller ones
  are star-like except at long focal lengths; the southern ones wait for
  their own issue. All are still hidden at the default Min Size of 4′.
- *The record.* Catalogue PNe, type `PLNNB`, HASH's position and
  diameters (a circle when HASH gives one), no position angle, no
  magnitude, `Const` from the IAU boundaries, the PN G name in `Other`.
  The Object is HASH's usual name (`PuWe 1`, `StDr 56`), with `PN` in
  front when its first word is another catalogue's prefix, since the app
  files a designation under its first word: Minkowski's `PN M 1-41`
  (not Messier), Sharpless' 1953 `PN Sh 1-89`, Ou's `PN Ou 7` (Ou is
  Extra's prefix, for Ou 4). A planetary HASH names only by its PN G name
  is `PN G136.6+61.9`. The catalogue table's PNe row lists every prefix
  of the added names, from the report.
- *Why PNe and not PN.* The scrubber makes a record for each name in
  `Other` whose first word is a kept catalogue's name. A catalogue named
  PN would make a twin of every planetary from its PN G name.
- *Galactic-coordinate names.* The scrubber inserts a space between a
  letter and a digit in `Other` (`NGC1952` to `NGC 1952`); it now leaves
  `PN G` and `SNR G` names as SIMBAD writes them.
- Sh 2-80 (= LBN 127) has `M 1-67` in `Other`. HASH doesn't list it: it
  is a Wolf-Rayet ring, not a planetary.

**Large open clusters** (December 2026, astryx #492). Collinder, Melotte
and Stock aren't kept catalogues: most of their clusters are small and
already in NGC or IC, and the rest would clutter the list. Nine northern
clusters too big for any other catalogue, which imagers frame whole, are
kept as `Extra` by overrides at the `merged` stage: Cr 69 (Lambda Orionis
Cluster), Cr 70 (Orion's Belt), Cr 350, Cr 399 (Brocchi's Cluster, the
Coathanger), Cr 464, Mel 20 (Alpha Persei Cluster), Mel 111 (Coma Star
Cluster), Stock 2 (Muscleman Cluster) and Stock 23 (Pazmino's Cluster).
The records are SAC's (Cr 399 is OpenNGC's), with SAC's visual sizes;
the positions are SIMBAD's cluster centres, because SAC rounds to 0.1° or
less and puts Mel 20 on Mirfak. Kharchenko et al. (2013) radii were
checked and not used: their core radius is far smaller than what is
imaged (Cr 69's r1 is 31′ against SAC's 65′). Cr 399 is typed `OPNCL`
although Gaia shows it is an asterism. Two clusters already in the
database get the name only: Mel 25 in C 41's `Other` (the Hyades), Tr 37
in IC 1396's. Left out: Cr 285 (the Ursa Major moving group, 20°+ across),
Mel 186, Cr 359, Cr 135, Cr 140 (southern or too large to frame) and
Kemble's Cascade (an asterism with no cluster record).

**Hickson Compact Groups** (December 2026, astryx #492). Nine northern
groups imagers frame as one target are `Extra` rows, type `GALCL`: HCG 7,
10, 16, 44, 57 (Copeland's Septet), 61 (The Box), 68, 79 (Seyfert's
Sextet) and 92 (Stephan's Quintet). HCG 79 and 92 come from OpenNGC's
addendum with OpenNGC's sizes; overrides put them in `Extra`. The rest are
in `misc_addendum.csv`, at Hickson's position precessed by VizieR
(VII/213) with Hickson's angular size as a circle. The group names
moved from member galaxies (NGC 3745, NGC 6027, NGC 7317) to the groups.

**Planet.** The seven major planets, Mercury to Neptune, in
`manual/planets.csv` (astryx #464), type `PLNET`. The Object is the
planet's name, with no Common name. Diameters (`manual/diameters.csv`) are
JPL's equatorial ones, Saturn's without the rings. RA and Dec are 0 and Const is empty:
the app works out their positions from JPL's approximate planetary
elements. Mag is the planet at its brightest.

## Objects deliberately left out

NGC 1554 and NGC 7088 are in the manual lists, so the build lists them as
"not in the database" warnings each time. They are expected. The others
are in no manual list and give no warning.

| Objects | Why |
|---|---|
| **NGC 1554** (Struve's Lost Nebula) | A nebula Struve reported next to T Tauri that has not been seen since. OpenNGC types it as a star with no size, so the scrubber removes it. The real nebula there is NGC 1555 (Hind's Variable Nebula), which is in the database. |
| **NGC 7088** (Baxendell's Nebula) | Baxendell's "unphotographable" nebula near M 2; OpenNGC types it `Other` ("nothing at this position"), so `--rm-unknown` removes it. There is nothing to image. |
| **IC 3310, NGC 4322, NGC 4327** (near M 100), **NGC 6199** (near M 13) | Single stars that were catalogued as nebulae. OpenNGC types them as stars with no size, so the scrubber removes them; they are not deep-sky targets. |
| **NGC 2404** | The brightest H II region in NGC 2403. No source gives it a size (SIMBAD has no record of it; checked December 2026), so the scrubber removes it. Add it to `no-size-nebulae.csv` if a measured size turns up. |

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

## Twin sizes

Twins share a position, but each keeps the size its own catalogue gives
(December 2026). Sharpless, Lynds and Green measured the whole region,
often much larger than the bright part NGC or IC describes: Sh 2-162 is
40′ where NGC 7635 (the Bubble Nebula) is 15′ × 8′, Sh 2-236 55′ against
IC 410's 40′ × 30′. Until then `--fill` overwrote a twin's size, like
its other values, with the better-ranked catalogue's. Now a better-ranked
twin fills a size or position angle only where it is empty, except in
the catalogues ticked `Twin_size` in `manual/catalogues.csv`:

- **Messier and Caldwell** are lists of other catalogues' objects, with no
  sizes of their own; `caldwell.csv`'s are rough (C 59, the Ghost of
  Jupiter, 21′ where NGC 3242 is 0.6′).
- **vdB** sizes are circles twice the largest radius of nebulosity (see
  "vdB"): vdB 36 would be an 820′ circle around Rigel.

The change gave 36 targets back their own size (18 Sharpless, 9 LBN,
6 SNR and 3 others); three more only changed how 180′ × 60′ is written. The app filters each twin by its
own size and shows one per object, so a Min Size of 30′ lists the Bubble
Nebula as Sh 2-162.

## H II regions in M 101

NGC 5447, NGC 5450, NGC 5453 and NGC 5458 are star-forming complexes in
M 101. SIMBAD types them as H II regions but gives no size, nor do
OpenNGC and SAC, so the scrubber removed them until December 2026. Their
sizes in `no-size-nebulae.csv` are the widest span between the member
H II regions that Hodge et al. (1990, VizieR J/ApJS/73/661) assign to each
NGC complex: NGC 5447 1.27′ (13 regions), NGC 5453 1.00′ (14) and
NGC 5458 1.33′ (21), rounded to 0.1′, as circles. A span runs between
region centres, so it slightly understates the complex: the same measure
gives NGC 5461 1.15′, where OpenNGC has 1.62′ × 0.98′. Hodge counts
NGC 5450 within the NGC 5447 complex, so NGC 5450 is a twin of NGC 5447;
an override clears OpenNGC's other name for it, NGC 5457S, a label for
part of M 101 that would otherwise become a target.

## History of fixes

- M 40 and M 73 were found missing from Messier early on. M 73 was fixed
  as above. M 40 was the reason for `--to-stars`, but `--rm-no-size` then
  removed it because it had no size; it was given one in November 2026,
  along with the minor planets, the Exotic point sources and IC 4606,
  which had been dropped the same way.
