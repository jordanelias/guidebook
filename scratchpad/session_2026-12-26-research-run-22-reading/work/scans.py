"""Clause inventories, population grades and the full readings. Resumable: scan_ids.json."""
import hashlib
from lib import *
FI = {"REF-01017": "a3ea3b94554704d2", "REF-01240": "1079f923f2f766e0", "REF-01241": "270f164452554551"}
sp = lambda s: re.sub(r"\s+", " ", s).strip()
NOTE = {"REF-01017": "Read whole on 2026-12-26: the decree in Finnish, sections 1 to 14, as Finlex consolidates it. Finlex says there that the decree stays in force though the act it was given under is repealed (act 752/2023) and that its only amendment, 683/2024, changes section 1. The amending decree was read too: it names the new Building Act in place of the old one and changes no other word of the scope. The data file of Finlex still prints the older wording of section 1. Handrails, outer doors and exits are ruled by decrees that this one points to and that were not read. The guide of the ministry was not read.",
 "REF-01240": "Read whole on 2026-12-26. The seven principles of universal design, which are those of the Centre for Universal Design (1997), with what the association adds to each. Left out because they are not about buildings: telephones, captions on television sets, interpreters and the length of meetings.",
 "REF-01241": "Read whole on 2026-12-26: position paper approved on 8 December 2024. Left out: that alarms built in cost less than alarms added later (economics, set aside by the owner), and the statements that alarms are technically feasible, which name no feature of a building. The codes and standards it names (NBC, NFC, CAN/ULC-S531, CAN/ULC-S526) were not read."}
r = Run("scan_ids")
for ref, pop, st, g, m in [("REF-01240", "DEAF", "Nobody is said to have been asked: a statement of the national association of Deaf people.", "PARTIAL", "The association speaks for Deaf people who sign; people who are hard of hearing are not named."),
 ("REF-01241", "DEAF", "Nobody is said to have been asked: a position paper of the national association of Deaf people, on Deaf, deafened, Deaf-Blind, hard of hearing and Deaf & disabled people.", "PARTIAL", "The groups are named, and no member is said to have been asked."),
 ("REF-01241", "DEAFBLIND", "Nobody is said to have been asked: a position paper of the national association of Deaf people, on Deaf, deafened, Deaf-Blind, hard of hearing and Deaf & disabled people.", "PROXY", "Deaf-Blind people are named among those spoken for; nothing is said of them alone.")]:
    r(f"pm {ref} {pop}", "add-population-match", "--ref-id", ref, "--target-population", pop, "--study-population", st, "--match-grade", g, "--mismatch-note", m)
for ref, f in FI.items():
    raw = open(f"{R}/retrieval-log/{S}/{f}-full-text.txt", encoding="utf8").read(); cl = []
    if ref == "REF-01017":
        m = list(re.finditer(r"(?m)^(\d+) §\n(.*)$", raw))
        for x, y in zip(m, m[1:] + [None]):
            b = raw[x.end():y.start() if y else len(raw)]; b = re.sub(r"\n\((\d+/\d+)\)\s*(\d+ §:?n?)?\s*\n?(?=[a-zåä]|$|[0-9])", lambda z: " (" + z[1] + ") " + (z[2] or "") + " ", b)
            for i, p in enumerate([sp(q) for q in b.split("\n") if len(sp(q)) > 3], 1): cl.append(dict(locator_scheme="section", loc_section=f"§ {x[1]}", loc_subsection=str(i), loc_note=x[2], clause_text=p))
    else:
        pat = {"REF-01240": r"(?m)^(Equitable|Flexibility|Simple|Perceptible|Tolerance|Size|Low) [^–\n]* –", "REF-01241": r"(?m)^(?:THE |OUR )?(ISSUE|POSITION|BACKGROUND|RECOMMENDATIONS|RATIONALE|CONCLUSION)\s*$"}[ref]
        m = list(re.finditer(pat, raw)); end = raw.index("APPROVED")
        for x, y in zip(m, m[1:] + [None]): cl.append(dict(locator_scheme="section", loc_section=x[1], clause_text=sp(raw[x.start():y.start() if y else end])))
    json.dump(cl, open(f"{W}/clauses_{ref}.json", "w"), ensure_ascii=False, indent=0); print(ref, len(cl), [ (c["loc_section"], c.get("loc_subsection"), c["clause_text"][:30]) for c in cl][:40])
    if "--go" in sys.argv: r(ref, "record-scan", "--ref-id", ref, "--mode", "catalogue", "--text-scope", "full", "--file-sha256", hashlib.sha256(open(f"{R}/retrieval-log/{S}/{f}-full-text.txt", "rb").read()).hexdigest(), "--method", "full-read", "--open-pass-done", "--clauses", f"{W}/clauses_{ref}.json", "--notes", NOTE[ref])
r.end()
