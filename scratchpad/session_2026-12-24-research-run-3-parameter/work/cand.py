"""Every result read, staged with its disposition; the admissions; the leads of the web searches. Resumable: cand_ids.json."""
from lib import *
from show import results
from searches import Q, L
import glob
r = Run("cand_ids"); ex = json.load(open(W + "/search_ids.json")); E = lambda k: ex[k]["exec_id"]
T = glob.glob("transcripts/harness_0118*/main.jsonl")[0]
F, A, M = "accessible-design-failures-poor-performance", "stair-ramp-threshold-biomechanics-accessibility", "mobility-built-environment"
P, RH, OUT, AD = "PENDING-VERIFICATION", "REHOME", "OUT-OF-SCOPE", "ADMITTED"
K = {  # locator (or its start) -> disposition, slug, note
 "https://openalex.org/W2760636788": (AD, A, "Peer-reviewed conference paper on street slopes as barriers, Bochum 2017."),
 "https://openalex.org/W1545104738": (P, F, "Retrieved, its ramp passages read, the rest not. An audit of university buildings in Mecklenburg-Vorpommern by students of architecture with a list of criteria (6 percent along a ramp), with interviews of students with disabilities among others. It finds one ramp of 13 percent 'viel zu steil' (chapter 2.7, object 12) and one path to the main building with no level places to rest. FIRST CANDIDATE for ramp slope in Germany."),
 "https://openalex.org/W114151814": (P, F, "Retrieved, its ramp passages read, the rest not. An audit of prize-winning buildings by the same authors; its criteria ask for stairs beside any slope of 3 percent or more, as often easier for people with a leg prosthesis."),
 "https://openalex.org/W1560397048": (P, F, "Retrieved, its ramp passages read, the rest not. An audit of public buildings in three federal states with the same criteria."),
 "https://doi.org/10.18452/18287": (P, F, "Retrieved, its ramp passages read, the rest not. A thesis on Berlin's public libraries: one ramp is so steep that attendants or staff must push wheelchairs, and it quotes the MOBIDAT database's classes of ramp up to 20 percent for conditional use."),
 "https://doi.org/10.25643/bauhaus-universitaet.652": (P, M, "Only the landing page was reached; not read. A dissertation on vocational schools for people with impaired sight or mobility."),
 "https://doi.org/10.3929/ethz-b-000242008": (P, A, "The file could not be fetched (the repository returned a page without it); not read. A Zurich review of the literature on pedestrian movement, 1993, which may give walking on slopes."),
 "https://doi.org/10.34726/hss.2019.64856": (RH, M, "Vienna: barriers for older people who walk with a rollator. For a run on Austria; not read."),
 "https://openalex.org/W124987033": (RH, F, "Vienna: a survey of barriers in workplaces, which names ramps that are too steep. For a run on Austria."),
 "https://doi.org/10.25368/2025.385": (RH, M, "Dresden: access to football stadiums, with three interviews. On slope it restates 3 percent from DIN 18040-3."),
 "https://doi.org/10.25368/2025.377": (RH, "accessible-bathroom-and-grab-bar", "Dresden: inclusive changing rooms. Not read."),
 "https://doi.org/10.34726/hss.2019.64855": (RH, M, "Vienna: road safety of pedestrians over 65. For a run on Austria; not read."),
 "https://doi.org/10.26092/elib/6187": (RH, M, "Bremen: an inclusive guided walk. The file could not be fetched; not read."),
 "srf.ch": (RH, F, "Swiss broadcaster: portable ramps at shops in Olten; a wheelchair user says that they are not the best solution. For a run on Switzerland."),
 "arbeitsinspektion.gv.at": (OUT, None, "Teaching sheet on ramps of the Austrian labour inspectorate: another jurisdiction, for a run on Austria."),
 "hindernisfreie-architektur.ch": (OUT, None, "Advice of the Swiss centre for barrier-free building: another jurisdiction; it restates SIA 500, which is held (REF-00078)."),
}
W2 = {"openalex": "Judged by its title and record: a work on another subject that holds the words in passing, or that restates a standard; nothing of its own on the slope of ramps.", "web": "Judged by its entry in the list: a dealer's, adviser's or magazine's page that repeats a figure of a standard without evidence of its own."}
def cand(key, s, title, loc, disp, slug, note, src, quote, tier=None):
    return r(key, "add-candidate", "--exec-id", E(s), "--disposition", P if disp == AD else disp, "--title", title[:300], "--locator", loc, "--locator-status", "UNVERIFIED", *(["--suggested-slug", slug] if slug else []), *(["--tier-guess", tier] if tier else []), *(["--why-not-admitted", note] if disp == OUT else ["--notes", note]), "--surfaced-in", src, "--surfaced-quote", quote)
