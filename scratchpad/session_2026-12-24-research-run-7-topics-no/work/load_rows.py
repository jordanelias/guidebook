"""Write rows_a.py, rows_g.py and rows_t.py through db.py: the figure or provision, its groups, the English rendering, and what holds only under a condition. Resumable: row_ids.json."""
from lib import *
import rows_a, rows_g, rows_t
from quotes import where
terms = json.load(open(W + "/term_ids.json")); r = Run("row_ids")
eid = lambda tag: (r.d.get(tag) or {}).get("extraction_id")
TI = {"a": "Title: Spatial Cognition of the Visually Impaired: A Case Study in a Familiar Environment", "g": "Title: Bruk av rullestol og rullator ved stigningsforhold utendørs, åpning og lukking av dør i bolig, plassbehov for å kunne snu en rullestol innendørs i bolig", "t": "Title: Lydkvalitet i bolig - Hvordan påvirker lydkvalitet i bolig personer med hørselsproblemer?"}
WHO = {"a": ("BLIND", "Visually Impaired", ["visually impaired"]), "g": ("MOB", "rullestol", ["rullestol", "rullator"]), "t": ("DEAF", "hørselsproblemer", ["hørselsproblemer", "hørselstap", "hørselshemmet"])}
REF = {"a": ("REF-01106", "CHN"), "g": ("REF-01161", "NOR"), "t": ("REF-01162", "NOR")}
def write(s, tag, t, typ, val, unit, comp, q, sec, setting, icf, needs, dev, para, en, ex):
    ref, jur = REF[s]; key = f"{s}.{tag}"; root = ex.get("root", "participatory_finding" if s == "t" else "measurement_primary"); w = where(ref, q)
    a = ["add-extraction", "--ref-id", ref, *(["--parameter-id", t] if isinstance(t, int) else ["--provision-term-id", t if t.startswith("TERM") else terms[t[2:] + ".term"]["term_id"]]), "--claim-type", typ, "--claimed-value", val, "--claim-text", q, "--setting", setting, "--jurisdiction", ex.get("jur", jur), "--extraction-method", "full-read", "--figure-role", ex.get("role", "claim"), "--measurement-paradigm", ex.get("para", para), "--device-class", dev, "--root-type", root, "--source-section", f"{TI[s]}; {sec}" + (", " + w if w else "")]
    if root != "untraced": a += ["--root-ref-id", ref]
    if isinstance(t, int): a += ["--extraction-status", "verified"]
    for f, v in (("--claimed-unit", unit), ("--comparator", comp), ("--echo-of", ex.get("echo"))):
        if v: a += [f, v]
    idn, hd, words = WHO[s]; m = next((m for z in words for m in [re.search(r"\w*" + z + r"\w*", q, re.I)] if m), None)
    if ex.get("who") == "nobody": lens = ["--lens-basis", "context", "--lens-basis-text", val, "--lens-basis-reason", "Dust and fibres trouble people with an allergy, whom the report names in the next sentence and for whom the register holds no identity"]
    else: lens = ["--identity", idn, "--lens-basis", "named_in_text" if m else "heading", "--lens-basis-text", m[0] if m else hd]
    a += [y for z in icf or [] for y in ("--icf", z)] + [y for z in needs for y in ("--needs", z)] + lens
    if ex.get("harm"): a += ["--harm-finding", "--relation", "insufficient", "--to-label", ex["harm"], "--to-kind", ex["kind"], "--stated", "named" if ex.get("named") else "unnamed", "--quote", q]
    else: a += ["--relation", "none"]
    if r(key, *a) and en: r(key + ".tr", "record-translation", "--source-table", "source_value_extractions", "--source-column", "claim_text", "--source-row-id", eid(key), "--target-language", "EN", "--stage", "judgment", "--text", en, "--translator-kind", "model", "--translator-name", "claude-opus-5-6")
def cond(f, t, q): 
    if eid("g." + f) and eid("g." + t): r(f"c {f} {t}", "relate-extraction", "--from", eid("g." + f), "--to-extraction", eid("g." + t), "--relation", "condition_on", "--stated", "named", "--quote", q)
def main():
    for tag, t, typ, v, u, c, q, sec, se, icf, nd, ex in rows_a.X: write("a", tag, t, typ, v, u, c, q, sec, se, icf, nd, "not_device_scoped", "stated_unmeasured", None, ex)
    for tag, t, typ, v, u, c, q, sec, se, icf, nd, dev, para, en, ex in rows_g.X: write("g", tag, t, typ, v, u, c, q, sec, se, icf, nd, dev, para, en, ex)
    for tag, t, typ, v, u, c, q, sec, se, icf, nd, en, ex in rows_t.X: write("t", tag, t, typ, v, u, c, q, sec, se, icf, nd, "not_device_scoped", "stated_unmeasured", en, ex)
    for f, t, q in (("within", "rise100", rows_g.KR), ("within12", "rise100", rows_g.KR), ("equal", "run24", rows_g.EQ)): cond(f, t, q)
    r.end()
if __name__ == "__main__": main()
