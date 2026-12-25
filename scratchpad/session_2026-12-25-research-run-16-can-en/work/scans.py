"""Population grades, clause inventories (one clause a page) and the readings. Resumable: scan_ids.json."""
import hashlib
from lib import *
from quotes import *
SEC = {TP: [(1, "Front matter"), (7, "1 Introduction"), (16, "2 Blister surface"), (44, "3 Corduroy hazard warning surface"), (52, "4 Platform edge (on-street) warning surface"), (55, "5 Segregated shared cycle track/footway surface"), (70, "6 Guidance path surface"), (76, "7 Platform edge (off street) warning surface"), (80, "8 Glossary"), (82, "9 Bibliography")],
 QW: [(1, "Front matter"), (7, "Executive Summary; Review of Laws and Literature"), (20, "Overview of the Research"), (21, "Research Results"), (32, "Recommendations"), (34, "Conclusion; Appendix")],
 DD: [(1, "1 Introduction"), (2, "2 Methodology"), (3, "3 Literature Review"), (7, "4 Experiences of People with Developmental Disabilities"), (12, "5 Information Review and Discussions"), (16, "6 Conclusions and Recommendations"), (18, "References")]}
NOTE = {TP: "Read whole, 82 pages, on 2026-12-25, with the drawings of 30 pages; this ends the partial reading (scan 130) and settles the figures it had only skimmed. The text layer does not hold the words in the drawings: the spacing of the blisters (figure 2) stands there only, and figure 30 gives another height for the bars of the guidance path than the text.",
 QW: "Read whole, 38 pages, on 2026-12-25. Pages 7 to 20 are on law, pages 21 to 24 on the method and a survey about rights; what bears on buildings stands on pages 25 to 33. Rows are written for buildings only: services, interpreters, schools, work and the web are left out.",
 DD: "Read whole, 20 pages, on 2026-12-25. Statements of participants in tables 1 to 3 are findings; what the authors ask of the Canadian standard are claims, most of them taken from guidelines for autistic people. The literature review (pages 3 to 7) is recorded only where it gives a figure."}
PM = [(TP, p, "No study population: guidance of the British transport department.", "PROXY", "The guidance rests on research that it does not report: that behind the edition of 1998, with people with a wide range of impairments, and that done for the transport strategy of 2018. It gives no numbers of people tested.") for p in ("BLIND", "MOB", "PAIN", "ID")] + [
 (QW, "DEAF", "88 people interviewed in Canada in sign language, 95.5 % of them Deaf and signing; 5.7 % hard of hearing, 1.1 % late-deafened (answers may overlap).", "EXACT", "Deaf people who sign are well reached. People who are hard of hearing and do not sign are few among them."),
 (QW, "DEAFBLIND", "11.4 % of the 88 people interviewed identified as DeafBlind.", "PARTIAL", "By that share about ten people. The report seldom says what deafblind people said apart from the others."),
 (QW, "MOB", "18.2 % of the 88 people interviewed identified as a person with another disability, which is not named.", "MISMATCH", "One remark on counters names wheelchair users; none is known to have been interviewed."),
 (QW, "LPA", "Not counted: the report speaks of people who are short, not of dwarfism.", "MISMATCH", "One remark on counters names people who are short."),
 (DD, "ID", "Five people with intellectual or developmental disabilities, two of them engineering students, three with guides from People First of Canada; ten public buildings.", "PARTIAL", "Five people, who used no aids; the paper itself calls the number too small to stand for the population. It does not say what disability each has."),
 (DD, "MOB", "The five participants had no disability that calls for an aid.", "MISMATCH", "What they say of ramps, seats and doors is said partly on behalf of others, as the paper notes."),
 (DD, "BLIND", "The five participants had no disability that calls for an aid.", "MISMATCH", "What they say of braille and contrast is said partly on behalf of others."),
 (DD, "AUT", "No autistic people as such: guidelines and studies on autistic people, reviewed by the authors.", "PROXY", "The paper carries guidelines for autistic people over to people with other developmental disabilities and does not test them."),
 (DD, "LMB", "The five participants had no disability that calls for an aid.", "MISMATCH", "Remarks on heavy doors and a flush worked by hand are made on behalf of others."),
 (DD, "LPA", "The five participants had no disability that calls for an aid.", "MISMATCH", "One remark on a towel dispenser set too high, made on behalf of others."),
 (DD, "DEAF", "No deaf people took part.", "MISMATCH", "One figure on background noise for understanding speech in class, from the World Health Organization.")]
if __name__ == "__main__":
    r = Run("scan_ids"); h = lambda f: hashlib.sha256(open(f, "rb").read()).hexdigest()
    for ref, pop, st, g, m in PM: r(f"pm {ref} {pop}", "add-population-match", "--ref-id", ref, "--target-population", pop, "--study-population", st, "--match-grade", g, "--mismatch-note", m)
    for ref, k in F.items():
        C = [dict(locator_scheme="page", loc_section=[s for a, s in SEC[ref] if a <= p][-1], loc_paragraph=f"PDF p. {p}", clause_text=t) for p, t in RAW[ref].items() if len(re.sub(r"\W", "", t)) > 60]
        json.dump(C, open(f"{W}/clauses_{ref}.json", "w"), ensure_ascii=False, indent=0); print(ref, len(C))
        r(ref + ".1", "record-scan", "--ref-id", ref, "--mode", "catalogue", "--text-scope", "full", "--file-sha256", h(f"{R}/retrieval-log/{k}"), "--method", "full-read", "--open-pass-done", "--clauses", f"{W}/clauses_{ref}.json", "--notes", NOTE[ref])
    r.end()
