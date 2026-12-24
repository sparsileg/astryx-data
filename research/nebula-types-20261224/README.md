# Nebula types and missing common names, 24 December 2026

A report for astryx #526. Nothing in the database, the build or any existing
file was changed. Database checked: `astryx-targets-1797702593.csv`.

## Summary

**Types.** 67 nebulae (120 rows) should change type. 51 are settled, 12 are
mixed nebulae typed by their main part, and 4 are open to argument.

| Change | Nebulae | Examples |
|---|---|---|
| Emission → reflection | 33 | NGC 7023 (Iris), NGC 1435 (Merope), NGC 1432 (Maia), IC 4603, 4604 and 4605 (Rho Ophiuchi), NGC 6729, IC 2631 |
| Emission → planetary | 16 | Sh 2-216, 2-188, 2-200, 2-71, 2-274 (the Medusa), 2-6 (the Bug) |
| Reflection → emission | 8 | IC 2177 (Seagull), Sh 2-185, Sh 2-249, NGC 3503, vdB 88, 90, 93 and 94 |
| Planetary → emission | 3 | Abell 77, Abell 35, NGC 6813 |
| Emission → galaxy | 2 | Sh 2-191 (Maffei 1), Sh 2-197 (Maffei 2) |
| Emission → supernova remnant | 2 | Sh 2-221 (HB9), Sh 2-94 |
| Remnant → planetary | 1 | HDW 3 |
| Remnant → emission | 1 | Sh 2-223 |
| Star → emission | 1 | IC 1318 (the Gamma Cygni Nebula) |

**The four to look at first**, because the sources disagree: IC 63, Abell 35,
Sh 2-52 and NGC 6813.

**Names.** 87 names with two sources (70 different names, since several
nebulae have two unlinked rows), 20 weak ones with one source or a
dispute, and 8 names in the database that look wrong. Well known and missing:
Statue of Liberty (NGC 3576), Fighting Dragons of Ara (NGC 6188), Northern
Trifid (NGC 1579), Blue Horsehead (IC 4592), Angel (NGC 2170), Skull and
Crossbones (NGC 2467), Lobster Claw (Sh 2-157), Robin's Egg (NGC 1360),
Pipe (B 59, 77, 78), Headphone (JnEr 1). Clearly wrong: Flame Nebula on
IC 434, Eagle Nebula on IC 2177, Apple Core Nebula on M 76.

**Unsettled.** 387 of the 990 nebulae have no evidence either way and keep
their type. Most are obscure Lynds and Sharpless nebulae; 20 have an NGC, IC
or common name. 16 more have sources that disagree.

## Files

| File | Contents |
|---|---|
| `proposed-changes.csv` | The 67 nebulae. `Rows_that_change` says which rows, where only some do |
| `all-nebulae.csv` | All 990, and 6 others looked up, with what each source says |
| `lookups.md` | The 175 individual lookups with their sources |
| `common-names.csv` | Names proposed (`good`, `weak`) and doubted (`suspect existing name`) |
| `catalogue-comparison.csv` | What the catalogues alone say |
| `bin/` | `build_report.py` makes all of the above; it runs `compare_catalogues.py` and reads the hand-made `lookups.txt` and `names.txt` |
| `raw/` | Downloads, below |

Run `python3 bin/build_report.py`. It stops if a conflict between catalogues
has no lookup, or if twins in one group would get different types.

## How types were decided

1. **Catalogues.** Emission: WISE class K, which its paper defines as measured
   radio recombination lines or H-alpha, and the Wolf-Rayet rings. Reflection:
   Magakian and van den Bergh. Planetary: HASH. Remnant: Green.
