# Source catalogues

The files here are kept **byte-for-byte identical** to the published
downloads. `build.sh` checks them against the SHA-256 checksums in
`sources.json` and stops if one differs. Corrections go in
`../manual/overrides.csv`.

| File | Source | Version | Notes |
|---|---|---|---|
| `openngc.txt` | OpenNGC by Mattia Verga, `database_files/NGC.csv` | v20231203 | Identical to v20260307's NGC.csv. Licence CC-BY-SA 4.0 |
| `openngc_addendum.txt` | OpenNGC, `database_files/addendum.csv` | v20231203 | Messier, Caldwell and other objects outside NGC/IC |
| `vdb_VII_21.tsv` | van den Bergh, Catalogue of Reflection Nebulae (1966), VizieR VII/21, as TSV with VizieR's J2000 positions | VizieR 2022-11-13 (corrected version) | The query URL is in `sources.json` and in the file's header |
| `magakian_J_AA_399_141.tsv` | Magakian, Merged catalogue of reflection nebulae (2003), VizieR J/A+A/399/141, TSV | VizieR 2006-02-20 | Cross-references for vdB (NGC/IC, Ced, DG). Saved as `J_AA`: no `+` in the name |
| `constellation_bounds_VI_42.tsv` | Roman, Identification of a Constellation From Position (1987), VizieR VI/42, TSV | VizieR 2026-06-05 | Constellation boundaries, for vdB's `Const` |
| `green_VII_297.dat` | Green, A catalogue of Galactic supernova remnants (Green 2025, JApA 46, 14), VizieR VII/297 `snrs.dat` | 2024 October version | Fixed-width; columns in VizieR's ReadMe. Which remnants are kept is in `../manual/snr_optical.csv` |
| `ldn_VII_7A.tsv` | Lynds, Catalogue of Dark Nebulae (1962), VizieR VII/7A, TSV with VizieR's J2000 positions | VizieR 2013-02-26 | Downloaded 2026-12-11 |
| `simbad_ldn_names.tsv` | SIMBAD TAP query: the `NAME` identifiers of objects with an LDN identifier | SIMBAD 2026-12-11 | The ADQL query is in `sources.json`. Checks `../manual/ldn_names.csv` |
| `lbn_VII_9.tsv` | Lynds, Catalogue of Bright Nebulae (1965), VizieR VII/9, TSV with VizieR's J2000 positions | VizieR 2026-12-06 | Downloaded 2026-12-06 for the Ced/LBN trial |
| `simbad_lbn_positions.tsv` | SIMBAD TAP query: the position and type of each object with an LBN identifier | SIMBAD 2026-12-12 | The ADQL query is in `sources.json` |
| `simbad_lbn_names.tsv` | SIMBAD TAP query: the `NAME` identifiers of objects with an LBN identifier | SIMBAD 2026-12-12 | The ADQL query is in `sources.json`. Checks `../manual/lbn_names.csv` |
| `hash_pn.csv` | HASH PN database (<https://hashpn.space>), self-service export, saved unchanged from `HashSelf_ezpbxlbpjf.csv` | Export 2026-12-17 | 4,003 rows, 3,996 objects (a few have two diameter measurements). Columns: `idPNMain`, `PNG`, `Name`, `PNstat` (T true, L likely, P possible), J2000 position, `Glon`, `Glat`, `Catalogue` (the diameter's reference), `MajDiam`, `MinDiam` and their errors in arcseconds, `PAdiam`, `EPA`. For the planetary-nebula catalogue (astryx #492) |
| `SAC_DeepSky_Ver81_Fence.TXT` | Saguaro Astronomy Club Deep Sky Database | 8.1, dated 2010-03-22 | Pipe-delimited ("fence") export. Documentation: `../../docs/Sacdoc.txt`. No download URL recorded |

OpenNGC releases: <https://github.com/mattiaverga/OpenNGC/releases>.
The VizieR files were downloaded on 2026-12-06 from the mirror at
vizier.cfa.harvard.edu (the CDS servers returned 404 that day); each TSV
keeps VizieR's header, with the query date and URL.
The SIMBAD queries were run on the Harvard mirror's TAP service
(simbad.cfa.harvard.edu/simbad/sim-tap); SIMBAD changes daily, so a
re-run gives a different file and a new checksum.
Column documentation: `../../docs/openngc_guide.txt`.

## How the versions were identified

When this file was written (November 2026) the OpenNGC files had no recorded
version. They were compared with the published releases: `openngc.txt`
matched NGC.csv in v20231203 and v20260307 except for one hand edit, and
`openngc_addendum.txt` matched addendum.csv in v20231203 except for two
hand edits. The three edits were moved to `../manual/overrides.csv` and the
files restored to the v20231203 release; the database built afterwards was
unchanged.

## Newer data available

As of November 2026 OpenNGC has released v20260501, and Simbad-based
revisions were committed after it. Updating is described in
[Creating-Target-Database.md](../../docs/Creating-Target-Database.md#updating-a-source-catalogue).

## Reference links

The two `.url` files are bookmarks to catalogue lists (Cartes du Ciel
additional catalogues, In-The-Sky.org catalogue list) consulted when making
the manual lists. They aren't used by the build.
