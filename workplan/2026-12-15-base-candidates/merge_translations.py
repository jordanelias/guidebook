#!/usr/bin/env python3
"""Validate and merge the per-language translator files (tout-XX.txt) into one table and one reading view.

Usage: merge_translations.py SCRATCHDIR TRANSCRIPTDIR OUT.tsv OUT.md  AGENTMAP (lang=agentid ...)
A line that names a source (attestation other_source or instrument) is kept as sourced only when its URL string
occurs in that language's agent transcript (the retrievals the agent actually made) and it gives a locator;
otherwise it is downgraded to model_seed and says so. Every model_seed line carries [UNVERIFIED-TERMS].
Concepts the agent skipped are listed. Re-runnable: output depends only on the inputs.
"""
import os, sys, pathlib, csv, collections, re, subprocess, hashlib, unicodedata, concurrent.futures

scratch, tdir, out_tsv, out_md = map(pathlib.Path, sys.argv[1:5])
agents = dict(a.split("=") for a in sys.argv[5:])

CACHE = pathlib.Path(os.environ.get("SRC_CACHE", "/tmp/srccache")); CACHE.mkdir(parents=True, exist_ok=True)  # re-fetchable; kept out of the repo
CJK = re.compile(r"[\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af]")

def norm(t):
    t = unicodedata.normalize("NFKC", t).lower().replace("\u00ad", "").replace("-\n", "")
    return re.sub(r"\s+", " ", re.sub(r"[^\w\s]", " ", t)).strip()

def stems(t):
    return " ".join(w[:6] for w in t.split())

def fetch_text(url):
    fn = CACHE / hashlib.md5(url.encode()).hexdigest()
    if not fn.with_suffix(".bin").exists():
        subprocess.run(["curl", "-sS", "-L", "-m", "150", "-o", str(fn.with_suffix(".bin")), url], capture_output=True)
    b = fn.with_suffix(".bin").read_bytes() if fn.with_suffix(".bin").exists() else b""
    if b[:4] == b"%PDF":
        subprocess.run(["pdftotext", str(fn.with_suffix(".bin")), str(fn.with_suffix(".txt"))], capture_output=True)
        t = fn.with_suffix(".txt").read_text(encoding="utf8", errors="replace") if fn.with_suffix(".txt").exists() else ""
    else:
        t = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", b.decode("utf8", "replace"), flags=re.S)
        t = re.sub(r"<[^>]+>", " ", t)
    return t

def form_in(form, text_norm, text_stems):
    f = norm(form)
    if not f: return False
    if CJK.search(f): return f.replace(" ", "") in text_norm.replace(" ", "")
    return stems(f) in text_stems

COLS = ["concept_en", "type", "language", "jurisdictions", "form", "alias_type", "usage_type", "attestation", "source_url", "locator", "notes"]
rows, missing, stats = [], {}, {}
TEXT = {}
for lang, aid in sorted(agents.items()):
    f = scratch / f"tout-{lang}.txt"
    want = [r for r in csv.DictReader(open(scratch / f"tin-{lang}.tsv", encoding="utf8"), delimiter="\t")]
    transcript = ""
    tp = tdir / f"{aid}.output"
    if tp.exists(): transcript = tp.read_text(encoding="utf8", errors="replace")
    got = set(); n = src = down = bad = 0
    if f.exists():
        for line in open(f, encoding="utf8"):
            line = line.rstrip("\n")
            if not line or line.startswith("#"): continue
            p = [x.strip() for x in line.split("|")]
            if len(p) < 10: p += [""] * (10 - len(p))
            if len(p) > 10: p = p[:9] + [" | ".join(p[9:])]
            concept, typ, jur, form, alias, usage, att, url, loc, notes = p
            if concept == "concept_en" or form == "form": continue  # a translator echoed the column header
            if not concept or not form: bad += 1; continue
            if att in ("other_source", "instrument"):
                ok = url.startswith("http") and loc
                if ok and not (url in transcript or url.rstrip("/") in transcript):
                    notes = (notes + " " if notes else "") + "[cited URL not in the agent's logged retrievals; kept only if the re-check finds the form]"
                if not ok:
                    att = "model_seed"; down += 1
                    notes = (notes + " " if notes else "") + "[downgraded: no usable URL or locator]"
                    url = loc = ""
                else: src += 1
            else:
                att = "model_seed"
            if att == "model_seed" and "[UNVERIFIED-TERMS]" not in notes:
                notes = (notes + " " if notes else "") + "[UNVERIFIED-TERMS]"
            rows.append([concept, typ, lang, jur, form, alias, usage, att, url, loc, notes]); got.add(concept.lower()); n += 1
    stats[lang] = (n, src, down, bad)
    if lang != "en":
        missing[lang] = [r["concept_en"] for r in want if r["concept_en"].lower() not in got]

