"""Population grades, clause inventories (one clause a page) and the readings. Resumable: scan_ids.json."""
import hashlib
from lib import *
from quotes import *
SEC = {AM: [(1, "Title, credits, contents"), (5, "Executive Summary"), (11, "1.0 Background"), (17, "2.0 Methodology"), (40, "3.0 Study Findings"), (85, "4.0 Implications for Standards and Design"), (118, "5.0 Dissemination Activities"), (131, "6.0 Conclusions"), (136, "Appendix One: List of References"), (141, "Appendix Two: Design Information and Accommodation Models"), (169, "Appendix Three: Bibliography")],
 DA: [(1, "Einleitung; Material und Methoden"), (2, "Ergebnisse, Diskussion, Zusammenfassung"), (3, "Literatur")], DC: [(1, "Titel"), (2, "Hörgerechte Behörden; Der Eingangsbereich"), (3, "Was kann ich für Sie tun?"), (4, "Notrufe und Alarmierungen für alle; Weiterführende Hinweise"), (5, "Impressum")]}
NOTE = {AM: "Read whole, all 173 pages of the text, on 2026-12-24; this ends the keyword readings (scans 10 and 15) and settles the ten figures they had only skimmed. The pages of charts are read through their captions and tables; the charts of Appendix 2 were not measured. Heights of the head, eyes and armrests (Appendix 2, tables 1 to 3), offsets of the floor space from the thing to be reached (175 and 1193 mm) and tables of percentiles have no parameter and are named in a gap. The ramp is met only as a place where one turns; no slope, light, sound or contrast is treated.",
 DA: "Read whole, 3 pages, on 2026-12-24, with a look at the chart (figure 2). Its medians were not read off, because the text gives the means.",
 DC: "Read whole, 5 pages, on 2026-12-24. It gives no measure; for measures it points to DIN 18040-1, DIN 4109, DIN 18041, VDI 2569 and ASR A3.7."}
PM = [(DA, "DEAF", "38 adults with cochlear implants (four kinds of fitting, mean age 49.9 to 64.6) and 17 hearing adults (mean 26.7), tested in a simulated lecture hall in Frankfurt", 55, "PARTIAL", "People with implants of one maker, all hearing and speaking; nobody who signs and nobody with hearing aids alone. A simulated hall and steady noise, not a real room with voices."),
 (DC, "DEAF", "No study population: a national association of people with cochlear implants gives advice to public offices.", None, "PROXY", "Written by an organisation of people with hearing loss; it reports no survey and does not say who wrote it. Deaf people who sign are not addressed.")]
if __name__ == "__main__":
    r = Run("scan_ids"); h = lambda f: hashlib.sha256(open(f, "rb").read()).hexdigest()
    for ref, pop, st, n, g, m in PM: r(f"pm {ref} {pop}", "add-population-match", "--ref-id", ref, "--target-population", pop, "--study-population", st, *(["--sample-size", n] if n else []), "--match-grade", g, "--mismatch-note", m)
    for ref, k in F.items():
        C = [dict(locator_scheme="page", loc_section=[s for a, s in SEC[ref] if a <= p][-1], loc_paragraph=f"PDF p. {p}", clause_text=t) for p, t in RAW[ref].items() if len(re.sub(r"\W", "", t)) > 60]
        json.dump(C, open(f"{W}/clauses_{ref}.json", "w"), ensure_ascii=False, indent=0); print(ref, len(C))
        r(ref + ".1", "record-scan", "--ref-id", ref, "--mode", "catalogue", "--text-scope", "full", "--file-sha256", h(f"{R}/retrieval-log/{k}"), "--method", "full-read", "--open-pass-done", "--clauses", f"{W}/clauses_{ref}.json", "--notes", NOTE[ref])
    r.end()
