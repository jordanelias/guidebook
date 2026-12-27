"""The faults the second readers found: rows withdrawn to be written again, settings and groups put right. Resumable: fix1_ids.json, row_ids_*.json."""
from lib import *
import sqlite3
r = Run("fix1_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True); X = "source_value_extractions"
AG = {"A": "b24 b26 b29 b37", "B": "c29 c30 c38 d3.1 d3.2 d15 d19 d41", "C": "f25.1 f25.2 g7 h8 h18 h33 h34 h36", "D": "s1 s2 s6 s7 s8 s9 s13 s15 s18 s21 s22 s25 s27 s30 s34 t1 t2 t3", "E": "u9 v7.1 v7.2 v25 w4 w10 w11"}
IDS = {}
for f, tags in AG.items():
    p = f"{W}/row_ids_{f}.json"; d = json.load(open(p)); IDS[f] = d
    for t in tags.split():
        k = f"x{f}{t}"
        if k not in r.d and t in d and r(k, "retire-extraction", "--extraction-id", d[t]["extraction_id"], "--reason", "A second reader found a fault that is not mended in place (value, role, subject, harm mark or groups); written again"):
            for q in [z for z in d if z == t or z.startswith(t + ".") and not z[len(t) + 1:].isdigit()]: d["withdrawn " + q] = d.pop(q)
    json.dump(d, open(p, "w"), ensure_ascii=False, indent=0)
# settings: the rows file holds the new words; every stored setting that differs from it is put right
import importlib, runpy
def settings():
    src = open(W + "/load.py", encoding="utf8").read(); ns = {}
    a = src.index("AB = dict"); b = src.index("def sp(t)"); exec("import re, os, json\n" + src[a:b], ns); PH = ns["PH"]; ab = lambda t: re.sub(r"\{(\w+)\}", lambda m: PH[m[1]], t)
    for f in "ABCDE":
        d = json.load(open(f"{W}/row_ids_{f}.json"))
        for blk in re.split(r"\n\s*\n", open(f"{W}/rows_{f}.txt", encoding="utf8").read().strip()):
            ls = [l for l in ab(blk).split("\n") if l.strip()]; tag = ls[0][1:].split()[0]; C = [l[2:].strip() for l in ls if l[0] == "C"][0]; Ss = [re.split(r"\s§(?!:)", l[2:]) for l in ls if l[0] == "S"]
            for n, s in enumerate(Ss, 1):
                s = [x.strip() for x in s]; t = tag if len(Ss) == 1 else f"{tag}.{n}"; suf = (s[1:] + [""] * 5)[4]; want = C + (f"; {suf}" if suf else "")
                if t in d: yield t, f, d[t]["extraction_id"], want
for t, f, i, want in list(settings()):
    have = c.execute(f"select setting from {X} where extraction_id=? and retired_at is null", (i,)).fetchone()
    if have and have[0] != want: print("setting", f, t, i); r(f"s{i}", "correct-cell", "--table", X, "--row", i, "--set", "setting=" + want, "--reason", "The second reader found a condition of the source left out")
I = lambda f, t: IDS[f][t]["extraction_id"]
def link(i, flag, code, text, why, ref): r(f"l{i}{code}", "add-lens-link", "--extraction-id", i, flag, code, "--basis", "context", "--basis-text", text, "--basis-reason", why, *(["--connection-ref", ref] if ref else []))
link(I("A", "a19"), "--needs", "A-STIMULUS", "uden for mange stimuli", "Too many stimuli are what the calm place is to keep out", "REF-01270"); link(I("A", "a19"), "--identity", "NDV", "uden for mange stimuli", "Too many stimuli are what the calm place is to keep out", "REF-01270")
link(I("B", "d38"), "--icf", "d450", "dårligt gående", "The next sentence names people who walk badly, who may feel unsafe there", "REF-01270")
link(I("E", "w2"), "--icf", "b250–b279", "nedsat følelse i fødderne", "Paving to be felt by the feet does not reach these people", None)
r("dev", "amend-extraction", "--extraction-id", I("E", "u5"), "--field", "device_class", "--value", "not_device_scoped", "--reason", "The second reader: the passage names no cane")
r.end()
