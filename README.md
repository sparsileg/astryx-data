# astryx-data

Source data and tools for the target database used by the Astryx
astrophotography app (about 14,000 deep-sky objects), plus a few developer
tools for the app.

## Adding or correcting a target

This is the usual task, done every few months.

1. **Edit a list in `target-lists/manual/`.** For a new object or a new
   common name, add a row to `misc_addendum.csv` (or the catalogue's own
   file, such as `sharpless.csv`). To change a value that OpenNGC already
   has, add a row to `overrides.csv` instead; an addendum can't replace
   existing values. See [target-lists/manual/README.md](target-lists/manual/README.md)
   for which file to use and the column format.
2. **Build:** `./build.sh` from the repo root. It needs only `python3`.
3. **Read the comparison** it prints. For one new target you should see
   `added 1, removed 0, changed 0` and `All checks passed`. If your object is
   listed under *Warning: ... not in the database*, the scrubber dropped it,
   most often because it has no size (fill `Size_max`/`Size_min`).
4. **Record it** in [docs/target-database-changelog.md](docs/target-database-changelog.md).
5. **Commit** this repo (the manual list, `src/data/` and the changelog).
6. **Deploy:** `./deploy.sh` copies the database into `../astryx/src/data/`.
   Commit and push it there. The web app and the desktop app (1.101.0 and
   later) pick it up on their next start.

If a check fails, nothing is installed; the message says why.
`./build.sh --dry-run` builds and compares without installing, and
`./build.sh --force` installs despite failed checks when a large change is
intended.

## Layout

| Path | What it is |
|---|---|
| `build.sh`, `deploy.sh` | Build the database; copy it to the astryx repo |
| `src/data/` | The current database (`astryx-targets-<version>.csv`), its imaging notes (`astryx-target-notes-<version>.json`) and `targets-meta.json`, which names both; the app reads all three |
| `target-lists/original/` | Downloaded source catalogues, unmodified. Versions and checksums in `sources.json`; see [SOURCES.md](target-lists/original/SOURCES.md) |
| `target-lists/manual/` | Hand-made lists and corrections merged on top of the sources |
| `target-lists/bin/` | The Python scripts `build.sh` runs |
| `target-lists/lists/` | Reference lists of Messier and Caldwell designations |
| `target-lists/build/` | Intermediate files and logs from the last build (not committed) |
| `docs/` | How the database is made, the decisions behind it, its changelog, and source-catalogue documentation |
| `tools/` | Developer tools for the astryx app (lint, unused CSS/JS finder, best-months analysis) |

## Documentation

- [Creating the target database](docs/Creating-Target-Database.md): the pipeline, the database format, updating a source catalogue
- [Data decisions](docs/data-decisions.md): why particular objects are handled the way they are, and which are left out on purpose
- [Target database changelog](docs/target-database-changelog.md)
- [scrubber.py reference](docs/scrubber.md)
- Source catalogue documentation: [OpenNGC](docs/openngc_guide.txt), [SAC](docs/Sacdoc.txt), [catalogue abbreviations](docs/sac_mappings.txt), [SAC Potpourri list](docs/Potpourri.txt)

The Astryx User Guide (including its Target Database appendix) lives in the
astryx repo under `guide/`.
