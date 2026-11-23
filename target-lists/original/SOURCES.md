# Source catalogues

The files here are kept **byte-for-byte identical** to the published
downloads. `build.sh` checks them against the SHA-256 checksums in
`sources.json` and stops if one differs. Corrections go in
`../manual/overrides.csv`.

| File | Source | Version | Notes |
|---|---|---|---|
| `openngc.txt` | OpenNGC by Mattia Verga, `database_files/NGC.csv` | v20231203 | Identical to v20260307's NGC.csv. Licence CC-BY-SA 4.0 |
| `openngc_addendum.txt` | OpenNGC, `database_files/addendum.csv` | v20231203 | Messier, Caldwell and other objects outside NGC/IC |
| `SAC_DeepSky_Ver81_Fence.TXT` | Saguaro Astronomy Club Deep Sky Database | 8.1, dated 2010-03-22 | Pipe-delimited ("fence") export. Documentation: `../../docs/Sacdoc.txt`. No download URL recorded |

OpenNGC releases: <https://github.com/mattiaverga/OpenNGC/releases>.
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
