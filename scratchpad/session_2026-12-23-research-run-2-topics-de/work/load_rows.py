"""Write rows.py through db.py: the figure or provision, further groups, relations, the English rendering. Resumable: row_ids.json. Arguments: first and last row."""
import sys
from lib import *
import rows
if len(sys.argv) > 1 and sys.argv[1] == "repair": import repair_rows; rows.X = repair_rows.X; sys.argv.pop(1)
from rows import X, WHO, S1, I1, B1
terms = json.load(open(W + "/term_ids.json")); r = Run("row_ids"); NAME = "claude-opus-5-6"; hold = []
lo, hi = (int(x) for x in sys.argv[1:3]) if len(sys.argv) > 2 else (0, len(X))
eid = lambda tag: (r.d.get(tag) or {}).get("extraction_id") or (r.d.get(tag) or {}).get("id")
for tag, ref, tgt, typ, val, unit, comp, quote, sec, setting, who, icf, needs, en, ex in X[lo:hi]:
    if isinstance(tgt, int): t = ["--parameter-id", tgt]
    elif tgt[0] == "@": t = ["--parameter-id", terms[tgt[1:] + ".param"]["parameter_id"]]
    else: t = ["--provision-term-id", tgt[2:] if tgt.startswith("V:TERM") else terms[tgt[2:] + ".term"]["term_id"]]
    text = ex.get("text2", quote); idn, basis, bt, why = WHO[who]
    a = ["add-extraction", "--ref-id", ref, *t, "--claim-type", typ, "--claimed-value", ex.get("val", val), "--claim-text", text, "--source-section", sec, "--setting", setting, "--jurisdiction", "DEU", "--extraction-method", "full-read",
         "--figure-role", ex.get("role", "claim"), "--measurement-paradigm", ex.get("para", "stated_unmeasured"), "--device-class", ex.get("dev", "not_device_scoped"), "--root-type", ex["root"]]
    if ex["root"] != "untraced": a += ["--root-ref-id", ex.get("rootref", ref)]
    if t[0] == "--parameter-id": a += ["--extraction-status", "verified"]
    if unit: a += ["--claimed-unit", unit]
    if comp: a += ["--comparator", comp]
    if ex.get("contested"): a += ["--contested", 1]
    if ex.get("note"): a += ["--notes", ex["note"]]
    if ex.get("echo"): a += ["--echo-of", ex["echo"]]
    if ex.get("harm"): a += ["--harm-finding"]
    if ex.get("img"): a += ["--verbatim-exempt", f"the table is a picture in the PDF; read on the page render df8c04fbf53ffc69.p{ex['img'] - 1:04d}.png (page {ex['img']}); the wording before the colon and the column heads are the table's own"]
    a += ["--identity", idn] + [y for z in icf for y in ("--icf", z)] + [y for z in needs for y in ("--needs", z)] + ["--lens-basis", basis, "--lens-basis-text", bt]
    if basis == "context": a += ["--lens-basis-reason", why, *(["--lens-connection-ref", S1] if ex.get("conn") else [])]
    rel = ex.get("rel")
    if rel and rel[0] == "insufficient": a += ["--relation", "insufficient", "--to-label", rel[1], "--to-kind", rel[2], "--stated", rel[3], "--quote", text]
    elif rel: a += ["--relation", rel[0], "--to-extraction", eid(rel[1]), "--stated", "named", "--quote", text]
    else: a += ["--relation", "none"]
    if not r(tag, *a): continue
    for w in ex.get("more", []):
        i2, b2, t2, y2 = WHO[w]
        if b2 == "heading": b2, y2 = "context", "The same line stands in the report's catalogue for this group, drawn up from what its members said impairs them"
        r(f"{tag}+{w}", "add-lens-link", "--extraction-id", eid(tag), "--identity", i2, "--basis", b2, "--basis-text", t2, *(["--basis-reason", y2] if b2 == "context" else []))
    if "text2" in ex: en = en.split(" wheelchair users and")[0]
    r(tag + ".tr", "record-translation", "--source-table", "source_value_extractions", "--source-column", "claim_text", "--source-row-id", eid(tag), "--target-language", "EN", "--stage", "judgment", "--text", en, "--translator-kind", "model", "--translator-name", NAME)
r.end()
