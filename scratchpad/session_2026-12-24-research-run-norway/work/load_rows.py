"""Write rows_a.py, rows_b.py and rows_c.py through db.py: the figure or provision, its groups, the English rendering. Resumable: row_ids.json."""
from lib import *
import rows_a, rows_b, rows_c
terms = json.load(open(W + "/term_ids.json")); r = Run("row_ids")
eid = lambda tag: (r.d.get(tag) or {}).get("extraction_id")
HA = "Title: Experiencing visual impairment in a lifetime home: an interpretative phenomenological inquiry"
MOB = ("MOB", "context", None, "The booklet says that its details rest on the experience of members who use manual and powered wheelchairs, and that the wheelchair sets the space and the heights of controls")
SEE = ("BLIND", "context", None, "Contrast, light and plain signs serve first those who see little; the booklet names no group here and says that colour, contrast and intelligible surroundings are required besides the wheelchair's space")
NOBODY = (None, "context", None, "Scent and harmful substances trouble people with asthma or allergy, for whom the register holds no identity; the booklet names no group")
DEAF = ("DEAF", "context", None, "The guide is the Norwegian Association of the Deaf's advice on what deaf and hard-of-hearing people need")
WHO = {**{t: SEE for t in ("contrast", "light", "doorseen", "sign", "locksign")}, "health": NOBODY, "soap": NOBODY}
def named(q, words, d):
    for w in words:
        m = re.search(r"\w*" + w + r"\w*", q, re.I)
        if m: return (d[0], "named_in_text", m[0], None)
    return d
def tgt(t):
    if isinstance(t, int): return ["--parameter-id", t]
    if t[0] == "@": return ["--parameter-id", terms[t[1:] + ".param"]["parameter_id"]]
    return ["--provision-term-id", t if t.startswith("TERM") else terms[t[2:] + ".term"]["term_id"]]
def write(tag, ref, jur, t, typ, val, unit, comp, aw, quote, sec, setting, who, icf, needs, en, ex, root, para):
    t = tgt(t); root = ex.get("root", root); val = ex.get("value", val); idn, basis, bt, why = who
    if aw == "DRAWING":
        aw = None; setting += " (figure read on the drawing)"
        if tag == "b.drawrails": ex = {**ex, "note": "The measure stands only in a drawing; read on the persisted render of PDF page 4 (00950201a9d5d0aa.p0003.png)"}
    a = ["add-extraction", "--ref-id", ref, *t, "--claim-type", typ, "--claimed-value", val, "--claim-text", quote, "--setting", setting, "--jurisdiction", jur, "--extraction-method", "full-read", "--figure-role", ex.get("role", "claim"), "--measurement-paradigm", para, "--device-class", "not_device_scoped", "--root-type", root, "--source-section", sec]
    if root != "untraced": a += ["--root-ref-id", ref]
    if t[0] == "--parameter-id": a += ["--extraction-status", "verified"]
    for f, v in (("--claimed-unit", unit), ("--comparator", comp), ("--value-as-written", aw), ("--echo-of", ex.get("echo")), ("--identity", idn), ("--notes", ex.get("note"))):
        if v: a += [f, v]
    a += [y for z in icf or [] for y in ("--icf", z)] + [y for z in needs for y in ("--needs", z)] + ["--lens-basis", basis, "--lens-basis-text", bt or (val if typ == "qualitative" else quote)]
    if why: a += ["--lens-basis-reason", why]
    if ex.get("harm"): a += ["--harm-finding", "--relation", "insufficient", "--to-label", ex["harm"], "--to-kind", ex.get("kind", "own_sample"), "--stated", "named" if ex.get("named") else "unnamed", "--quote", quote]
    elif ex.get("exceeds"): a += ["--relation", "exceeds", "--to-label", ex["exceeds"], "--to-kind", "standard", "--stated", "inferred", "--quote", quote]
    else: a += ["--relation", "none"]
    if r(tag, *a) and en: r(tag + ".tr", "record-translation", "--source-table", "source_value_extractions", "--source-column", "claim_text", "--source-row-id", eid(tag), "--target-language", "EN", "--stage", "judgment", "--text", en, "--translator-kind", "model", "--translator-name", "claude-opus-5-6")
def main(which="abc"):
    if "a" in which:
        for tag, t, val, q, sec, pg, setting, icf, needs, ex in rows_a.X:
            write("a." + tag, "REF-01105", "GBR", t, "qualitative", val, None, None, None, q, f"{HA}; {sec}, printed p. {pg + 44} (PDF p. {pg})", setting, ("BLIND", "heading", "visual impairment", None), icf, needs, None, {"role": "finding", **ex}, "participatory_finding", "stated_unmeasured")
    if "b" in which:
        for tag, t, typ, val, unit, comp, aw, q, sec, pg, setting, icf, needs, en, ex in rows_b.X:
            write("b." + tag, "REF-01156", "NOR", t, typ, val, unit, comp, aw, q, f"{sec}, p. {pg} (PDF p. {pg})", setting, WHO.get(tag) or named(q, ["rullestol"], MOB), icf, needs, en, ex, "committee_assertion", "stated_unmeasured")
    if "c" in which:
        for tag, t, val, q, sec, pg, setting, icf, needs, en, ex in rows_c.X:
            write("c." + tag, "REF-01155", "NOR", t, "qualitative", val, None, None, None, q, f"{sec}, p. {pg} (PDF p. {pg})", setting, named(q, ["høreapparat", "tegnspråk", "døve"], DEAF), icf, needs, en, ex, "committee_assertion", "stated_unmeasured")
    r.end()
if __name__ == "__main__": main(sys.argv[1] if len(sys.argv) > 1 else "abc")
