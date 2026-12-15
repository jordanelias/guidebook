#!/usr/bin/env python3
"""Dump the specification text of every Part-4 item in the prior-version guidebook files.

Reads (read-only) the three files named in SOURCES and writes one dump per source to the
directory given as argv[1]. Keeps, for each item heading, the lines up to the item's
'Retrofit cost note' field, leaving out evidence-claim lines (those opening with a filled
circle) and HTML-comment annotation lines, so that what remains is what the item *specifies*.
Re-runnable: output depends only on the inputs.  Usage: extract_item_specs.py OUTDIR
"""
import re, sys, pathlib

SOURCES = {
    "v9.0":    "versions/current/Guidebook_for_Accessible_Design_v9-0_2026-03-20.md",
    "v9prep":  "versions/8.10/Guidebook_for_Accessible_Design_v9-0-prep.md",
    "v10pre":  "_archived/parts/_archived/v10-predraft-2026-04-23/part04.md",
}
HEAD = re.compile(r"^#{2,4} ([A-K]-\d{2}[a-z]?)\s+(.*)")
STOP = re.compile(r"^\*\*(Retrofit cost note|Key citations|Cross-reference|Evidence basis)")
SKIP = re.compile(r"^(●|◐|○|⚠|<!--)")

def dump(src: str, path: str, out: pathlib.Path) -> int:
    lines = pathlib.Path(path).read_text(encoding="utf8").splitlines()
    n, keep, buf = 0, False, []
    for i, line in enumerate(lines, 1):
        m = HEAD.match(line)
        if m:
            n += 1
            buf.append(f"\n=== {src}:L{i} {m.group(1)} {m.group(2)}")
            keep = True
            continue
        if re.match(r"^#{1,3} ", line) and not m:
            keep = False
        if keep:
            if STOP.match(line):
                keep = False
                continue
            if line.strip() and not SKIP.match(line.strip()):
                buf.append(line.strip()[:420])
    out.write_text("\n".join(buf), encoding="utf8")
    return n

if __name__ == "__main__":
    outdir = pathlib.Path(sys.argv[1]); outdir.mkdir(parents=True, exist_ok=True)
    for src, p in SOURCES.items():
        print(src, dump(src, p, outdir / f"{src}.txt"), "items")
