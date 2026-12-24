#!/usr/bin/env python3
"""Compare the type of every nebula in the database with the specialist catalogues.

Python 3 standard library only. Reads the repo's own files and writes nothing but
the CSV named by the last argument (default: catalogue-comparison.csv beside bin/).

    python3 bin/compare_catalogues.py [output.csv]

One line per nebula: twins (same Group) are one nebula. Tolerances are the
constants below; they are described in ../README.md.
"""
import csv, math, os, re, sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
ORIG = os.path.join(ROOT, "target-lists", "original")
DATABASE = os.path.join(ROOT, "src", "data", "astryx-targets-1797702593.csv")

SIZE_FACTOR = 3.0      # same object only if the largest dimensions agree within this factor
SEP_FRACTION = 0.5     # ... and the centres lie within this fraction of the smaller object's diameter
SEP_MIN = 1.0          # arcmin: positions are never trusted to better than this
SEP_NOSIZE = 1.5       # arcmin: Magakian gives no sizes; the star must be this close to the centre
MAX_NOSIZE = 15.0      # arcmin: ... and the target no larger than this

NEBULA = {"BRTNB", "REFNB", "CL+NB"}
KINDS = {"PLNNB", "SNREM"}
CROSS_CATALOGUES = {"NGC", "IC", "M", "C", "Sh", "vdB", "LBN", "RCW", "Ced", "DG", "Abell"}


def num(s):
    try:
        return float(s)
    except (TypeError, ValueError):
        return None


def sep(ra1, de1, ra2, de2):
    """Separation in arcmin; all arguments in degrees."""
    a1, d1, a2, d2 = map(math.radians, (ra1, de1, ra2, de2))
    h = math.sin((d2 - d1) / 2) ** 2 + math.cos(d1) * math.cos(d2) * math.sin((a2 - a1) / 2) ** 2
    return math.degrees(2 * math.asin(min(1, math.sqrt(h)))) * 60


def norm(name):
    """'NGC1435', 'NGC 1435' and 'NGC 01435' compare equal; so do 'Sh2-101', 'Sh 2-101'."""
    n = re.sub(r"\s+", " ", name.strip())
    n = re.sub(r"^Sh ?2[- ]", "Sh 2-", n)
    m = re.match(r"^([A-Za-z]+) ?0*(\d.*)$", n)
    return (m.group(1) + " " + m.group(2)) if m and not n.startswith("Sh 2-") else n


def vizier(path):
    """Rows of a VizieR TSV as dicts."""
    lines = [l.rstrip("\n") for l in open(path, encoding="utf-8", errors="replace")]
    body = [l for l in lines if l and not l.startswith("#")]
    head = body[0].split("\t")
    return [dict(zip(head, [c.strip() for c in l.split("\t")])) for l in body[3:]]


def same_object(s, small, large):
    if not small or not large:
        return False
    lo, hi = sorted((small, large))
    return hi / lo <= SIZE_FACTOR and s <= max(SEP_MIN, SEP_FRACTION * lo)


def load_magakian():
    out = []
    for r in vizier(os.path.join(ORIG, "magakian_J_AA_399_141.tsv")):
        ids = set()
        for part in re.split(r"[,;]", r.get("NGC/IC", "")):
            p = part.strip()
            if "?" in p:                       # Magakian's own doubt
                continue
            m = re.match(r"^(IC|I|NGC|N)\s*(\d+)$", p)
            if m:
                ids.add(("IC " if m.group(1).startswith("I") else "NGC ") + str(int(m.group(2))))
        for key, pre in (("VdB", "vdB"), ("DG", "DG"), ("DG2", "DG")):
            m = re.match(r"^(\d+)", r.get(key, ""))
            if m:
                ids.add(f"{pre} {int(m.group(1))}")
        if re.match(r"^\d+$", r.get("Ced", "")):
            ids.add("Ced " + r["Ced"])
        for m in re.finditer(r"\bSh ?2?-?(\d+)(\?)?", r.get("Other", "")):
            if not m.group(2):
                ids.add("Sh 2-" + m.group(1))
        out.append(dict(seq=r["Seq"], ra=float(r["_RAJ2000"]), de=float(r["_DEJ2000"]), ids=ids,
                        cls=r["Class"], note=r.get("Comments", "")))
    return out


