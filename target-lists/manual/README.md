# Manual lists

Hand-made data merged on top of the source catalogues by `../../build.sh`.
Why particular objects are handled as they are, and which are left out on
purpose, is in [docs/data-decisions.md](../../docs/data-decisions.md).

## Which file to edit

| To... | Edit |
|---|---|
| Add a new object (any catalogue, or Extra for a one-off) | `misc_addendum.csv` |
| Add a common name or other designation to an existing object | `misc_addendum.csv` (or `ic_addendum.csv` for IC objects) |
| Add a size to an object that has none | `no-size-nebulae.csv` |
| **Change** a value OpenNGC or SAC already has (type, coordinates, a wrong size), rename or delete a record | `overrides.csv` |
| Settle or change a nebula's type (emission, reflection, planetary, ...) | `nebula_types.csv`, with the source |
| Set a planet's or minor planet's diameter | `diameters.csv`, with the source |
| Write or change an imaging note | `target-notes.md`, with the source |
| Add a supernova remnant from Green's catalogue | `snr_optical.csv` (its G name and why) |
| Give a Lynds dark or bright nebula a common name (it is then added whatever its size) | `ldn_names.csv`, `lbn_names.csv` (with SIMBAD's `NAME` identifier if it has one) |
| Add a catalogue, keep or drop one, or change which twin is trusted or shown first | `catalogues.csv` (see [The catalogue table](../../docs/Creating-Target-Database.md#the-catalogue-table)) |
| Add to a catalogue that has its own file | `sharpless.csv`, `caldwell.csv`, `messier_addendum.csv`, `exotic.csv`, `minor_planets.csv`, `planets.csv` |

An addendum can only **add**: names are appended, and Mag, Subr and sizes
are filled only where empty. Type, RA, Dec and Const are taken from the
first file that has the object, normally OpenNGC. That's why changing a
value needs `overrides.csv`.

## Row format (all files except overrides.csv, catalogues.csv, renames.csv, diameters.csv, snr_optical.csv, nebula_types.csv, target-notes.md and the Lynds names files)

```
Object,Catalogue,Type,RA,Dec,Const,Mag,Subr,Size_max,Size_min,Common,Other
```

- **Existing object, adding names:** fill only Object, Catalogue and
  Common and/or Other; leave the rest empty.
  `NGC 7789,NGC,,,,,,,,,Caroline's Rose,`
- **New object:** fill every field you can. RA in decimal hours, Dec in
  decimal degrees, sizes in arcminutes, Type a code used in the database
  (GALXY, OPNCL, GLOCL, BRTNB, REFNB, DRKNB, PLNNB, SNREM, GALCL,
  and for a cluster with nebula CL+EN, emission, or CL+RN, reflection).
  **Give it a size**, or the scrubber removes it.
  `WPS 46,Extra,REFNB,9.4186,69.0365,UMA,,,80,80,Vulcan Nebula,`
- Quote a field that contains commas: `"Cygnus X-1, Cyg X-1"`.
- Use the designation style of the rest of the database: `NGC 7789`,
  `Sh 2-155`, `B 150`, with a space.

After building, check that your object is under *Added* (or *Changed*) in
the comparison, and not in the *not in the database* warning.

## overrides.csv

```
Stage,Object,Field,Value,Reason
openngc,NGC 6994,Type,OPNCL,"Why, specifically"
```

- **Stage**: where to apply it. A converted source's key in
  `original/sources.json` (`openngc`, `openngc_addendum`, `sac`, `vdb`,
  `green`, `ldn`, `lbn`, `hash_pn`) changes that source before the merge; `merged`
  changes the merged data before the scrubber. For a value that comes from OpenNGC,
  use `openngc`.
- **Object**: the name as it appears at that stage (look in
  `target-lists/build/<stage>.csv` after a build).
- **Field**: any database field, or `DELETE` to remove the record. Setting
  `Object` renames it; later rows use the new name. A target renamed after
  it has shipped also goes in `renames.csv`.
- **Reason**: required. It's the only record of why.

An override that matches nothing stops the build, so a fix that a newer
source release made unnecessary gets noticed.

## The files

| File | Contents |
|---|---|
| `misc_addendum.csv` | New objects and common names for any catalogue |
| `ic_addendum.csv` | Common names for IC objects, and IC 1396A and B |
| `messier_addendum.csv` | All 110 Messier objects with positions, types and NGC cross-references, so the catalogue is complete |
| `caldwell.csv` | All 109 Caldwell objects |
| `sharpless.csv` | Sharpless (Sh 2) H II regions |
| `no-size-nebulae.csv` | Sizes for nebulae the sources give none, so the scrubber keeps them |
| `renames.csv` | Targets renamed since a database shipped: `Old,New,Database,Why`, Database the first with the new name. Never remove a row: Astryx follows it to data saved under the old name (astryx #477) |
| `exotic.csv` | Quasars, X-ray binaries and similar (catalogue Exotic) |
| `ldn_names.csv`, `lbn_names.csv` | Common names for Lynds' dark and bright nebulae: `Object,Common,SIMBAD`, SIMBAD the `NAME` identifier the build checks the name against, empty for a name imagers use with no published source. A named nebula is added whatever its size |
| `snr_optical.csv` | The supernova remnants from Green's catalogue that become targets (catalogue SNR): those Green's detailed listing says are seen optically, with its note |
| `minor_planets.csv` | Bright asteroids and the dwarf planets down to Eris (catalogue Minor Planet); positions are 0 because they move |
| `planets.csv` | The major planets, Mercury to Neptune (catalogue Planet, type PLNET); positions are 0 because they move |
| `nebula_types.csv` | The type of every nebula with published evidence: `Objects,Type,Status,Reason,Source`. It wins over every source, and the build checks it ("Nebula types" in [data-decisions.md](../../docs/data-decisions.md)) |
| `diameters.csv` | Diameters in km, for the angular size in Target Details (astryx #548): `Object,Diameter,Source,Note`, one row for each planet and minor planet. A planet's is its equatorial one, a minor planet's its mean. Leave Diameter empty, with a Note, where none is measured |
| `target-notes.md` | The imaging notes shown in Target Details as Astryx's note (astryx #530), one section per object, with what belongs in one at the top. The build checks them (`bin/target_notes.py`, which describes the format) |
| `overrides.csv` | Corrections that replace source values |
