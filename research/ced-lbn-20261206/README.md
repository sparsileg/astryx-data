# Ced and LBN, December 2026 (parked)

The trial that led to the vdB catalogue (database 1796533372), kept for when
Ced is taken up again. The build doesn't use anything here.

- `raw/`: the VizieR and SIMBAD downloads, with how and when each was
  fetched in `SOURCES.txt`. Ced is VII/231 (with its notes), LBN VII/9.
  The vdB, Magakian and boundaries files are the same as those in
  `target-lists/original/`, which the build uses.
- `bin/convert_catalogues.py`: the trial converter. It turns vdB and Ced
  into the database's CSV format, fills Ced's sizes from SIMBAD, LBN or a
  database twin, and reports the overlap with the installed database:
  `python3 -I bin/convert_catalogues.py raw <database csv> <out dir>`.
- `ced.csv`, `vdb.csv`, `fill-report.txt`, `overlap-report.txt`: its
  output from that run. The vdB in the database comes from
  `target-lists/bin/process_raw_vdb.py`, not from this `vdb.csv`.

Why Ced and LBN were left out: "vdB" in
[docs/data-decisions.md](../../docs/data-decisions.md).
