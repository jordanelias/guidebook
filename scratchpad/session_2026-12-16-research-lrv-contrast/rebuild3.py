import json, os, re, subprocess, sqlite3, sys
STEM = "session_2026-12-16-research-lrv-contrast"
ROOT = "/home/user/guidebook"
S = f"{ROOT}/scratchpad/{STEM}"
ENV = {**os.environ, "GUIDEBOOK_DB_PATH": f"{S}/guidebook.db"}
RL = f"retrieval-log/{STEM}"

def db(*a):
    r = subprocess.run(["python3", "scripts/db.py", *a], cwd=ROOT, env=ENV, capture_output=True, text=True)
    if r.returncode != 0:
        print("FAILED:", a[:3], r.stderr[-500:], r.stdout[-200:]); sys.exit(1)
    return r.stdout

def last_exec():
    c = sqlite3.connect(f"file:{S}/guidebook.db?mode=ro", uri=True)
    return c.execute("select max(exec_id) from search_executions").fetchone()[0]

def cand(ex, art, title, loc, disp, why=None, tier=None, notes=None, harm=False, quote=None):
    a = ["add-candidate", "--exec-id", str(ex), "--disposition", disp, "--title", title, "--locator", loc,
         "--surfaced-in", f"{RL}/{art}", "--session", STEM]
    if why: a += ["--why-not-admitted", why]
    if tier: a += ["--tier-guess", str(tier)]
    if notes: a += ["--notes", notes]
    if harm: a += ["--harm-finding", "1"]
    if quote: a += ["--surfaced-quote", quote]
    db(*a)

PRIOR = {
 1: "Expect 0 to 3 hits. Co-produced (Co-1) studies that name tonal contrast in an Australian built-environment setting are rare; hits are more likely to be clinical or design papers on vision impairment than participatory work. A yield of 0 would mean the conjunction is too narrow, a query-shape matter, not absence.",
 2: "Expect 2 to 12 hits. Reviews that print 'tonal contrast' are mostly wayfinding, dementia-friendly design or vision-impairment reviews, and the Zali scoping review already held (REF-00522) should reappear. Few if any will state a figure for it; the phrase is used mainly in Australian and UK practice.",
 3: "Expect 10 to 40 hits because OpenAlex relevance search is loose. Likely: Australian and UK access guidance, dementia-friendly design papers and the reviews already seen; a few may be standards-body or government design guides. Few will state a figure; I expect the phonology homonym to recur unless the visual terms filter it.",
 4: "Expect 0 to 4 hits. Occupational-therapy guidance on home modification rarely says 'tonal contrast' in an indexed journal; the professional-body guidelines (OT Australia, RCOT) are on association sites that Europe PMC does not index, so a zero is a wrong-index finding more than absence.",
}
Q = {i: open(f"{S}/q{i}.txt").read().strip() for i in (1, 2, 3, 4)}
ART = {1: "2d96af6f8d9474fa.json", 2: "1fb5d17d36be96c8.json", 3: "b659b9c273e985e0.json", 4: "6ae777f032518ed2.json"}
EDW = "The Impact of Changes in Active Travel Infrastructure on Disabled People: A Rapid Review"
EDW_NOTE = ("HYPOTHESIS (R15): a 2026 Research Square preprint, a rapid review of 11 primary studies and 8 reviews on active-travel infrastructure and "
            "disabled people. The index matched the query; its abstract does not name tonal or luminance contrast. Unreviewed preprint, not read; not Co-1 on its abstract. "
            "Its abstract reports that tactile paving aids blind users but creates a barrier to wheelchair stability, and that kerb removal helps wheelchair users but creates orientation barriers for people with visual impairment, so harm is flagged.")
