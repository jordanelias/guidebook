#!/usr/bin/env python3
"""Apply parameter_folds.tsv to merged.json: report raw parameter names that no row matches (must be none)."""
import json, re, sys
rows = [l.rstrip("\n").split("\t") for l in open(sys.argv[2], encoding="utf8") if l.strip() and not l.startswith("#")]
raw = json.load(open(sys.argv[1]))["PAR"]
un = [n for n in raw if not any(re.search(r[3], n) for r in rows)]
print("unmatched:", len(un)); print("\n".join(un))