def load_vdb():
    out = {}
    for r in vizier(os.path.join(ORIG, "vdb_VII_21.tsv")):
        rad = max(num(r["BRadMax"]) or 0, num(r["RRadMax"]) or 0)
        out[f"vdB {int(r['VdB'])}"] = dict(ra=float(r["_RAJ2000"]), de=float(r["_DEJ2000"]), size=2 * rad,
                                           color=r["Color"], sp=r["SpType"], type=r["Type"],
                                           blue=r["BRadMax"], red=r["RRadMax"])
    return out


def load_green():
    out = []
    for l in open(os.path.join(ORIG, "green_VII_297.dat"), encoding="latin-1"):
        m = re.match(r"^(G\S+)\s+(\d+) (\d+) (\d+)\s+([+-]\d+) (\d+)\s+(.*)$", l)
        if not m:
            raise SystemExit("Green: cannot read line: " + l)
        ra = 15 * (int(m[2]) + int(m[3]) / 60 + int(m[4]) / 3600)
        de = (abs(int(m[5])) + int(m[6]) / 60) * (-1 if m[5].startswith("-") else 1)
        sizes = [float(x) for x in re.findall(r"\d+\.?\d*", l[27:38])]
        if not sizes:
            raise SystemExit("Green: no size: " + l)
        out.append(dict(name="SNR " + m[1], ra=ra, de=de, size=max(sizes), rest=l.rstrip()))
    return out


def load_hash():
    out = {}
    for r in csv.DictReader(open(os.path.join(ORIG, "hash_pn.csv"), encoding="utf-8")):
        size = max(num(r["MajDiam"]) or 0, num(r["MinDiam"]) or 0) / 60
        e = out.setdefault(r["idPNMain"], dict(name=r["Name"], png=r["PNG"], stat=r["PNstat"],
                                               ra=float(r["DRAJ2000"]), de=float(r["DDECJ2000"]), size=size))
        e["size"] = max(e["size"], size)
    return list(out.values())


def load_openngc():
    out = {}
    for f in ("openngc.txt", "openngc_addendum.txt"):
        for r in csv.DictReader(open(os.path.join(ORIG, f), encoding="utf-8"), delimiter=";"):
            m = re.match(r"^(NGC|IC|M|C)0*(\d+)(.*)$", r["Name"])
            if m:
                key = f"{m[1]} {m[2]}{m[3]}"
                out[key] = (r["Type"], (r.get("NED notes") or "") + " " + (r.get("OpenNGC notes") or ""))
    return out


def load_sac():
    out = {}
    with open(os.path.join(ORIG, "SAC_DeepSky_Ver81_Fence.TXT"), encoding="latin-1") as fh:
        for l in fh:
            c = [x.strip().strip("~").strip() for x in l.split("|")]
            c = [x for x in c]
            if len(c) > 5:
                cells = c[1:] if c[0] == "" else c
                out[norm(cells[0])] = cells[2]
    return out