def search(n, target, jur, found, screened, admitted, adm_ref, note, harm=False):
    a = ["log-search", "--parameter", "8", "--language", "EN", "--engine", "europepmc" if n != 3 else "openalex",
         "--depth-method", "scoping", "--session", STEM, "--target-evidence-type", target, "--form-id", "2404", "--origin", "planned",
         "--query-text", Q[n], "--results-found", str(found), "--results-screened", str(screened), "--results-admitted", str(admitted),
         "--result-artefact", f"{RL}/{ART[n]}", "--prior-expectation", PRIOR[n], "--backfill", "1",
         "--findings-note", "RE-RECORDED after an independent review found defects in the first recording; the retrieval, the plan (dry-run) and the screening happened earlier in this session and are in the ledger and manifest, so this row is flagged as reconstructed. " + note]
    if harm: a += ["--harm-finding", "1"]
    if jur: a += ["--jurisdiction", jur]
    if adm_ref: a += ["--admitted-ref-id", adm_ref]
    db(*a); return last_exec()

e1 = search(1, "co1", "AUS", 2, 2, 1, "REF-00522",
 "2 hits in Europe PMC, neither Co-1: (1) Zali et al., a scoping review of environmental design and wayfinding for people with sensory impairment, DOI 10.1177/19375867251391361, already held as REF-00522 (linked, R9); (2) the Edwards et al. preprint, staged PENDING-VERIFICATION. No participatory or lived-experience study of tonal contrast in Australia surfaced. One index and one conjunction, so this is not an absence. The search is not tagged to GAP-418 (retrieving the text of REF-00530) and did not address it.", harm=True)
cand(e1, ART[1], EDW, "10.21203/rs.3.rs-8539747/v1", "PENDING-VERIFICATION", tier=3, notes=EDW_NOTE, harm=True)

e2 = search(2, "sr_meta", None, 9, 9, 1, "REF-00522",
 "9 hits in Europe PMC; the abstract of each was read in full. Two are on topic: Zali et al. (held, REF-00522) and the Edwards et al. preprint. The other seven are about sound or music: 'tonal' or 'contrast' there is lexical tone, speech-sound or pitch perception, or musical mode, not contrast between surfaces. Query-shape lesson: the bare phrase collides with phonology and music, so a later query must add a visual or built-environment term. The prior's remark that the phrase is used mainly in Australian practice found no support: REF-00530, an Australian paper read in this session, uses 'luminance contrast' throughout and never the word 'tonal'.", harm=True)
off2 = [
 ("A meta-analytic review of Mandarin tone perception: tone height and tone contour, prosodic background, and L2 experience.", "10.3389/fpsyg.2025.1670858", "Abstract read in full: a meta-analysis of 18 studies of Mandarin lexical-tone perception; 'tonal' is linguistic pitch, an auditory quantity, not contrast between surfaces."),
 ("Revisiting perceptual sensitivity to non-native speech in a diverse sample of bilinguals.", "10.1016/j.infbeh.2024.101959", "Abstract read in full: infants' discrimination of non-native consonant contrasts, a visual habituation paradigm on speech sounds; the contrast is phonetic, not a surface contrast."),
 ("Neural correlates of aesthetic tragedy: evidence for enhanced semantic processing and cognitive control in response to tragic versus joyful music.", "10.3389/fpsyg.2025.1689581", "Abstract read in full: an fMRI study of responses to major- and minor-mode musical themes; musical, not visual contrast."),
 ("A Meta-Analytic Study of the Neural Systems for Auditory Processing of Lexical Tones.", "10.3389/fnhum.2017.00375", "Abstract read in full: activation-likelihood meta-analyses of lexical-tone processing; auditory, not visual contrast."),
 ("Lexical Tones in Mandarin Chinese Infant-Directed Speech: Age-Related Changes in the Second Year of Life.", "10.3389/fpsyg.2018.00434", "Abstract read in full: pitch measurements of lexical tones in mothers' speech to toddlers; auditory, not visual contrast."),
 ("How Tone, Intonation and Emotion Shape the Development of Infants' Fundamental Frequency Perception.", "10.3389/fpsyg.2022.906848", "Abstract read in full: a review of infants' learning of fundamental-frequency (pitch) functions; auditory, not visual contrast."),
 ("Speech Perception Deficits in Mandarin-Speaking School-Aged Children with Poor Reading Comprehension.", "10.3389/fpsyg.2017.02144", "Abstract read in full: consonant and lexical-tone discrimination in children with poor reading comprehension; auditory, not visual contrast."),
]
for t, d, w in off2: cand(e2, ART[2], t, d, "OUT-OF-SCOPE", why=w)
cand(e2, ART[2], EDW, "10.21203/rs.3.rs-8539747/v1", "PENDING-VERIFICATION", tier=3, notes="Same preprint as the candidate staged under the first search; one source, staged under each search that found it. " + EDW_NOTE, harm=True)