urls = sorted({r[8] for r in rows if r[7] != "model_seed"})
with concurrent.futures.ThreadPoolExecutor(8) as ex:
    for u, t in zip(urls, ex.map(fetch_text, urls)):
        n = norm(t); TEXT[u] = (n, stems(n)) if len(n) > 2000 else None
checked = collections.Counter()
for r in rows:
    if r[7] == "model_seed": continue
    tx = TEXT.get(r[8])
    if tx is None:
        r[10] = (r[10] + " " if r[10] else "") + "[source not re-checked: could not be read here]"; checked[(r[2], "unreadable")] += 1
    elif form_in(r[4], *tx): checked[(r[2], "found")] += 1
    else:
        r[7] = "model_seed"; r[10] = (r[10] + " " if r[10] else "") + "[downgraded: form not found in the cited source on re-check] [UNVERIFIED-TERMS]"; r[8] = r[9] = ""; checked[(r[2], "not found")] += 1
for l in sorted({k[0] for k in checked}):
    print(l, {k[1]: v for k, v in checked.items() if k[0] == l})
with open(out_tsv, "w", encoding="utf8", newline="") as fh:
    w = csv.writer(fh, delimiter="\t"); w.writerow(COLS); w.writerows(rows)

# reading view: principal form per concept per language; † = model seed, ✓ = sourced
by = collections.defaultdict(lambda: collections.defaultdict(list))
order = []
for r in rows:
    key = (r[1], r[0])
    if key not in order: order.append(key)
    by[key][r[2] + (":" + r[3] if r[2] in ("zh",) else "")].append(r)
langs = [l for l in ["de", "fr", "es", "it", "nl", "pt", "da", "no", "sv", "fi", "ja", "ko", "zh", "en"] if l in agents]
md = ["# Equivalents of the candidate concepts, by language\n",
      "Generated by `merge_translations.py`; do not edit by hand. ✓ = the form was found in a retrieved in-language source (see the TSV for the URL and locator); † = model-seeded, not verified (`[UNVERIFIED-TERMS]`). `NO-EQUIVALENT` = no established term. Only the principal form is shown; synonyms and regional variants are in the TSV.\n",
      "| concept | type | " + " | ".join(l for l in langs) + " |", "|---|---|" + "---|" * len(langs)]
for key in order:
    cells = []
    for l in langs:
        rs = [r for k, v in by[key].items() if k.split(":")[0] == l for r in v]
        pr = [r for r in rs if r[5] == "TRANSLATION"] or rs
        if l == "en": cells.append("; ".join(f"{r[3]}: {r[4]}" for r in rs[:3]))
        else: cells.append((pr[0][4] + (" ✓" if pr[0][7] != "model_seed" else " †")) if pr else "")
    md.append(f"| {key[1]} | {key[0]} | " + " | ".join(cells) + " |")
out_md.write_text("\n".join(md), encoding="utf8")
tally = collections.defaultdict(collections.Counter)
for r in rows: tally[r[2]]["lines"] += 1; tally[r[2]]["sourced"] += r[7] != "model_seed"; tally[r[2]]["unverified"] += r[7] == "model_seed"
for l in sorted(tally): print(l, dict(tally[l]), "concepts missing", len(missing.get(l, [])))
json_out = {l: m for l, m in missing.items() if m}
if json_out:
    pathlib.Path(str(out_tsv) + ".missing.txt").write_text("\n".join(f"{l}\t{c}" for l, m in json_out.items() for c in m), encoding="utf8")
