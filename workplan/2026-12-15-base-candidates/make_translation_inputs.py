#!/usr/bin/env python3
"""Write one input file per in-scope language from concepts.tsv.

Usage: make_translation_inputs.py CONCEPTS.tsv OUTDIR
Languages and their jurisdictions come from lang_jur_map (scope_status = 'in-scope'), read-only.
A concept already in base is left out of a language's file when its term already has an alias in that language.
English is written whole: its task is regional variants only.
Re-runnable: output depends only on the inputs and the database.
"""
import sqlite3, sys, pathlib, collections, csv

root = pathlib.Path(__file__).parent.parent.parent
con = sqlite3.connect(f"file:{root/'data/guidebook.db'}?mode=ro", uri=True)
pairs = collections.defaultdict(list)
for lang, jur, role in con.execute("select language, jurisdiction, role from lang_jur_map where scope_status='in-scope' order by jurisdiction"):
    pairs[lang.lower()].append(f"{jur} ({role.lower()})")
have = collections.defaultdict(set)
for lang, term in con.execute("select distinct lower(language), term_id from term_aliases"):
    have[lang].add(term)
rows = list(csv.DictReader(open(sys.argv[1], encoding="utf8"), delimiter="\t"))
out = pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
for lang, js in sorted(pairs.items()):
    n = 0
    with open(out / f"tin-{lang}.tsv", "w", encoding="utf8") as f:
        f.write("concept_en\ttype\tin_base_now\n")
        for r in rows:
            if lang != "en" and r["in_base_now"] and r["in_base_now"] in have[lang]: continue
            f.write(f"{r['concept_en']}\t{r['type']}\t{r['in_base_now']}\n"); n += 1
    print(lang, n, "; ".join(js))
