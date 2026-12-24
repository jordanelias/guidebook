"""Write rows_a.py and rows_b.py through db.py: the figure or provision, its groups, the English rendering. Resumable: row_ids.json."""
from lib import *
import rows_a, rows_b
terms = json.load(open(W + "/term_ids.json")); r = Run("row_ids")
eid = lambda tag: (r.d.get(tag) or {}).get("extraction_id")
LV = {"M": "minimum criterion", "R": "recommended criterion"}
def level(c):
    a, b = c
    if a == b == "-": return ""
    if a == b: return LV[a] + ", new buildings and renovation"
    if "-" in c: return LV[a] + " in new buildings" if b == "-" else LV[b] + " in existing buildings"
    return f"{LV[a]} in new buildings, {'recommended' if b == 'R' else 'minimum'} in renovation"
WHO = {"b": ("BLIND", "heading", "personnes ayant une déficience visuelle", None), "bt": ("BLIND", "named_in_text", "personnes ayant une déficience visuelle", None),
 "wc": ("MOB", "context", "avoir une base dégagée en façade", "Space left free under a panel serves a person who comes up to it seated in a wheelchair; the criteria do not say so"),
 "a": ("AUT", "study_participants", "42 autistic adults", None), "an": ("AUT", "named_in_text", None, None),
 "o": (None, "context", "Les personnes de tous âges souffrant d’un handicap, notamment neurologique, musculo-squelettique", "The paper lists what occupational therapists recommend in the homes of people with impairments of any kind; the need is the one that the fitting serves")}
def tgt(t):
    if isinstance(t, int): return ["--parameter-id", t]
    if t[0] == "@": return ["--parameter-id", terms[t[1:] + ".param"]["parameter_id"]]
    return ["--provision-term-id", t[2:] if t.startswith("V:TERM") else terms[t[2:] + ".term"]["term_id"]]
def write(tag, ref, t, typ, val, unit, comp, quote, sec, setting, who, icf, needs, en, ex, root, para):
    idn, basis, bt, why = WHO[who]; t = tgt(t)
    if who == "an": bt = "la personne autiste" if "la personne autiste" in quote else "personnes autistes"
    a = ["add-extraction", "--ref-id", ref, *t, "--claim-type", typ, "--claimed-value", val, "--claim-text", quote, "--setting", setting, "--jurisdiction", "CAN", "--extraction-method", "full-read", "--figure-role", ex.get("role", "claim"), "--measurement-paradigm", para, "--device-class", "not_device_scoped", "--root-type", root, "--source-section", sec]
    if root != "untraced": a += ["--root-ref-id", ref]
    if t[0] == "--parameter-id": a += ["--extraction-status", "verified"]
    if unit: a += ["--claimed-unit", unit]
    if comp: a += ["--comparator", comp]
    if idn: a += ["--identity", idn]
    a += [y for z in icf for y in ("--icf", z)] + [y for z in needs for y in ("--needs", z)] + ["--lens-basis", basis, "--lens-basis-text", bt]
    if why: a += ["--lens-basis-reason", why]
    if ex.get("harm"): a += ["--harm-finding", "--relation", "insufficient", "--to-label", ex["harm"], "--to-kind", "own_sample", "--stated", "unnamed", "--quote", quote]
    else: a += ["--relation", "none"]
    if not r(tag, *a): return
    for w in ex.get("more", []):
        i, b, x, y = WHO[w]
        for flag, code in (("--identity", i), ("--icf", "d465"), ("--needs", "A-REACH")): r(f"{tag}+{w}{code}", "add-lens-link", "--extraction-id", eid(tag), flag, code, "--basis", b, "--basis-text", x, "--basis-reason", y)
    r(tag + ".tr", "record-translation", "--source-table", "source_value_extractions", "--source-column", "claim_text", "--source-row-id", eid(tag), "--target-language", "EN", "--stage", "judgment", "--text", en, "--translator-kind", "model", "--translator-name", "claude-opus-5-6")
if __name__ == "__main__":
    for tag, t, typ, val, unit, comp, quote, (n, s, p, pdf), lv, setting, en, ex in rows_a.X:
        setting += "; " + level(lv) if level(lv) else ""
        if ex.get("code"): setting += "; the source marks it (C), taken from the Quebec Construction Code of 2000"
        write("a." + tag, "REF-01139", t, typ, val, unit, comp, quote, f"En-tête: Critères d’accessibilité répondant aux besoins des personnes ayant une déficience visuelle; Fiche {n}, {s}, page {p} (PDF p. {pdf})", setting, ex.get("who", "b"), ["b210", "d460"], ["A-NOSIGHT"], en, ex, "untraced" if ex.get("code") else "committee_assertion", "stated_unmeasured")
    for tag, ref, t, quote, val, sec, setting, who, icf, needs, en, ex in rows_b.X:
        write(("b." if ref == "REF-01140" else "c.") + tag, ref, t, "qualitative", val, None, None, quote, sec, setting, who, icf, needs, en, ex, "participatory_finding" if ref == "REF-01140" else "committee_assertion", "stated_unmeasured")
    r.end()
