# Creating the target database

For the everyday task, adding or correcting a target, follow the short
recipe in the [README](../README.md#adding-or-correcting-a-target). This
document explains what the build does, so you can change it or update a
source catalogue.

## Running it

From the repo root. Needs only `python3` and its standard library (no pandas,
no virtual environment).

```
./build.sh            # build, compare with the current database, install into src/data/
./build.sh --dry-run  # build and compare only
./build.sh --force    # install even if the comparison checks fail
./deploy.sh [path]    # copy src/data/ into the astryx repo (default ../astryx)
```

`build.sh` stops at the first error and shows the last lines of the log
that explains it. All intermediate files and logs are in
`target-lists/build/`, which is rebuilt every run and not committed:

| File | Contents |
|---|---|
| `convert.log` | Row counts and unresolved duplicates from the conversions |
| `overrides.log` | Every override applied |
| `ldn-report.txt`, `lbn-report.txt` | What the Lynds converters added, each pairing with a target and each pairing turned down |
| `pn-report.txt` | What the HASH converter added, and the target each planetary it didn't add was matched to |
| `ldn-additions.csv`, `lbn-additions.csv`, `pn-additions.csv` | The Lynds names (and common names) and PN G names the converters add to existing targets, merged last |
| `links.log` | Every name `check_sac_links.py` dropped from a SAC record's `Other` |
| `validate.log` | Validation output for each input file (informational) |
| `merge.log` | Files merged and duplicate warnings |
| `scrubber.log` | Every change the scrubber made, record by record |
| `nebula_types.log`, `nebula-types-report.txt` | The nebulae whose type `nebula_types.py` set; the ones whose type rests on no evidence, and the disputed ones |
| `compare-report.txt` | Full comparison with the previous database |

## The pipeline

```
original/openngc.txt ──────────┐
original/openngc_addendum.txt ─┤ each in merge order: convert,
original/vdb_VII_21.tsv ───────┤  apply overrides, (SAC) check
  (+ magakian, boundaries)     │  links against OpenNGC
original/SAC_...Fence.TXT ─────┤
original/green_VII_297.dat ────┤                manual/*.csv
  (+ snr_optical, boundaries)  │                     │
original/ldn_VII_7A.tsv ───────┤ (the Lynds          │
original/lbn_VII_9.tsv ────────┘  converters read    │
  (+ SIMBAD, *_names, boundaries)  earlier stages)   │
                    │                                │
                    │      build/l?n-additions.csv   │
                    └────────── merge ───────────────┘
                                  │ fill galaxies' Mag from B-Mag
                                  │ apply "merged" overrides
                                  │ apply nebula_types.csv
                                scrub
                                  │
                  compare with src/data/ database ── fail? stop
                                  │
                     install into src/data/ ── deploy.sh ──> astryx
```

**1. Check, convert, override, validate.**
`bin/sources.py check` confirms the files in `original/` match the
checksums in `original/sources.json`, so an accidental edit can't slip in.
`process_raw_openngc.py`, `process_raw_vdb.py`, `process_raw_sac.py`,
`process_raw_green.py`, `process_raw_ldn.py`, `process_raw_lbn.py` and
`process_raw_hash.py`, run
in turn by `sources.py convert` from each
source's `convert` entry in `sources.json`, convert the source formats to the database's CSV format (names like
`NGC0224` become `NGC 224`, coordinates become decimal, types are mapped to
SAC codes, OpenNGC `NonEx` and `Nova` records are dropped).
`process_raw_vdb.py` reads three VizieR downloads: the vdB catalogue, with
VizieR's J2000 position of each illuminating star; Magakian's 2003 merged
catalogue of reflection nebulae, for each vdB's NGC/IC, Ced and DG numbers;
and the constellation boundaries, to work out `Const` (code shared with
the other converters in `bin/common.py`; see "vdB" in
[data-decisions.md](data-decisions.md)). `process_raw_green.py` keeps the
supernova remnants listed in `manual/snr_optical.csv` and works out `Const`
the same way (see "SNR" there). The Lynds converters add the dark and
bright nebulae the database doesn't have, and the Lynds names of targets it
does: they read the earlier stages' CSVs and the manual lists
(`bin/lynds.py`), write a report (`build/ldn-report.txt`,
`build/lbn-report.txt`), and write the names they add to existing targets
to `build/ldn-additions.csv` and `build/lbn-additions.csv` (see "LDN" and
"LBN" there). `process_raw_hash.py` does the same for HASH's planetary
nebulae (`build/pn-report.txt`, `build/pn-additions.csv`; see "PNe" there). `apply_overrides.py` then applies the rows
of `manual/overrides.csv` for that source. Each source is converted,
overridden and (SAC) link-checked before the next is converted, so a
later converter sees what the earlier ones hold. `check_sac_links.py` drops
names from SAC's `Other` that would join two different objects: an M, NGC
or IC name OpenNGC calls another object, and any other name (UGC, OCL,
LDN, Arp, ...) that two SAC records share when OpenNGC calls them different
objects or, where OpenNGC doesn't know them, they lie farther apart than
half the larger one's size. Each drop is in `links.log` (see "False
cross-references" in [data-decisions.md](data-decisions.md)). `validate.py` checks every input
and writes warnings to `validate.log`; it doesn't stop the build.

**2. Merge** (`merge.py`). The converted sources come first, in the order
of their `merge` numbers in `sources.json`; the first, `openngc.csv`, is
the primary file. Then the manual lists, in the order `build.sh` gives:

1. `openngc_addendum.csv`, `vdb.csv`, `sac.csv`, `green.csv`, `ldn.csv`,
   `lbn.csv`, `hash_pn.csv` (vdB before SAC, so the vdB catalogue's position, type and
   size win for the vdB objects SAC has)
2. `manual/ic_addendum.csv`, `messier_addendum.csv`, `caldwell.csv`,
   `misc_addendum.csv`, `minor_planets.csv`, `no-size-nebulae.csv`,
   `exotic.csv`, `sharpless.csv`
3. `build/ldn-additions.csv`, `build/lbn-additions.csv`,
   `build/pn-additions.csv`: rows with only
   `Common` and `Other`, last, so that the target each names already has
   its position from whichever file holds it

For an object already present, a secondary file can only **add** to it:
`Common` and `Other` names are appended if new, and `Mag`, `Subr`,
`Size_max`, `Size_min`, `Pos_angle` are filled only if empty.
`Pos_angle` is optional in the inputs: only the OpenNGC files have it, and
SAC and the manual lists keep their 12 columns. Type, coordinates and
constellation are never changed by the merge. Objects not yet present are
added whole. To *replace* a value, use `manual/overrides.csv`.
After the merge, `fill_bmag.py` gives a galaxy still without `Mag`, and
whose twins have none, OpenNGC's `B-Mag` minus the galaxies' median B − V
(0.76; see "Magnitude" in [data-decisions.md](data-decisions.md)). Then
overrides with stage `merged` are applied, and last
`nebula_types.py apply` sets the type of every nebula in
`manual/nebula_types.csv` ("Nebula types" in
[data-decisions.md](data-decisions.md)).

**3. Scrub** (`scrubber.py`, full reference in [scrubber.md](scrubber.md)).
The options `build.sh` uses, in the order the scrubber runs them. The
catalogue lists of `--prefer`, `--to-extra` and `--keep` come from the
catalogue table, `manual/catalogues.csv` (see [The catalogue
table](#the-catalogue-table)):

| Option | Effect |
|---|---|
| `--create-missing` with `--catalogues manual/catalogues.csv` | Create records for objects named in another record's `Other` field (e.g. `M 31` creates `NGC 224` if absent) and make references two-way. Only a name whose first word is a kept catalogue's name (NGC, IC, LDN, LBN, Abell, Arp, SNR, Pal, RCW, ...) gets a record: a UGC or PGC name stays a name, and `M 1-6` (Minkowski's) never becomes Messier |
| `--fill` with `--prefer` (the table's `Fill_rank` order: NGC, IC, PK, UGC, Pal, Sharpless, RCW, vdB, LDN, Abell, Arp, Caldwell, Barnard, Messier, LBN) | Fill empty fields from cross-referenced records, trusting catalogues in that order. A size that is there is overwritten only in a catalogue of `--twin-size` (the table's `Twin_size`) |
| `--dupe-size` | If only one size is known, copy it to the other. (The scrubber then always swaps sizes where min > max.) |
| `--to-extra` (`Keep` = Extra: Pal, RCW) | Fold these small catalogues into a virtual catalogue named Extra (vdB was folded in too until it became a catalogue of its own) |
| `--rm-unknown` | Remove records of type OTHER (OpenNGC's unclassified `Other`) |
| `--rm-no-size` | Remove records with neither size. **This also removes manual entries without a size**; see [data decisions](data-decisions.md#known-gaps) |
| `--keep` (`Keep` = yes) | Drop every other catalogue (UGC, PGC, ESO, ...) |
| `--to-stars` | Change types 1STAR, 2STAR, ASTER to `Stars`, with Common "Single Star", "Double Star", "Asterism" |
| `--null-sentinels` | Blank the placeholder magnitudes 79.9 and 99.9 |
| `--catalogues` | Also add the `Group` column: twins (records joined through `Other`, taken after `--fill`) share the name of the member still in the database that ranks first in `Fill_rank` |

After the scrub, `nebula_types.py check` stops the build when a listed
nebula is missing or has another type, or when the twins of a group are
different kinds, and writes `build/nebula-types-report.txt`: the nebulae
whose type nothing backs, and the disputed ones.

**4. Compare** (`compare.py`). The new database is compared with the one
named in `src/data/targets-meta.json`. It prints totals, counts by catalogue
and type, and the objects added, removed and changed. These checks stop the
build unless `--force` is given:

- wrong header, no records, duplicate names, RA outside 0–24 h or Dec
  outside ±90°, a `Group` that names no target or one outside its group
- Messier or Caldwell lost any object
- the total, or any catalogue, shrank more than 2%, or a catalogue vanished
- a Type value appeared that the previous database didn't have (usually an
  unmapped type from a source)

It also warns, without stopping, about objects in the manual lists that
aren't in the result.

**5. Install.** The new `astryx-targets-<version>.csv`, its imaging notes
(`astryx-target-notes-<version>.json`) and `targets-meta.json` go into
`src/data/`, and the previous CSV and notes are removed.
The version is the Unix time of the build; the app reloads its targets
whenever the version is newer than the one it has stored.

**Deploy.** `deploy.sh` checks the record count against `targets-meta.json`,
copies the three files to `astryx/src/data/`, removes older CSVs and notes
there, and shows the astryx `git status`. It doesn't commit.

**Delivery.** Committing and pushing astryx publishes the database:

- The **web app** loads it on its next start.
- The **desktop app** (from 1.101.0) checks `https://app.astryx.tools/data/`
  when it starts and asks whether to update, so it needs no new release.
  Older desktop versions only get it with a new installer.

## The catalogue table

`target-lists/manual/catalogues.csv` has one row for each catalogue the
build acts on (astryx #477):

| Column | Meaning |
|---|---|
| Catalogue | The value of the database's Catalogue column |
| Prefixes | Its designation prefixes, space-separated (`M` for Messier, `Sh` for Sharpless) |
| Keep | `yes`: kept; `no`: dropped by the scrubber; `Extra`: its targets join the Extra catalogue, which takes its prefixes |
| Fill_rank | When twins fill each other's empty fields, the order they're trusted in (`--prefer`); blank ranks last |
| Display_rank | Which twin the app's filter shows when several are in the results; blank ranks last |
| Twin_size | `yes`: its sizes and position angle give way to a better-ranked twin's (`--twin-size`); blank: a twin keeps its own. Ticked for Messier and Caldwell, lists of other catalogues' objects, and vdB, whose sizes are coarse circles. See "Twin sizes" in [data decisions](data-decisions.md) |

`bin/catalogues.py` reads it: `build.sh` takes the scrubber's lists from it,
`validate.py` recognises its names and prefixes (on top of the catalogues
only the sources use), and `sources.py meta` writes the kept rows into
`targets-meta.json`. A new catalogue needs a row here and no code change.

## Database format

Comma-separated, every field double-quoted, header row:

```
Object,Catalogue,Type,RA,Dec,Const,Mag,Subr,Size_max,Size_min,Common,Other,Pos_angle,Group
```

| Field | Contents |
|---|---|
| Object | Designation: `M 31`, `NGC 224`, `Sh 2-155`, `B 33` |
| Catalogue | A kept catalogue of `manual/catalogues.csv`: Messier, NGC, IC, Caldwell, Sharpless, Barnard, vdB, LDN, LBN, Abell, Arp, SNR, Extra, Exotic, Minor Planet, Planet |
| Type | SAC type code: GALXY, OPNCL, GLOCL, BRTNB, REFNB, DRKNB, PLNNB, SNREM, GALCL, Stars; Astryx's own CL+EN and CL+RN, cluster with emission or reflection nebula, in place of SAC's CL+NB (also QUASR, MPLAN (minor planet), PLNET (planet) in manual lists) |
| RA | Right ascension, decimal hours, J2000 |
| Dec | Declination, decimal degrees, J2000 |
| Const | Constellation, three-letter upper case |
| Mag | Visual (V) magnitude; for about 3,600 galaxies with none, OpenNGC's B magnitude converted to V (`fill_bmag.py`) |
| Subr | Surface brightness (mostly galaxies) |
| Size_max, Size_min | Major and minor axis, arcminutes |
| Common | Common names, comma-separated |
| Other | Other designations, comma-separated |
| Pos_angle | Position angle of the major axis, whole degrees 0–180, north through east (OpenNGC's `PosAng`); empty when unknown. A Messier or Caldwell record takes its NGC/IC twin's through `--fill` |
| Group | The target's group of twins, the same object under several names (M 1, NGC 1952, Sh 2-244, SNR G184.6-05.8): the name of its member that ranks first in `Fill_rank` (NGC 1952). Empty for a target with no twin. The app shows a group as one object |

`targets-meta.json` holds `format`, `filename`, `version` and `count`, which
the app reads; `catalogues`, the kept catalogues of the catalogue table in
display order, each with its `name`, designation `prefixes`, display `rank`
and `count`; `renames`, each former target name with the name it has now
(from `manual/renames.csv`), so the app finds data saved under the old
one; `diameters`, planets' and minor planets' diameters in km (from
`manual/diameters.csv`), for their angular size; `notesFilename`, the file of imaging notes that goes with the CSV;
and `generated` and `sources` (source versions) for people. `format`
(set in `bin/sources.py`) is
raised only when the CSV changes in a way older apps can't read; they then
ignore the new database instead of breaking. A file without it is format 1.

`astryx-target-notes-<version>.json` holds the imaging notes, the text by
designation (from `manual/target-notes.md`; a paragraph a line, a list item
starting `- `). It has the CSV's version, and the app downloads the two
together. A change to the notes alone needs a build too.

## Updating a source catalogue

The originals in `target-lists/original/` are kept identical to the
published files; corrections live in `manual/overrides.csv`. To move to a
newer OpenNGC release:

1. Download `database_files/NGC.csv` and `addendum.csv` from the release on
   <https://github.com/mattiaverga/OpenNGC> and save them over
   `openngc.txt` and `openngc_addendum.txt`.
2. Update the entries in `original/sources.json`: `version`, `url` and
   `sha256` (`sha256sum target-lists/original/openngc*.txt`). Note it in
   [SOURCES.md](../target-lists/original/SOURCES.md).
3. `./build.sh --dry-run`. An override that no longer matches stops the
   build; check whether the new release fixed the problem and remove or
   adjust the override.
4. Read `compare-report.txt` carefully. Many changed values are expected;
   large removals or new types are not. Use `--force` once you're satisfied.
5. Record the update in the [changelog](target-database-changelog.md),
   including the new source versions.

## Adding a source catalogue

1. Save the download in `original/` and add an entry to
   `original/sources.json`: `file`, `name`, `version`, `url`, `sha256`.
   A file a converter only reads (Magakian's cross-references, the
   constellation boundaries) needs nothing more.
2. Write `bin/process_raw_<key>.py`, printing the 12-field CSV
   (`common.FIELDS`) to stdout and a `Processed ...` line to stderr. Use
   `bin/common.py` for VizieR TSVs, number formatting and `Const`.
3. Give the entry `convert`, the script and its arguments (`"{key}"` is
   another entry's file), and `merge`, its place in the merge. The build
   then converts it, applies `manual/overrides.csv` rows whose Stage is its
   key, validates it and merges it.
4. If it brings a new catalogue, add a row to `manual/catalogues.csv`.
5. Note it in [SOURCES.md](../target-lists/original/SOURCES.md),
   [data-decisions.md](data-decisions.md) and the changelog.

## History of the format and tools

**v1.** Header `Object Type RA Dec Const Common Other`.

**v2.** Added Mag, Subr, Size_max, Size_min.

**v3.** Added Catalogue. The converters and `validate.py` fill it in; the
manual files were updated. Some type mappings changed; some SAC types never
appear because OpenNGC is the baseline and SAC only fills gaps.

**v4.** `scrubber.py` options for choosing which catalogues to keep; fixed
`--fill` not copying in both directions between catalogues.

**v5.** `scrubber.py --to-extra` folds small catalogues into Extra.

**v6 (November 2026).** One `build.sh` replaces the three numbered
scripts; it stops on any error, compares each build with the previous one
and installs only if checks pass. `deploy.sh` copies to the astryx repo.
The OpenNGC converter no longer needs pandas. Originals restored to the
published files, with checksums in `sources.json` and the three local edits
moved to `manual/overrides.csv`. `targets-meta.json` gained `catalogues`
and `sources`.

**v7 (December 2026).** Added `Pos_angle`, last, from OpenNGC's `PosAng`
(astryx #468). Optional in every input, so SAC and the manual lists are
unchanged; `compare.py` reads a previous database without it as empty.
`format` 2 (astryx #467): an older desktop app would store the database
without the angles and, once updated, not load it again, so it must not
take this one. Format 2 needs Astryx 1.113.0 or later.
`fill_bmag.py` fills a galaxy's empty `Mag` from OpenNGC's `B-Mag`, after
the merge, so the app's Limiting Mag filter no longer passes about 3,600
faint galaxies that had no magnitude.
The vdB catalogue of reflection nebulae became a source of its own
(`process_raw_vdb.py`, VizieR downloads in `original/`) and a kept
catalogue, no longer folded into Extra. Overrides can target stage `vdb`.
`check_sac_links.py` drops SAC cross-references OpenNGC contradicts, after
SAC's overrides and before the merge (`links.log`).

**v8 (December 2026).** The catalogue table, `manual/catalogues.csv`
(astryx #477), replaces the catalogue lists written into `build.sh` and
`validate.py`, and `targets-meta.json`'s `catalogues` lists the kept
catalogues with their prefixes and display rank instead of only counts.
The CSV is unchanged, so `format` stays 2. `sources.json` names each
source's converter and merge position, and `build.sh` and
`apply_overrides.py` loop over it; the converters share `bin/common.py`.
`manual/renames.csv` records each target renamed between databases, and
`targets-meta.json`'s `renames` carries them (a later rename followed
through); the build stops if a new name isn't a target or an old one
still is.

**v9 (December 2026).** Added `Group`, last (astryx #477): the app showed
twins once by following `Other`, which also joined objects that only
share a name (two galaxies of a pair listed under one MCG number) and
missed twins linked through a third record. `format` 3: an older app would
not read the column, so it keeps its database; format 3 needs Astryx
1.116.0 or later, whose desktop database stores the column (schema 4).
The scrubber creates records from `Other` only for kept catalogues
(`--catalogues`); before, it created one for every name and `--keep`
dropped most of them again, and a shared UGC or MCG name made two
records twins.

**v10 (December 2026).** `build.sh` converts, overrides and (SAC)
link-checks each source before converting the next, so a converter can
read the earlier stages (astryx #487). Lynds' dark and bright nebulae
became sources (`process_raw_ldn.py`, `process_raw_lbn.py`, sharing
`bin/lynds.py`) and LBN a kept catalogue (astryx #487, #489). Their
additions to existing targets are merged after the manual lists. The CSV
is unchanged; `format` stays 3.

**v11 (December 2026).** Twins keep their own sizes: `--fill` overwrites a
size or position angle that is there only in the catalogues ticked in the
catalogue table's new `Twin_size` column (Messier, Caldwell, vdB), passed
as the scrubber's `--twin-size`. See "Twin sizes" in
[data-decisions.md](data-decisions.md). The CSV is unchanged; `format`
stays 3.

**v12 (December 2026).** HASH's planetary nebulae became a source
(`process_raw_hash.py`) and PNe a kept catalogue (astryx #492). The
scrubber keeps a Galactic-coordinate name (`PN G036.1-57.1`,
`SNR G184.6-05.8`) without a space after the G when it normalizes `Other`.
The CSV is unchanged; `format` stays 3.

**v13 (December 2026).** Nebula types are settled from published evidence:
`manual/nebula_types.csv`, applied after the merge and checked after the
scrub by `bin/nebula_types.py` (astryx #526). The CSV is unchanged;
`format` stays 3.

**v14 (December 2026).** Imaging notes (astryx #530):
`manual/target-notes.md`, checked by `bin/target_notes.py` against the
scrubbed database, goes into `targets-meta.json` as `notes`. The CSV is
unchanged; `format` stays 3, and an older app ignores the notes.

**v15 (December 2026).** The imaging notes move from `targets-meta.json` to
a file of their own, `astryx-target-notes-<version>.json`, which
`targets-meta.json` names as `notesFilename` (astryx #530). `format` stays
3; Astryx 1.133.0, which looks for them in `targets-meta.json`, shows none.

**v16 (December 2026).** SAC's `CL+NB`, cluster with nebulosity, is split
into `CL+EN` (emission nebula) and `CL+RN` (reflection nebula) (astryx
#533). The sources and converters still say `CL+NB`;
`manual/nebula_types.csv` gives every one its kind, and the build stops at
one left without. The CSV's columns are unchanged; `format` stays 3, and an
Astryx before 1.135.0 shows the two codes as they are.

**v17 (December 2026).** `targets-meta.json` gains `diameters`, from
`manual/diameters.csv`, which has a row for every planet and minor planet
(astryx #548). The build stops at one left without. `format` stays 3: an
older Astryx ignores them.
