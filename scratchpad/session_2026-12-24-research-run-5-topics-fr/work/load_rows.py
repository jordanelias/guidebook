"""Write rows_a.py, rows_b.py and rows_c.py through db.py: the figure or provision, its groups, the English rendering. Resumable: row_ids.json."""
from lib import *
import rows_a, rows_b, rows_c
terms = json.load(open(W + "/term_ids.json")); r = Run("row_ids")
eid = lambda tag: (r.d.get(tag) or {}).get("extraction_id")
C = "context"
WHO = {"part": (None, C, None, "The report is about disabled people whom sound hinders whatever their diagnosis; about half of the students surveyed had an attention or anxiety disorder, a fifth were autistic, and it does not tell the answers apart by group"),
 "hyper": (None, C, None, "The report gives this level because of its possible effect on people who are hypersensitive to sound, of several groups that it does not tell apart"),
 "hearing": ("DEAF", "named_in_text", "personnes sans handicap auditif", None),
 "mh": ("MH", "named_in_text", "personnes anxieuses, stressées ou hypersensibles", None),
 "dis": (None, C, None, "The report speaks of the effect of noise on how disabled people function, without naming a group"),
 "disg": (None, C, None, "A step of design or checking that serves everyone whom sound hinders; the report names no group"),
 "needs": ("DEAF", "named_in_text", "personnes qui ont des besoins auditifs particuliers", None),
 "handi": ("DEAF", C, "la spécification prévoyait un temps de réverbération", "A limit on reverberation in a house of disabled people's organisations serves first those who hear speech with difficulty"),
 "abil": ("DEAF", C, "utilisateur(trice)s avec différentes capacités", "Reverberation hinders first those who hear speech with difficulty; the source speaks of users of different abilities"),
 "loop": ("DEAF", C, "boucles auditives", "Hearing loops are used by people with hearing aids"),
 "blindctx": ("BLIND", C, "temps de réverbération plus courts", "The same paragraph goes on to say that partially sighted people judge the size of a room and find walls and doors by its echoes"),
 "blindctx2": ("BLIND", C, "l’évaluation des distances par rapport aux murs et aux portes", "The sentence begins by naming partially sighted people, who judge distances by echoes"),
 "coc": (None, C, None, "Asked for by a group of people with different disabilities, some of them deaf or hard of hearing and some not; the report does not say who asked"),
 "adhd": ("ADHD", C, "difficile pour moi de me concentrer", "The person says in the next sentence that they have ADHD"),
 "hyperq": (None, "named_in_text", "personnes atteintes d’hypersensibilité", None), "hypern": (None, "named_in_text", "personnes atteintes d’hypersensibilité sensorielle", None),
 "ltc": (None, C, "un environnement accueillant et familial", "The section says that many residents of long-term care homes have a hearing disability; sounds that calm serve anyone who lives there"),
 "blind1": ("BLIND", C, "outil de repérage", "The person says at the start of the passage that they are blind and get about with a guide dog"),
 "malv": ("BLIND", "named_in_text", "personnes malvoyantes", None),
 "echo": ("BLIND", C, "m’aident à localiser les toilettes", "Finding a room by its echoes is how people who do not see get about, as the report says elsewhere; it does not say who speaks here"),
 "seeing": ("BLIND", C, "si ce n’est grâce au toucher", "The person begins by saying that they cannot see"),
 "sons": ("BLIND", "named_in_text", "personnes qui doivent s’orienter grâce aux sons", None),
 "info": ("DEAF", C, "séparer l’information du son", "Information that does not come by sound alone reaches people who do not hear it"),
 "alarm": ("DEAF", C, "Représentation visuelle de l’alarme auditive", "An alarm that is seen reaches people who do not hear it"),
 "hearctx": ("DEAF", C, "un signal de parole parvienne à l’auditeur(trice)", "The next sentence asks that hearing and speech disorders of listeners and speakers be taken into account"),
 "aid": ("DEAF", C, "l’appareil de l’auditeur(trice)", "The device is the hearing aid of the listener"), "aid2": ("DEAF", C, "un système d’écoute", "Assistive listening systems are used by people with hearing aids"),
 "loops": ("DEAF", C, "systèmes de boucle", "Hearing loops are used by people with hearing aids"), "fm": ("DEAF", C, "connecté à un système MF", "The FM system sends the teacher's voice to the listener's hearing device"),
 "capt": ("DEAF", "named_in_text", "handicaps auditifs et cognitifs", None)}
def tgt(t):
    if isinstance(t, int): return ["--parameter-id", t]
    if t[0] == "@": return ["--parameter-id", terms[t[1:] + ".param"]["parameter_id"]]
    return ["--provision-term-id", t if t.startswith("TERM") else terms[t[2:] + ".term"]["term_id"]]
