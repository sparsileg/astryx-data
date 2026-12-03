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
| `validate.log` | Validation output for each input file (informational) |
| `merge.log` | Files merged and duplicate warnings |
| `scrubber.log` | Every change the scrubber made, record by record |
| `compare-report.txt` | Full comparison with the previous database |

## The pipeline

```
original/openngc.txt ──convert──┐
original/openngc_addendum.txt ──┤ apply overrides     manual/*.csv
original/SAC_...Fence.TXT ──────┘  (per source)            │
                                        │                  │
                                        └──── merge ───────┘
                                                │ apply "merged" overrides
                                              scrub
                                                │
                                compare with src/data/ database ── fail? stop
                                                │
                                   install into src/data/ ── deploy.sh ──> astryx
```

**1. Check, convert, override, validate.**
`bin/sources.py check` confirms the files in `original/` match the
checksums in `original/sources.json`, so an accidental edit can't slip in.
`process_raw_openngc.py` and `process_raw_sac.py` convert the two source
formats to the database's CSV format (names like `NGC0224` become `NGC 224`,
coordinates become decimal, types are mapped to SAC codes, OpenNGC `NonEx`
and `Nova` records are dropped). `apply_overrides.py` then applies the rows
of `manual/overrides.csv` for that source. `validate.py` checks every input
and writes warnings to `validate.log`; it doesn't stop the build.

**2. Merge** (`merge.py`). `openngc.csv` is the primary file. The secondary
files are merged in this order, set in `build.sh`:

1. `openngc_addendum.csv`, `sac.csv`
2. `manual/ic_addendum.csv`, `messier_addendum.csv`, `caldwell.csv`,
   `misc_addendum.csv`, `minor_planets.csv`, `no-size-nebulae.csv`,
   `exotic.csv`, `sharpless.csv`

For an object already present, a secondary file can only **add** to it:
`Common` and `Other` names are appended if new, and `Mag`, `Subr`,
`Size_max`, `Size_min` are filled only if empty. Type, coordinates and
constellation are never changed by the merge. Objects not yet present are
added whole. To *replace* a value, use `manual/overrides.csv`.
After the merge, overrides with stage `merged` are applied.

**3. Scrub** (`scrubber.py`, full reference in [scrubber.md](scrubber.md)).
The options `build.sh` uses, in the order the scrubber runs them:

| Option | Effect |
|---|---|
| `--create-missing` | Create records for objects named in another record's `Other` field (e.g. `M 31` creates `NGC 224` if absent) and make references two-way |
| `--fill` with `--prefer "NGC,IC,PK,UGC,Pal,Sharpless,RCW,vdB,LDN,Abell,Arp,Caldwell,Barnard,Messier"` | Fill empty fields from cross-referenced records, trusting catalogues in that order |
| `--dupe-size` | If only one size is known, copy it to the other. (The scrubber then always swaps sizes where min > max.) |
| `--to-extra "Pal,RCW,vdB"` | Fold these small catalogues into a virtual catalogue named Extra |
| `--rm-unknown` | Remove records of type OTHER (OpenNGC's unclassified `Other`) |
| `--rm-no-size` | Remove records with neither size. **This also removes manual entries without a size**; see [data decisions](data-decisions.md#known-gaps) |
| `--keep "Abell,Arp,Barnard,Caldwell,Extra,Exotic,IC,LDN,Messier,Minor Planet,NGC,Planet,Sharpless"` | Drop every other catalogue (UGC, PGC, ESO, ...) |
| `--to-stars` | Change types 1STAR, 2STAR, ASTER to `Stars`, with Common "Single Star", "Double Star", "Asterism" |
| `--null-sentinels` | Blank the placeholder magnitudes 79.9 and 99.9 |

**4. Compare** (`compare.py`). The new database is compared with the one
named in `src/data/targets-meta.json`. It prints totals, counts by catalogue
and type, and the objects added, removed and changed. These checks stop the
build unless `--force` is given:

- wrong header, no records, duplicate names, RA outside 0–24 h or Dec
  outside ±90°
- Messier or Caldwell lost any object
- the total, or any catalogue, shrank more than 2%, or a catalogue vanished
- a Type value appeared that the previous database didn't have (usually an
  unmapped type from a source)

It also warns, without stopping, about objects in the manual lists that
aren't in the result.

**5. Install.** The new `astryx-targets-<version>.csv` and
`targets-meta.json` go into `src/data/`, and the previous CSV is removed.
The version is the Unix time of the build; the app reloads its targets
whenever the version is newer than the one it has stored.

**Deploy.** `deploy.sh` checks the record count against `targets-meta.json`,
copies both files to `astryx/src/data/`, removes older CSVs there, and shows
the astryx `git status`. It doesn't commit.

**Delivery.** Committing and pushing astryx publishes the database:

- The **web app** loads it on its next start.
- The **desktop app** (from 1.101.0) checks `https://app.astryx.tools/data/`
  when it starts and asks whether to update, so it needs no new release.
  Older desktop versions only get it with a new installer.

## Database format

Comma-separated, every field double-quoted, header row:

```
Object,Catalogue,Type,RA,Dec,Const,Mag,Subr,Size_max,Size_min,Common,Other
```

| Field | Contents |
|---|---|
| Object | Designation: `M 31`, `NGC 224`, `Sh 2-155`, `B 33` |
| Catalogue | Messier, NGC, IC, Caldwell, Sharpless, Barnard, LDN, Abell, Arp, Extra, Exotic, Minor Planet, Planet |
| Type | SAC type code: GALXY, OPNCL, GLOCL, BRTNB, REFNB, DRKNB, PLNNB, SNREM, CL+NB, GALCL, Stars (also QUASR, MPLAN (minor planet), PLNET (planet) in manual lists) |
| RA | Right ascension, decimal hours, J2000 |
| Dec | Declination, decimal degrees, J2000 |
| Const | Constellation, three-letter upper case |
| Mag | Visual magnitude |
| Subr | Surface brightness (mostly galaxies) |
| Size_max, Size_min | Major and minor axis, arcminutes |
| Common | Common names, comma-separated |
| Other | Other designations, comma-separated |

`targets-meta.json` holds `format`, `filename`, `version` and `count`, which
the app reads, plus `generated`, `catalogues` (count per catalogue) and `sources`
(source versions) for people. `format` (set in `bin/sources.py`) is
raised only when the CSV changes in a way older apps can't read; they then
ignore the new database instead of breaking. A file without it is format 1.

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
