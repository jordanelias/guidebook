"""Write rows.py through db.py: extraction, further lens links, English rendering of the claim text. Resumable: row_ids.json."""
import json, os, re, sqlite3, subprocess, sys
W = os.path.dirname(os.path.abspath(__file__)); R = "/home/user/guidebook"; sys.path.insert(0, W)
from rows import X, WHO, A, C, D
S = "session_2026-12-23-research-run-1-deu"; DB = os.environ["GUIDEBOOK_DB_PATH"]
ids = json.load(open(W + "/ids.json")); P = W + "/row_ids.json"
done = json.load(open(P)) if os.path.exists(P) else {}
norm = lambda s: re.sub(r"[\W_]", "", s.replace("\u00ad", "")).lower()
c = sqlite3.connect(f"file:{DB}?mode=ro", uri=True)
CL = {}
for ref, cid, part, para, txt in c.execute("select s.ref_id,l.clause_id,l.loc_part,l.loc_paragraph,l.clause_text from source_clauses l join source_scans s using(scan_id)"):
    CL.setdefault(ref, []).append((cid, (part or "").replace("Anhang ", "") + " " + (para or ""), norm(txt)))
HEAD = {i: f"{(a or '').replace('6, ', '')}, {n}" for i, a, n in c.execute("select clause_id,loc_section,loc_note from source_clauses")}
c.close(); fails = []
def db(*a):
    p = subprocess.run([sys.executable, "scripts/db.py", *a, "--session", S], cwd=R, capture_output=True, text=True)
    if p.returncode: return None, (p.stderr or p.stdout).strip()
    m = re.search(r"\{.*\}", p.stdout, re.S); return (json.loads(m.group(0)) if m else {}), None
def LOC(ref, h, text, ex, w=None):
    if w == "aut": return ["--source-section", HEAD[h[0]] + ": Vorschläge von Autist:innen zur barrieresensiblen Gestaltung – Ergebnis einer qualitativen Befragung"]
    if "draw" not in ex: return ["--clause-id", str(h[0])]
    return ["--locator-scheme", "section", "--loc-part", "Anhang " + h[1].split()[0], "--loc-section", text.split(":")[0], "--loc-note", f"PDF page {ex['draw']+1}, dimensioned drawing"]
lo, hi = (int(x) for x in (sys.argv[1:3] if len(sys.argv) > 2 else (0, len(X))))
for i, (ref, tgt, typ, val, unit, comp, quote, setting, who, en, ex) in enumerate(X[lo:hi], lo):
    k = f"{ref}|{tgt}|{val}|{comp}|{setting}"
    d = done.setdefault(k, {})
    text = quote.rsplit(": ", 1)[0] if "draw" in ex else quote
    hit = [x for x in CL[ref] if norm(text) in x[2]]
    if ex.get("para"): hit = [x for x in hit if x[1].endswith(ex["para"])] or hit
    if not hit: fails.append((i, "NO CLAUSE", quote[:80])); continue
    if len(hit) > 1 and not ex.get("para") and "id" not in d: print("ambiguous", i, [h[1] for h in hit][:5], quote[:60])
    if "id" not in d:
        t = ["--parameter-id", str(tgt)] if isinstance(tgt, int) else None
        if t is None and tgt.startswith("@"): t = ["--parameter-id", str(ids[tgt[1:]]["param"]["parameter_id"])]
        if t is None: x = tgt[2:]; t = ["--provision-term-id", x if x.startswith("TERM") else ids[x]["term"]["term_id"]]
        a = ["add-extraction", "--ref-id", ref, *t, "--claim-type", typ, "--claimed-value", val, "--claim-text", quote, "--setting", setting, "--jurisdiction", "DEU",
             *LOC(ref, hit[0], text, ex, who[0]), "--extraction-method", "full-read", "--figure-role", ex.get("role", "claim"), "--measurement-paradigm", "stated_unmeasured", "--device-class", "not_device_scoped",
             "--root-type", ex.get("root", "participatory_finding" if ref == C else "committee_assertion"), "--root-ref-id", ref]
        if t[0] == "--parameter-id": a += ["--extraction-status", "verified"]
        if unit: a += ["--claimed-unit", unit]
        if comp and ex.get("role") != "condition": a += ["--comparator", comp]
        if comp and ex.get("role") == "condition" : a += ["--notes", f"The condition reads: {comp} {val} {unit}."]
        if ex.get("written"): a += ["--value-as-written", ex["written"]]
        if ex.get("contested"): a += ["--contested", "1"]
        if "draw" in ex: a += ["--verbatim-exempt", f"the figure stands only in the drawing; read from the page render efd0b35345a96a8b.p{ex['draw']:04d}.png (PDF page {ex['draw']+1})"]
        idn, icf, bt = WHO[who[0]]
        a += (["--identity", idn] if idn else []) + [y for z in icf for y in ("--icf", z)] + [y for z in ex["needs"] for y in ("--needs", z)]
        if who[0] == "aut": a += ["--lens-basis", "heading", "--lens-basis-text", "Vorschläge von Autist:innen"]
        else: a += ["--lens-basis", "named_in_text", "--lens-basis-text", bt]
        if "echo" in ex: a += ["--echo-of", ex["echo"]]
        if "rel" in ex:
            r, l, kd, st, q = ex["rel"]; a += ["--relation", r, "--to-label", l, "--to-kind", kd, "--stated", st, "--quote", q]
        else: a += ["--relation", "none"]
        out, err = db(*a)
        if err: fails.append((i, k[:90], err[:600])); continue
        d["id"] = out.get("extraction_id") or out.get("id"); d["n"] = i; d["tag"] = ex.get("id"); json.dump(done, open(P, "w"), ensure_ascii=False, indent=0)
    seen = set([WHO[who[0]][0], *WHO[who[0]][1]])
    for w in who[1:]:
        idn, icf, bt = WHO[w]
        for flag, code in [("--identity", idn)] + [("--icf", z) for z in icf]:
            if not code or code in seen: continue
            seen.add(code)
            if code in d.get("links", []): continue
            out, err = db("add-lens-link", "--extraction-id", str(d["id"]), flag, code, "--basis", "named_in_text", "--basis-text", bt)
            if err: fails.append((i, "LINK " + code, err[:400])); continue
            d.setdefault("links", []).append(code); json.dump(done, open(P, "w"), ensure_ascii=False, indent=0)
    if "tr" not in d:
        # a refiled row keeps the English a second instance already passed for the same German
        q = sqlite3.connect(f"file:{DB}?mode=ro", uri=True).execute("select t.translated_text from translations t join source_value_extractions x on x.extraction_id=t.source_row_key where t.source_table='source_value_extractions' and t.source_column='claim_text' and t.status='reviewed' and x.claim_text=? order by t.translation_id desc", (quote,)).fetchone()
        en = q[0] if q else en
        out, err = db("record-translation", "--source-table", "source_value_extractions", "--source-column", "claim_text", "--source-row-id", str(d["id"]), "--target-language", "EN", "--stage", "judgment", "--text", en, "--translator-kind", "model", "--translator-name", "claude-opus-5-6")
        if err: fails.append((i, "TR", err[:500])); continue
        d["tr"] = out.get("translation_id"); json.dump(done, open(P, "w"), ensure_ascii=False, indent=0)
print("rows", hi - lo, "fails", len(fails))
for f in fails: print(*f, sep=" | ")