2. **Magakian's codes.** C is a reflection nebula (continuous spectrum), C+E a
   combined spectrum (emission and reflection), CN a cometary nebula, judged by
   its shape, and `?` uncertain. This is from HEASARC's description of the
   catalogue (<https://heasarc.gsfc.nasa.gov/W3Browse/all/refnebulae.html>);
   the paper itself couldn't be opened. CN is counted as reflection, but a CN
   entry matched only by position never decided anything by itself.
3. **Cederblad 1946** was added. It says whether a nebula's spectrum was
   *observed* as emission (E) or continuous (C). Small letters mean it was only
   guessed from the star; those are shown but not used.
4. **Lookups.** Every nebula the catalogues left open or in conflict that has a
   common, Messier, Caldwell, NGC or IC name. For nebulae in other galaxies:
   Bica's Magellanic catalogues, then NED, then SIMBAD.
5. **CL+NB** (cluster with nebulosity) doesn't say which kind the nebula is, so
   a reflection verdict doesn't change it.

**Matching.** First by name. Lynds' own second names (`DG 174`) count, and PN G
names from SIMBAD. Then by position and size together: centres within half
the larger radius (or 1.5′ if that is more) and sizes within a factor of 3.
Magakian gives no sizes, so position alone counts within 1′ to 3′, and
only for nebulae up to 30′. An object of another size at the same place is
listed as "inside" or "contains" and decides nothing. Matches with Green by
position were judged one by one, because along the Milky Way remnants
overlap unrelated nebulae: only HB9 was accepted.

**Against the trial match.** Same rows (1,415) and nebulae (990). Reflection
only but typed emission: 33 (trial 38). In both kinds: 35 (trial 16), because
this count includes nebulae typed reflection, and those Magakian himself calls
combined. In neither: 560 (trial 575).

**The vdB list.** To reflection: vdB 21, 22, 44, 73, 81, 105, 106, 108, 118 and
139. Kept as emission: vdB 34 (Flaming Star, observed emission spectrum) and
vdB 85 (NGC 2282, an H II region in papers).

**The Sharpless list typed reflection.** IC 2177 with Sh 2-296, Sh 2-185 and
Sh 2-249 change; Sh 2-136 stays. Nothing was found on Sh 2-14, and no paper on
Sh 2-33.

**Planetaries and remnants.** HASH has nothing for Abell 17, Abell 35, Abell 77
and NGC 6813. Of the remnants not matched to Green, the pieces of the Veil,
Sh 2-91, NGC 2736 (Vela) and the two in the Large Magellanic Cloud are right as
they are; HDW 3 and Sh 2-223 aren't.

**Recheck.** Before finishing, a script compared every lookup with its source again:
quotes against the abstract or full text, spectra, WISE classes, HASH and SIMBAD
entries against the catalogues. Every `good` name was searched for on both its
pages. No group of twins ends with two types, except IC 444, which should be split.

## Things found on the way

- **A wrong link.** Sh 2-249, an 80′ H II region, is grouped with IC 444, an 8′
  reflection nebula inside it. Only Sh 2-249 and LBN 841 should change, and the
  group should be split.
- **LBN 663** is linked to Maffei 1 by Lynds' own label, but lies 25′ east of
  it. LBN 659 is the one at Maffei 1.
- **The same nebula twice, not linked**: Sh 2-222 and NGC 1579, Sh 2-190 and
  IC 1805, Sh 2-199 and IC 1848, Sh 2-281 and M 42, Sh 2-125 and IC 5146,
  Sh 2-158 and NGC 7538, Sh 2-11 and NGC 6357, Sh 2-136 and vdB 141, Sh 2-238
  and NGC 1555, Sh 2-6 and NGC 6302, Sh 2-95 and NGC 6842, Sh 2-189 and
  Abell 3, Sh 2-221 and SNR G160.9+02.6, Sh 2-128 and Abell 77. After the
  changes, the only ones of these with different types are clusters with
  nebulosity (CL+NB) against the nebula alone.
- **Sh 2-263 and vdB 38** stay emission and reflection: a red nebula around a
  blue core, though the catalogues give them nearly the same size.
- **May be plain open clusters**: IC 1310, NGC 6250, NGC 1981.
- **Abell 11** is a galaxy according to SIMBAD.
- **21 unproven emission rows** are ones Lynds measured as blue (colour index
  1), which hints at reflection. Filter `all-nebulae.csv` on status
  `no evidence` and colour 1.

## How names were checked

Candidates came from SIMBAD, Wikidata, Wikipedia (its Sharpless, Gum and van den
Bergh lists, and the articles on the database's nebulae), constellation-guide.com,
deepskycorner.ch, go-astronomy.com, and NASA, ESA, ESO and NOIRLab pages. For a
`good` name both pages were fetched and searched for the name and the nebula.
They come from different publishers, but such lists do copy from each other and
that can't be ruled out; where both sources are really one, the notes say so.
Of 796 Wikipedia addresses tried, 267 gave no article, some because there is none
and some because the site limits requests, so a few names may be missed. Dark
nebulae and small planetaries were covered by lists only.
IC 1396 is often called the Elephant's Trunk; it isn't proposed, because
`docs/data-decisions.md` keeps that name for the globule, IC 1396A.

## Downloads

| File | Source | SHA-256 |
|---|---|---|
| `raw/wise_J_ApJS_212_1_wisecat.tsv.gz` | WISE catalogue, VizieR J/ApJS/212/1, 8,399 rows, from vizier.cfa.harvard.edu; gzipped here | `4f251d6c83a15f61c04e6718e46922a0efe45ddfaa9748bee854039b470a9df1` (unzipped `be2045207537eec0da796539128f15b3716a2b9d2384895702f6740c7893004e`) |
| `raw/simbad_sesame.tsv` | SIMBAD types and names, through the Sesame resolver | `e185f6a003c9bd9df47d7fed07618c39fc53301e30b8595d997b540fcc994000` |
| `raw/ned_types.tsv` | NED object types | `f17c44c0c0e775346f380229e9b603527e152055de136fe480ce26794cd3b3dc` |
| `raw/magellanic_bica.tsv` | Extract of VizieR J/AJ/117/238 (whole file `cfe2a92adc21abb47ebdbb250f10785d2b4c9356f2b299bdbd820924fb7dc39d`) and J/AJ/119/1214 (`cd50be1b4d9703e9df997d22f0c744807b467970062f171681fd08fd44d4f538`) | `1b58f9200d1f3ef91f5cdf0b7e57403e803809f5c541bca905fb9790c54fc380` |

All fetched on 24 December 2026. The other catalogues are the copies already in
`target-lists/original/` and `research/`.

## What couldn't be done

- SIMBAD's own site and the main VizieR were down. SIMBAD types came through
  Sesame, which gives one type per object and no references.
- The ADS abstract service asked for a human check, and A&A refused downloads,
  so older papers without an arXiv copy weren't read. The nebulae marked "no
  evidence found" may well have such papers.
- Sky & Telescope and AstroBin pages couldn't be read, so names seen only there
  aren't counted.
- The text of issue #526 couldn't be opened from this session; the work follows
  the instructions of the scheduled task.