def main():
    dest = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "catalogue-comparison.csv")
    rows = list(csv.DictReader(open(DATABASE, encoding="utf-8")))
    groups = defaultdict(list)
    for r in rows:
        groups[r["Group"] or r["Object"]].append(r)
    mag, vdb, green, hashpn, ngc, sac = (load_magakian(), load_vdb(), load_green(), load_hash(),
                                         load_openngc(), load_sac())
    lbn_simbad = {}
    for r in csv.DictReader(open(os.path.join(ORIG, "simbad_lbn_positions.tsv"), encoding="utf-8"), delimiter="\t"):
        lbn_simbad[norm(r["lbn"])] = r["otype"]
    galaxies = [r for r in rows if r["Type"] == "GALXY" and r["Catalogue"] in ("NGC", "IC", "Messier")
                and (num(r["Size_max"]) or 0) >= 15]
    out = []
    n_rows = 0
    for g in sorted(groups):
        members = groups[g]
        types = sorted({r["Type"] for r in members})
        in_scope = bool(NEBULA & set(types))
        other_kind = bool(KINDS & set(types)) and not in_scope
        if not in_scope and not other_kind:
            continue
        if in_scope:
            n_rows += len(members)
        lead = next((r for r in members if r["Object"] == g), members[0])
        ra, de = float(lead["RA"]) * 15, float(lead["Dec"])
        names = {r["Object"] for r in members}
        allnames = set(names)
        for r in members:
            allnames |= {x.strip() for x in r["Other"].split(",") if x.strip()}
        keys = {norm(x) for x in allnames}
        xkeys = {k for k in keys if k.split(" ")[0] in CROSS_CATALOGUES}
        sizes = [num(r["Size_max"]) or 0 for r in members]
        size = num(lead["Size_max"]) or max(sizes)
        common = []
        for r in members:
            for c in r["Common"].split(","):
                if c.strip() and c.strip() not in common:
                    common.append(c.strip())
        reflection, near_ref = [], []
        for m in mag:
            s = sep(ra, de, m["ra"], m["de"])
            by_name = m["ids"] & xkeys
            if by_name and s <= max(30, size):
                reflection.append(f"Magakian {m['seq']} [{m['cls']}] by name {'/'.join(sorted(by_name))}"
                                  + (f" ({m['note']})" if m["note"] else ""))
            elif s <= SEP_NOSIZE and size <= MAX_NOSIZE:
                reflection.append(f"Magakian {m['seq']} [{m['cls']}] by position {s:.1f}'"
                                  + (f" ({m['note']})" if m["note"] else ""))
            elif s <= size / 2:
                near_ref.append(f"Magakian {m['seq']}")
        for name, v in vdb.items():
            s = sep(ra, de, v["ra"], v["de"])
            how = None
            if name in keys:
                how = "by name"
            elif same_object(s, size, v["size"]):
                how = f"by position {s:.1f}'"
            if how:
                reflection.append(f"{name} {how} (colour {v['color'] or '-'}, star {v['sp'] or '-'}, "
                                  f"radius blue {v['blue'] or '-'} red {v['red'] or '-'})")
            elif s <= size / 2:
                near_ref.append(name)
        pn, snr = [], []
        for h in hashpn:
            s = sep(ra, de, h["ra"], h["de"])
            if s > max(60, size):
                continue
            hn = norm(re.sub(r"^A66 ", "Abell ", re.sub(r"^PN ", "", h["name"])))
            if ("PN G" + h["png"]) in allnames or hn in keys:
                pn.append(f"HASH {h['stat']} {h['name']} PN G{h['png']} by name")
            elif any(same_object(s, z, h["size"]) for z in set(sizes) if z):
                pn.append(f"HASH {h['stat']} {h['name']} PN G{h['png']} by position {s:.1f}'")
        for x in green:
            s = sep(ra, de, x["ra"], x["de"])
            if x["name"] in names or x["name"] in allnames:
                snr.append(f"{x['name']} by name")
            elif any(same_object(s, z, x["size"]) for z in set(sizes) if z):
                snr.append(f"{x['name']} by position {s:.1f}'")
        wr = sorted(x for x in allnames if re.match(r"^WR \d+", x))
        og = [f"{k}:{ngc[k][0]}" for k in sorted(xkeys) if k in ngc and ngc[k][0] != "Dup"]
        sc = [f"{k}:{sac[k]}" for k in sorted(keys) if k in sac and sac[k]]
        sl = [f"{k}:{lbn_simbad[k]}" for k in sorted(keys) if k in lbn_simbad]
        host = [r["Object"] for r in galaxies
                if sep(ra, de, float(r["RA"]) * 15, float(r["Dec"])) < (num(r["Size_max"]) or 0) / 2]
        out.append(dict(
            nebula=g, designations="; ".join(sorted(names)), other="; ".join(sorted(allnames - names)),
            common=", ".join(common), types="/".join(types),
            ra=f"{ra:.4f}", dec=f"{de:.4f}", size=f"{size:g}", constellation=lead["Const"],
            green=" | ".join(snr), hash=" | ".join(pn), reflection=" | ".join(reflection),
            wolf_rayet=", ".join(wr), wise="NOT AVAILABLE",
            openngc=", ".join(og), sac=", ".join(sc), simbad_lbn=", ".join(sl),
            contains_reflection=", ".join(near_ref[:12]), in_field_of_galaxy=", ".join(host)))
    with open(dest, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(out[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(out)
    scope = [o for o in out if NEBULA & set(o["types"].split("/"))]
    print(f"{n_rows} rows in {len(scope)} nebulae; plus {len(out) - len(scope)} PLNNB/SNREM only")


if __name__ == "__main__":
    main()