for k, eng, st, q, art, note, x in Q:
    if not art: continue
    for i, (ti, loc, txt) in enumerate(results(L + art)[1]):
        disp, slug, why = next((v for a, v in K.items() if loc.startswith(a)), (OUT, None, W2["web" if eng == "web" else "openalex"]))
        quote = loc if loc.startswith("http") else loc.split(" ")[0]
        c = cand(f"{k}.{i}", k, ti, loc, disp, slug, why, L + art, quote)
        if disp == AD and c:
            r(f"{k}.{i}.r", "resolve-candidate", "--candidate-id", c["candidate_id"], "--disposition", AD, "--admitted-ref-id", "REF-01135", "--redescription", "Kelm, Beyel, Müller and Klein, Hochschule Bochum: a tool that maps street slopes from terrain data and classes them by the limits of DIN 18040-3. It tested nothing with people. Read whole.")
            r(f"{k}.{i}.l", "link-admission", "--exec-id", E(k), "--ref-id", "REF-01135", "--reason", "This search returned the paper; it was retrieved, read whole and admitted in the same session.")
BV = "https://www.bav.admin.ch/dam/bav/it/dokumente/themen/barrierefreiheit/"
for key, s, ti, loc, slug, note, ref, red in (
  ("c.rep", "che", "Untersuchungsbericht Rollstuhlzugang bei Bahnperrons mit Längsneigungen", BV + "rollstuhlsicherheit_bahnperrons_laengsneigung.pdf.download.pdf/Untersuchungsbericht%20Bahnperrons%20in%20L%C3%A4ngsneigung.pdf", A, "The address no longer answers; the office's page of studies holds the file.", "REF-01133", "Scheidegger 2022, with a trial by Muser: forces to push a wheelchair on platforms sloping 6 to 18 percent, calculated and tried on one street of 15 to 16 percent. Read whole."),
  ("c.add", "che", "Nachtrag Untersuchung Rollstuhlsicherheit bei Bahnperrons in Längsneigung", BV + "nachtrag-untersuchung-rollstuhlsicherheit-bei-bahnperrons-in-laengsneigung.pdf.download.pdf/Nachtrag%20Untersuchung%20Rollstuhlsicherheit%20bei%20Bahnperrons%20in%20L%C3%A4ngsneigung.pdf", A, "Addendum of 2023; retrieved at its new address.", "REF-01134", "Scheidegger 2023: answers to objections of disabled people's organisations, with a federal memorandum on a trial of 2017 and the statement of Inclusion Handicap of 2016. Read whole.")):
    c = cand(key, s, ti, loc, AD, slug, note, T, loc)
    if c:
        r(key + ".r", "resolve-candidate", "--candidate-id", c["candidate_id"], "--disposition", AD, "--admitted-ref-id", ref, "--redescription", red)
        r(key + ".l", "link-admission", "--exec-id", E(s), "--ref-id", ref, "--reason", "This search led to the document; it was retrieved, read whole and admitted in the same session.")
r("c262", "resolve-candidate", "--candidate-id", 262, "--disposition", AD, "--admitted-ref-id", "REF-01133", "--redescription", "Read whole. It is about helpers pushing wheelchairs on station platforms sloping more than 6 and up to 18 percent: forces calculated for 100 kg, and one trial on a street of 15 to 16 percent. No wheelchair user propelled themself.")
for key, s, ti, loc, slug, tier, note in (
  ("w1", "w_co1", "Barrierefreiheit: Markdorf rüstet auf (Schwäbische Zeitung)", "https://www.schwaebische.de/regional/bodensee/markdorf/barrierefreiheit-markdorf-ruestet-auf-607344", F, None, "Not read; by the search page, an underpass is signed at 11 and 13 percent and the town's disability commissioner could not manage the ramp."),
  ("w2", "w_co1", "Behindertenrat Nürnberg, Flyer für Architekten", "https://nuernberg.de/imperia/md/behindertenrat/dokumente/flyerfuerarchitekten.pdf", M, 3, "Not read. Advice to architects by Nuremberg's council of disabled people: may state what they ask of ramps."),
  ("w3", "w_code", "VBG, Maximale Neigungen von Schrägrampen", "https://www.vbg.de/cms/_Resources/Persistent/3/d/8/f/3d8f77755c7e7b09dc114c4c115a126f34078b2f/Maximale%20Neigungen%20Schr%C3%A4grampen.pdf", A, 5, "Not read. Sheet of a German accident insurer on the steepest ramps allowed at work by kind of vehicle."),
  ("w4", "w_code", "Arbeitshilfe für das barrierefreie Bauen (Niedersachsen)", "https://www.nlbl.niedersachsen.de/download/156579/Arbeitshilfe_fuer_das_barrierefreie_Bauen.pdf", A, 5, "Not read. Guidance of the building administration of Lower Saxony.")):
    cand(key, s, ti, loc, P, slug, note, T, loc, tier)
r.end()
