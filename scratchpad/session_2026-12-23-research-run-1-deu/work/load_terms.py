"""Write terms.py through db.py: observe, mint or adjudicate, alias, parameter or declination. Resumable: ids are kept in ids.json."""
import json, os, re, subprocess, sys
W = os.path.dirname(os.path.abspath(__file__)); R = "/home/user/guidebook"
sys.path.insert(0, W)
from terms import T, D, A, C
S = "session_2026-12-23-research-run-1-deu"
URL = {A: "https://www.baua.de/DE/Angebote/Regelwerk/ASR/pdf/ASR-V3a-2.pdf?__blob=publicationFile",
       D: "https://www.schwerhoerigen-netz.de/fileadmin/user_upload/dsb/Dokumente/Information/Service/Ratgeber/refeRATgeber3_Bueroraeume.pdf",
       C: "https://www2.hu-berlin.de/schaut-verbund/wordpress/wp-content/uploads/2024/07/01-Handreichung-zur-barrierensensiblen-Schulgestaltung.pdf"}
IDS = W + "/ids.json"; ids = json.load(open(IDS)) if os.path.exists(IDS) else {}
fails = []
def db(*a):
    p = subprocess.run([sys.executable, "scripts/db.py", *a, "--session", S], cwd=R, capture_output=True, text=True)
    if p.returncode: return None, (p.stderr or p.stdout).strip()
    m = re.search(r"\{.*\}", p.stdout, re.S)
    return json.loads(m.group(0)) if m else {}, None
def step(key, name, *a):
    d = ids.setdefault(key, {})
    if name in d: return d[name]
    out, err = db(*a)
    if err: fails.append((key, name, err[:700])); return None
    d[name] = out; json.dump(ids, open(IDS, "w"), ensure_ascii=False, indent=0); return out
def tid(x): return ids[x[1:]]["term"].get("term_id") if x.startswith("@") else x
for key, ref, phrase, loc, quote, outc, target, ex in T:
    o = step(key, "obs", "observe-term", "--ref-id", ref, "--surface-form", phrase, "--language", "DE", "--locator", loc, "--context-quote", quote)
    if not o: continue
    oid = str(o.get("observation_id") or o.get("id"))
    if outc == "NO":
        step(key, "adj", "adjudicate-term", "--observation-id", oid, "--outcome", "NOT-OURS", "--rationale", target); continue
    if outc == "EX":
        t = tid(target)
        if step(key, "adj", "adjudicate-term", "--observation-id", oid, "--outcome", "NAMES-EXISTING", "--term-id", t, "--rationale", f"The German source uses the phrase for the concept held as {t}."):
            step(key, "alias", "add-alias", "--term-id", t, "--observation-id", oid, "--alias-type", ex, "--attestation", "instrument" if ref == A else "other_source")
        continue
    a = ["add-term", "--from-observation", oid, "--canonical-en", target, "--rationale", ex["why"], "--definition", ex["definition"], "--domain", ex["domain"], "--attestation", "instrument" if ref == A else "other_source"]
    for d in ex.get("distinct", []): a += ["--distinct-from", tid(d)]
    t = step(key, "term", *a)
    if not t: continue
    t = t["term_id"]
    if outc == "NEW-P":
        step(key, "param", "add-parameter", "--term-id", t, "--quantity-kind", ex["kind"], "--quantity-kind-quote", ex["kq"], "--quantity-kind-source-url", URL[ref], "--quantity-kind-source-clause", ex["kc"], "--quantity-kind-ref-id", ref)
    else:
        step(key, "decl", "decline-parameter", "--term-id", t, "--reason", ex["decline"])
print("phrases", len(T), "fails", len(fails))
for f in fails: print(*f, sep=" | "); print()