e3 = search(3, "standard_eb", None, 14, 14, 0, None,
 "14 hits in OpenAlex. The payload's own query record (meta.x_query) shows the index applied the phrase 'tonal contrast' and the other query words, stemmed, to the title, abstract or full text; none of the 14 has 'tonal' in its title or abstract, so every match is in a full text that this batch did not read. The abstract of each was read in full (one has no abstract). No standard or government design guide surfaced; a 2007 transit-information design manual is staged. Built-environment accessibility papers are staged PENDING-VERIFICATION for a full read, on title, abstract and the index's full-text match only; the Edwards preprint again, a 2017 interpretative phenomenological study of six visually impaired people in lifetime homes, a 2025 PRISMA systematic review of indoor lighting and colour for people with autism, a 2007 transit design manual, a museum-lighting study for low-vision visitors, a street-accessibility conference paper, a dissertation of design guidelines for people with dementia and an observation study of inclusive design in Nigerian innovation hubs. Six hits not about a built environment are set aside on their abstracts. The query named no standards body, so this search does not show whether OpenAlex or any standard holds the term.", harm=True)
oa = json.load(open(f"{ROOT}/{RL}/{ART[3]}"))["results"]
def doi(x): return (x.get("doi") or "").replace("https://doi.org/", "")
def c3(i, disp, why=None, tier=None, notes=None, harm=False):
    x = oa[i-1]; loc = doi(x) or x["id"]
    cand(e3, ART[3], x["title"][:400], loc, disp, why=why, tier=tier, notes=(f"Published {x.get('publication_year')}. " + notes) if notes else None, harm=harm, quote=None if doi(x) else x["id"])
