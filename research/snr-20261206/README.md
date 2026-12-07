# Supernova remnants, December 2026

A trial for an SNR catalogue in the target database: Green's catalogue of
Galactic supernova remnants (2024 October version), kept to the remnants
Green's detailed listing says are seen optically. The trial was adopted:
the build reads `target-lists/original/green_VII_297.dat` (this
`snrs.dat`) with `bin/process_raw_green.py`, keeping the remnants in
`manual/snr_optical.csv`, made from this trial's 95 plus G181.1+09.5. See
"SNR" in `docs/data-decisions.md`. The files here are the working.

- `raw/`: the downloads, with where and when in `SOURCES.txt`.
- `bin/convert_green.py`: the converter:
  `python3 -I bin/convert_green.py raw <database csv> .`
- `snr.csv`: the kept remnants (95) in the database's CSV format, catalogue
  SNR, type SNREM, named `SNR Glll.l+bb.b` (SIMBAD's form; Green's short
  form in Other).
- `dropped.txt`: the 215 left out, with Green's optical note where there is
  one ("Possible ..." doesn't count).
- `overlap-report.txt`: each kept remnant with Green's optical note and the
  database objects whose centre lies inside it.
