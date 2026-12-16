#!/usr/bin/env python3
"""Merge the readers' record files (EL/PAR/PRV/MTH/SP lines) into one table per record type.

Usage: merge_readings.py OUT.json READING1.txt [READING2.txt ...]
Names are folded to lower case with spaces collapsed; an `=TERM-nnn` suffix is kept as `term_id`.
Nothing is judged here: a name that two readers spell differently stays two rows for the curator to merge.
Re-runnable: output depends only on the inputs.
"""
import json, re, sys, collections

def split(line):
    return [p.strip() for p in line.split("|")]

def name_term(raw):
    m = re.search(r"\s*=\s*(TERM-\d+)\s*$", raw)
    n = raw[:m.start()] if m else raw
    return re.sub(r"\s+", " ", n.strip().lower()), (m.group(1) if m else None)

def main(out, files):
    EL = collections.defaultdict(lambda: {"domains": set(), "src": set(), "term_id": None})
    PAR = collections.defaultdict(lambda: {"kinds": set(), "elements": set(), "src": set(), "term_id": None})
    PRV = collections.defaultdict(lambda: {"elements": set(), "src": set()})
    MTH = collections.defaultdict(lambda: {"src": set()})
    SP = collections.defaultdict(lambda: {"kinds": set(), "src": set()})
    notes = collections.defaultdict(list)
    for f in files:
        src = None
        for line in open(f, encoding="utf8"):
            line = line.rstrip("\n")
            if line.startswith("SRC "):
                src = line[4:].strip(); continue
            if "|" not in line: continue
            p = split(line); tag = p[0]
            if tag == "EL":
                n, t = name_term(p[1]); r = EL[n]; r["src"].add(src); r["term_id"] = r["term_id"] or t
                if len(p) > 2 and p[2]: r["domains"].add(p[2])
            elif tag == "PAR":
                n, t = name_term(p[1]); r = PAR[n]; r["src"].add(src); r["term_id"] = r["term_id"] or t
                if len(p) > 2 and p[2]: r["kinds"].add(p[2])
                if len(p) > 3:
                    for e in p[3].split(","):
                        e = name_term(e)[0]
                        if e: r["elements"].add(e)
            elif tag == "PRV":
                n, _ = name_term(p[1]); r = PRV[n]; r["src"].add(src)
                if len(p) > 2:
                    for e in p[2].split(","):
                        e = name_term(e)[0]
                        if e: r["elements"].add(e)
            elif tag == "MTH":
                MTH[name_term(p[1])[0]]["src"].add(src)
            elif tag == "SP":
                r = SP[name_term(p[1])[0]]; r["src"].add(src)
                if len(p) > 2 and p[2]: r["kinds"].add(p[2])
            elif tag == "NOTE":
                notes[src].append(p[1] if len(p) > 1 else "")
    ser = lambda d: {k: {kk: (sorted(vv) if isinstance(vv, set) else vv) for kk, vv in v.items()} for k, v in sorted(d.items())}
    json.dump({"EL": ser(EL), "PAR": ser(PAR), "PRV": ser(PRV), "MTH": ser(MTH), "SP": ser(SP), "NOTES": notes},
              open(out, "w", encoding="utf8"), ensure_ascii=False, indent=1)
    print({k: len(v) for k, v in dict(EL=EL, PAR=PAR, PRV=PRV, MTH=MTH, SP=SP).items()})

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