c3(1, "OUT-OF-SCOPE", why="Abstract read in full: principles of multimedia teaching aids for hearing-impaired students; 'contrast' is one of eleven multimedia design principles, not contrast between surfaces in a building. The index matched the query in the full text, which was not read.")
c3(2, "PENDING-VERIFICATION", tier=3, notes="Same preprint as the candidates staged under the first and second searches. " + EDW_NOTE, harm=True)
c3(3, "PENDING-VERIFICATION", tier=3, harm=True, notes="HYPOTHESIS (R15): a Jakarta History Museum study of lighting for low-vision visitors by literature review, observation and lux-meter measurement. Its abstract reports that suboptimal illuminance and glare hinder accessibility, so inadequacy is flagged. Whether it states a contrast figure is unknown; not read.")
c3(4, "PENDING-VERIFICATION", tier=3, harm=True, notes="HYPOTHESIS (R15): semi-structured interviews with six visually impaired people living in lifetime homes in Northern Ireland, analysed by interpretative phenomenological analysis. Its abstract says lifetime-home standards do not adequately meet the needs of people with sensory impairments, so inadequacy is flagged. Not read; the abstract does not say it was co-produced, so not Co-1 on this evidence.")
c3(5, "PENDING-VERIFICATION", tier=3, notes="HYPOTHESIS (R15): a conference paper on street accessibility, travel and independence for disabled people. The index holds no abstract; it matched the query in the full text, which is open access. Not read.")
c3(6, "PENDING-VERIFICATION", tier=3, notes="HYPOTHESIS (R15): a University of Pecs dissertation (Hungarian title, English abstract) developing design guidelines for buildings for people with dementia; a design-guidance document. The title is Hungarian and no translations row records an English rendering [UNVERIFIED-TRANSLATION]. Not read.")
c3(7, "PENDING-VERIFICATION", tier=3, notes="HYPOTHESIS (R15): a checklist observation study of inclusive architectural strategies in five innovation hubs in South-West Nigeria; its abstract names tactile guides among missing features and no contrast quantity. The index matched the query in the full text. Not read.")
c3(8, "PENDING-VERIFICATION", tier=3, notes="HYPOTHESIS (R15): a 2007 technical memorandum of a project to develop a printed transit-information guidebook (a literature review and an agency survey); about printed material, not building surfaces, and old. Not read; kept because a guidebook may carry a contrast value.")
c3(9, "PENDING-VERIFICATION", tier=2, notes="HYPOTHESIS (R15): a PRISMA systematic review with critical appraisal of seven studies of indoor lighting and colour for people with autism spectrum disorder; the population is autistic people and contrast may be incidental. Not read.")
c3(10, "OUT-OF-SCOPE", why="Abstract read in full: front matter of a master's thesis on information design and distance learning for international development; not a built environment.")
c3(11, "OUT-OF-SCOPE", why="Abstract read in full: proceedings of a Ukrainian student conference across philology, psychology, pedagogy, languages and other fields; not on topic. The abstract is in Ukrainian and no translations row records an English rendering [UNVERIFIED-TRANSLATION].")
c3(12, "OUT-OF-SCOPE", why="Abstract read in full: English for tourism and hospitality; linguistic, not a built environment.")
c3(13, "OUT-OF-SCOPE", why="Abstract read in full: tourism and culture as an educational subject; not a built environment.")
c3(14, "OUT-OF-SCOPE", why="Abstract read in full: software for whole-genome expression analysis; not on topic.")

e4 = search(4, "co2", None, 2, 2, 0, None,
 "2 hits in Europe PMC. One is a Gestalt-theory paper on piano music therapy ('tonal' in the musical sense), which the index marks as a retracted publication. The other, a review of psychosocial care in national dementia strategies across Europe (Chirico et al. 2021), has an abstract that names no contrast, but its open-access full text (PMC8036745, fetched and logged, retrieval-log/session_2026-12-16-research-lrv-contrast/0bd2318516e7d7c2.xml) lists under environmental design 'providing good tonal contrast between flooring, skirtings, walls and doors', the fired phrase used in the parameter's sense; staged PENDING-VERIFICATION. No occupational-therapy guideline surfaced. The prior's remark about association sites was not tested here: this search did not probe what Europe PMC or any association site holds, so it does not show that Co-2 guidance is silent on tonal contrast.")
cand(e4, ART[4], "The Application of the Gestalt Theory in Music Psychotherapy for Piano.", "10.1155/2022/2119111", "OUT-OF-SCOPE",
     why="Abstract read in full: Gestalt theory in piano music-therapy lessons, with EEG and music-emotion models; 'tonal' is musical, not visual contrast.", notes="The Europe PMC record marks this a retracted publication. Published 2022.")
cand(e4, ART[4], "The Integration of Psychosocial Care into National Dementia Strategies across Europe: Evidence from the Skills in DEmentia Care (SiDECar) Project.", "10.3390/ijerph18073422", "PENDING-VERIFICATION", tier=3,
     notes="Published 2021. HYPOTHESIS (R15): a content analysis of 26 national dementia plans. The abstract names no contrast, but the open-access full text (PMC8036745, logged) reads 'Environmental design Use of natural light; providing good tonal contrast between flooring, skirtings, walls and doors', a recommendation listed among interventions, with no figure and no source for it seen. Whether it is a finding of the analysis or a restatement of a plan's text is not known; the full text was searched for the phrase only, not read.")
print("searches", e1, e2, e3, e4)