def write(tag, ref, jur, t, typ, val, unit, comp, aw, quote, sec, setting, idn, basis, bt, why, icf, needs, en, ex, root, para):
    t = tgt(t); root = ex.get("root", root); para = ex.get("para", para)
    a = ["add-extraction", "--ref-id", ref, *t, "--claim-type", typ, "--claimed-value", val, "--claim-text", quote, "--setting", setting, "--jurisdiction", jur, "--extraction-method", "full-read", "--figure-role", ex.get("role", "claim"), "--measurement-paradigm", para, "--device-class", "not_device_scoped", "--root-type", root, "--source-section", sec]
    if root != "untraced": a += ["--root-ref-id", ref]
    if t[0] == "--parameter-id": a += ["--extraction-status", "verified"]
    for f, v in (("--claimed-unit", unit), ("--comparator", comp), ("--value-as-written", aw), ("--echo-of", ex.get("echo")), ("--identity", idn)):
        if v: a += [f, v]
    a += [y for z in icf for y in ("--icf", z)] + [y for z in needs for y in ("--needs", z)] + ["--lens-basis", basis, "--lens-basis-text", bt or val if typ == "qualitative" else bt or quote]
    if why: a += ["--lens-basis-reason", why]
    if ex.get("harmx"): a += ["--harm-finding", "--relation", "insufficient", "--to-extraction", ex["harmx"], "--stated", "inferred", "--quote", quote]
    elif ex.get("harm"): a += ["--harm-finding", "--relation", "insufficient", "--to-label", ex["harm"], "--to-kind", ex.get("kind", "own_sample"), "--stated", "named" if ex.get("named") else "unnamed", "--quote", quote]
    elif ex.get("exceeds"): a += ["--relation", "exceeds", "--to-label", ex["exceeds"], "--to-kind", "standard", "--stated", "unnamed", "--quote", quote]
    else: a += ["--relation", "none"]
    if r(tag, *a) and en: r(tag + ".tr", "record-translation", "--source-table", "source_value_extractions", "--source-column", "claim_text", "--source-row-id", eid(tag), "--target-language", "EN", "--stage", "judgment", "--text", en, "--translator-kind", "model", "--translator-name", "claude-opus-5-6")
HB = "Titre: Construction Maison Individuelle pour personne à mobilité réduite"; HA = "Title: Systematic Literature Review: Indoor Lighting and Color Effects on Persons With ASD"
METRE = re.compile(r"(\d+)\s?[mM]\s?(\d\d)(?!\d)")
def hand(tags, val):
    """Rows whose French writes metres as 3m30: number_tokens reads two numbers there, so no verb takes the value (issue metre-notation-not-read). In this process only, it is read as 3.30; every other check of the verb runs. One line a cell in spot-repairs.jsonl."""
    db = sys.modules["db"]; rl = db._retrieval_log(); old = rl.number_tokens
    rl.number_tokens = lambda text, quote_side=False: old(METRE.sub(r"\1.\2 m", text or ""), quote_side)
    r.fails.clear(); main("b"); rl.number_tokens = old
    p = f"{R}/scratchpad/{S}/spot-repairs.jsonl"; have = open(p, encoding="utf8").read() if os.path.exists(p) else ""
    with open(p, "a", encoding="utf8") as f:
        for x in rows_b.X:
            tag = "b." + x[0]
            if x[2] == "qualitative" or not METRE.search(x[7]) or not eid(tag) or f'"row_key": "{eid(tag)}"' in have: continue
            m = [a for a in METRE.finditer(x[7]) if float(a[1] + "." + a[2]) == float(x[3])]
            if m: f.write(json.dumps(dict(issue_key="metre-notation-not-read", model="claude-opus-5-6", table="source_value_extractions", row_key=str(eid(tag)), column="claimed_value", before=None, after=x[3], statement="add-extraction, with the French way of writing metres read as a decimal for this call", reason=f"The quote writes {m[0][0]}, which is {x[3]} m; the reader of numbers takes it for two numbers and refuses the value. Solution: the value in decimal metres, its words in claim_text", recheck="the row and its translation were read back"), ensure_ascii=False) + "\n")
def main(which="abc"):
    if "a" in which:
        for tag, t, val, q, sec, setting, icf, needs, ex in rows_a.X:
            ex = {"role": "finding", "root": "untraced" if sec != rows_a.DC else "committee_assertion", **ex}; val = ex.get("value", val)
            write("a." + tag, "REF-01104", "INT", t, "qualitative", val, None, None, None, q, f"{HA}; {sec}", setting, "AUT", "heading", "Persons With ASD", None, icf, needs, None, ex, "untraced", "stated_unmeasured")
    if "b" in which:
        for tag, t, typ, val, unit, comp, aw, q, sec, pg, setting, icf, needs, en, ex in rows_b.X:
            write("b." + tag, "REF-01147", "FRA", t, typ, val, unit, comp, aw, q, f"{HB}; {sec}, p. {pg} (PDF p. {pg})", setting, "MOB", "heading", "personne à mobilité réduite", None, icf, needs, en, ex, "committee_assertion", "stated_unmeasured")
    if "c" in which:
        for tag, t, typ, val, unit, comp, aw, q, sec, pg, setting, who, icf, needs, en, ex in rows_c.X:
            idn, basis, bt, why = WHO[who]
            write("c." + tag, "REF-01060", "DNK" if "Danish" in setting or "same building" in setting or tag == "atr13" else "CAN", t, typ, val, unit, comp, aw, q, f"{sec}, p. {pg} (PDF p. {pg + 3})", setting, idn, basis, bt, why, icf, needs, en, ex, "committee_assertion", "stated_unmeasured")
    r.end()
if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "abc")
    if sys.argv[2:] == ["hand"]: hand(None, None)
