"""Quality control of run 11: the corrections, through db.py on the scratch database, and the cells no verb reaches. Resumable: qc_ids.json."""
import sqlite3
from lib import *
from hand import hand
import load_rows
from load_rows import G, write
from rows_b import t as ht, c as cnt, NG, QW5, QR12, KW, KR_, KN, LG, LR, W3, R2, N1
from quotes import KR, BA, HE, find
assert os.environ["GUIDEBOOK_DB_PATH"].endswith("scratchpad/g.db")
OLD = json.load(open(W + "/row_ids.json")); r = Run("qc_ids"); load_rows.r = r
def one(sql, *a): return sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True).execute(sql, a).fetchall()
C = lambda n: f"Critic, pass 35, finding {n}: "
ret = lambda x, why: r(f"ret{x}", "retire-extraction", "--extraction-id", x, "--reason", why)
o = lambda tag, item, q, st, g, en, tg, ex: write(KR, "o", "q." + tag, item, q, st, g, en, tg, ex)
h = lambda tag, item, q, st, g, tg, ex: write(HE, "h", "q2." + tag, item, q, st, g, None, tg, ex)
eid = lambda k: (r.d.get(k) or OLD[k])["extraction_id"]
P, R_ = "PENDING-VERIFICATION", "retrieval-log/" + S + "/"

# 742: lift controls, both halves of the sentence, each on its own page
G["BB"] = ("BLIND", ["b210"], ["A-NOSIGHT"], r"$^", "The sentence asks for it so that people with visual disabilities can detect the controls")
if ret(3427, C(742) + "the quote stopped inside a word at the end of page 7 and left out the duty of braille. Written again as two rows, one for each page, since the quoting tool refuses a quote that crosses a page (GAP-760)."):
    o("lbtn", "9.다.(3)", "조작설비의 형태는|버튼식으로 하되,", "controls of a lift; the sentence goes on over the page and asks for braille, which has a row of its own", "BB", "The controls shall be of the button kind,", [("TERM-167", "버튼식으로 하되")], {})
    o("lbrl", "9.다.(3)", "층수 등을 점자로|하여야 한다.", "controls of a lift, so that people with visual disabilities and others can detect them; the sentence begins on the page before", "B", "the floor and so on shall be marked in braille.", [("TERM-221", "층수 등을 점자로 표시하여야 한다")], dict(pg=8))
r("g090", "amend-gap", "--gap-id", "GAP-090", "--append-note", C(742) + "the closing reason claims too much. It holds for a line break: a sentence that runs over one can be quoted whole, and extractions 209 and 215 were written again so. It does not hold for a page break, where the saved text has a page mark between the halves and the quote is refused; that is GAP-760 and stays open. There each half is written as a row of its own.")

# 743: what the second readers named as missed
o("lamp", "18", "비상경보등을 함께|설치하고,", "beside the emergency bell of a building, for people with hearing disabilities; of a flashing kind. The sentence begins on the page before", "D", "emergency alarm lights shall be fitted together with it,", [("TERM-013", "비상경보등을 함께 설치하고")], dict(pg=18))
o("pkcolo", "4.가.(3)", "기존 건축물에 설치된|할 수 있다.", "place where the way on foot crosses the way of the cars, in the underground car park of an existing building; an exception from a difference in colour and texture", "B", "in the underground car park of an existing building, where it is impossible or plainly difficult to make the texture of the floor different, the colour alone may be made different.", [("V:surf", "바닥재의 색상만을 다르게 할 수 있다")], dict(role="condition"))
o("tbstuck", "16.나.(3)", "건축물의 구조 또는|할 수 있다.", "tactile paving where setting it into the floor is impossible or plainly difficult; an exception", "B", "where, in view of the structure of the building or the material of the floor, setting them in is impossible or plainly difficult, they may be stuck on.", [("TERM-010", "부착식으로 설치할 수 있다")], dict(role="condition", pg=17))
o("semove", "20.나.(1)", "휠체어사용자를 위한 관람석은 이동식|접이식 좌석을 사용", "places for wheelchair users among the spectators; the sentence ends on the next page: shall be provided", "W", "The places for wheelchair users, by the use of movable or folding seats", [("TERM-364", "이동식 좌석 또는 접이식 좌석을 사용")], {})
for f, to, q in (("o.q.pkcolo", "o.pkcross", "기존 건축물에 설치된|할 수 있다."), ("o.q.tbstuck", "o.tbset", "건축물의 구조 또는|할 수 있다.")):
    if f in r.d: r("c " + f, "relate-extraction", "--from", eid(f), "--to-extraction", eid(to), "--relation", "condition_on", "--stated", "named", "--quote", find(KR, q)[0])
r("g916", "amend-gap", "--gap-id", "GAP-916", "--append-note", C(743) + "the measures that only drawings give, by name, each looked at as a picture. Toilet (p. 13): the fixed level rail begins 0.3 m from the back wall and is 0.6 m long; the door opening of 0.8 m in an existing building. Urinal (p. 14): 0.3 m from the cross rail to the front end of the level rails. Shower (p. 16): 1 m up to the tap and the level rail, and 0.35 m from the corner to the upright rail. A drawing has no sentence to quote, so they have no row. Also without a row, because they serve carers of small children and name no group of disabled people: the place for nursing with a changing table and washbasin, required (27.나.(1)), and a folding changing table, recommended (27.나.(3)). The thin floor plate at an escalator (10.나.(2)) and what item 18 takes from the law on fire-fighting facilities were named above already. Colour alone in an old underground car park (4.가.(3)), stuck-on tactile blocks (16.나.(3)), movable or folding seats (20.나.(1)) and the emergency lights of item 18 have rows now.")
n = one("select notes from source_scans where scan_id=214")[0][0]
r("s214", "correct-cell", "--table", "source_scans", "--row", 214, "--set", "notes=" + n.replace("The drawings it refers to are not in the text.", "The drawings it refers to are not in the text; those of pages 2, 13, 14 and 16 were looked at as pictures, and the measures that only they give are named in GAP-916."), "--reason", C(743) + "the note read as if nobody had seen the drawings.")
o_ = r("std.obs", "observe-term", "--ref-id", HE, "--surface-form", "kitchen designed according to current housing standards", "--language", "EN", "--locator", "Abstract, manuscript PDF p. 4", "--context-quote", find(HE, "The setting was a kitchen|current housing standards.")[0])
T = o_ and r("std.term", "add-term", "--from-observation", o_["observation_id"], "--canonical-en", "kitchen designed according to current housing standards", "--rationale", "The accessibility standards (TERM-075) are the rules themselves; the audit (TERM-094) is the visit that compares a building with them; accessible housing (TERM-068) is a home fit to use. This is whether what meets the rules serves the people.", "--definition", "A kitchen that as a whole meets the accessibility measures of a housing standard, and whether the people it is meant for can then use it.", "--domain", "kitchen", "--attestation", "other_source", "--distinct-from", "TERM-075", "--distinct-from", "TERM-094", "--distinct-from", "TERM-068")
if T:
    T = T["term_id"]; r("std.decl", "decline-parameter", "--term-id", T, "--reason", "A provision, present or absent or described by how it is made; it is not one quantity.")
    su = lambda s: f"Of the ten people, asked about the kitchen as a whole: {s}. Read from the last bar of the figure, which was looked at as a picture; the numbers are not in the text."
    k, w = "standard", NG + "the twelve measures of the kitchen together"
    h("sumw", "Results; Figure 3, p. 29", QW5, KW + "; the whole kitchen", "HW", [(T, "accessibility problems were found for at least five participants for each of the 12 design features")], dict(role="finding", harm=w, kind=k, notes=su("8 a severe problem, 2 impossible")))
    h("sumr", "Results; Figure 2, p. 28", QR12, KR_ + "; the whole kitchen", "HR", [(T, "all 12 design features caused accessibility problems")], dict(role="finding", harm=w, kind=k, notes=su("1 no problem, 6 a minor one, 3 a severe one")))
    h("sumn", "Results; Figure 1, p. 27", "Participants who used no mobility device had|severe accessibility problems.", KN + "; the whole kitchen", "HN", [(T, "the least frequent and least severe accessibility problems")], dict(role="finding", harm=w, kind=k, notes=su("3 no problem, 7 a minor one")))
    h("poor", "Conclusions", "The study showed that the overall validity|of these standards.", "kitchen built to the standard; thirty older people with limited movement, ten with a wheelchair, ten with a rollator, ten with no aid", "HW HR HN", [(T, "the overall validity of the housing standards examined is poor")], dict(role="finding", harm=w, kind=k))
    h("wide", "Discussion", "for specific design features such as|so to others.", "kitchen built to the standard; rollator users beside wheelchair users", "HR", [(T, "we cannot take for granted the widespread reasoning that if environments are accessible to those using a wheelchair they will also be so to others")], dict(role="finding"))
write(BA, "b", "q.tool", "Appendix", "The Traffic Light Classroom Acoustic Audit is|barriers to access.", "classroom; a first look that does not take the place of measurement. The tool itself was not opened", "D", None, [("TERM-094", "a structured triage tool to support early identification of classrooms that present barriers to access")], {})

# 744: one bar, one finding: the room for the legs as a whole
for x in (3114, 3115, 3116, 3139, 3140, 3141):
    ret(x, C(744) + "the paper has one bar for the room beneath the counter, 60 cm deep, 80 cm wide and 72 cm high together, and does not say which of the three failed. Written again as one row a group under the open space beneath kitchen fittings. What it does say of one dimension, that people bumped into the sides, stays under the width in extraction 3142.")
LL, lh = "60 cm depth, 80 cm width, 72cm height", NG + "legroom beneath the counter 60 cm deep, 80 cm wide and 72 cm high"
h("legw", "Table I; Figure 3, p. 29", LG, KW + "; room for the legs beneath the counter, the three measures together", "HWk", [("TERM-190", LL)], dict(role="finding", harm=lh, kind="standard", hq=QW5, notes=cnt("4 no problem, 3 minor, 3 severe", "5 no problem, 5 minor")))
h("legr", "Table I; Figure 2, p. 28", LG, KR_ + "; room for the legs beneath the counter, the three measures together, for the five who sat", "HR", [("TERM-190", LL)], dict(role="finding", harm=lh, kind="standard", hq=QR12, notes=LR))

# 745 and the settings of the British statement
BAx = [x for x, in one("select extraction_id from source_value_extractions where ref_id=? and retired_at is null", BA)]
for x in BAx:
    have = {z for y in one("select identity_code, icf_code, needs_code from extraction_lens_links where basis='named_in_text' and retired_at is null and extraction_id=?", x) for z in y if z}
    for f, z in (("--identity", "DEAF"), ("--icf", "b230"), ("--needs", "A-NOSOUND")):
        if z not in have: r(f"nl{x}{z}", "add-lens-link", "--extraction-id", x, f, z, "--basis", "named_in_text", "--basis-text", "intended to support inclusive education for deaf CYP")
for l, x, a, b, d in one("select link_id, extraction_id, identity_code, icf_code, needs_code from extraction_lens_links where basis='context' and retired_at is null and extraction_id in (select extraction_id from source_value_extractions where ref_id=? and retired_at is null)", BA):
    if r(f"rl{l}", "retire-lens-link", "--link-id", l, "--reason", C(745) + "the statement names deaf children and young people as those for whom all its standards are; written again as named in the text."): pass
def st(x, f, why):
    b, = one("select setting from source_value_extractions where extraction_id=?", x)[0]; a = f(b)
    if a != b: hand("setting-not-correctable", "source_value_extractions", "extraction_id", x, "setting", a, why)
for x in (3090, 3091, 3092, 3093, 3094, 3096):
    st(x, lambda b: b.replace("classroom used by deaf children and young people", "room for teaching deaf children and young people, from nursery to college").replace("classroom in use", "room for teaching in use"), "Critic, pass 35, on the settings of this statement: its section A names no room; it speaks of nurseries, schools and colleges. Classroom comes from the appendix.")

# 746: objects at the very front of the shelf
for x in (*range(3117, 3127), 3137, 3138, 3146, 3148):
    st(x, lambda b: b if "very front" in b else b + "; objects stood at the very front of the shelves", C(746) + "the test's condition (Setting, manuscript PDF p. 7) was missing; the result is a best case.")

# 747, 749: works listed and left
AC2, V = "accessible-circulation-geometry", "visitability-residential-accessibility-minimum-standards"
SM, A1, A2, A3 = "stair-ramp-threshold-biomechanics-accessibility", R_ + "f3ead46831259801.json", R_ + "c524bebbd339ecef.json", R_ + "050c568b95f1acf5.json"
NR = "Not read; the saved list holds its title and address only. "
def cand(k, ex, art, slug, ti, u, note, q=None): r("cd " + k, "add-candidate", "--exec-id", ex, "--disposition", P, "--suggested-slug", slug, "--title", ti, "--locator", u, "--locator-status", "UNVERIFIED", "--notes", note, "--surfaced-in", art, "--surfaced-quote", q or u, *(["--found-under-slug", SM] if ex != 520 else []))
cand("level", 510, A1, SM, "Changes in level of footways and footpaths (OPENspace research centre, Edinburgh)", "https://www.openspace.eca.ed.ac.uk/?p=2767", NR + "Steps and slopes outdoors, by its title.")
cand("hse", 510, A1, SM, "High rise residents, disabilities (report of the British Health and Safety Executive; title as the list gives it)", "https://www.hse.gov.uk/Research/assets/docs/high-rise-residents-disabilities.pdf", NR + "Disabled residents of tall buildings, by its title; may say something of stairs in an escape.")
cand("rodger", 516, A2, AC2, "Thesis by Sunil Rodger, Newcastle University (the list gives no title)", "https://theses.ncl.ac.uk/jspui/bitstream/10443/5709/1/Rodger%20Sunil%20e-copy%20%28DS%29.pdf", NR + "Listed for work with disabled people on ramps, kerbs and steps.")
cand("bonehill", 516, A2, AC2, "Paper by Bonehill, von Benzon and Shaw, 2020, Lancaster University (the list gives no title)", "https://eprints.lancs.ac.uk/id/eprint/143700/2/Bonehill_von_Benzon_Shaw_2020.pdf", NR + "Listed for work with disabled people on ramps, kerbs and steps.")
cand("sarre", 516, A2, AC2, "Co-producing research with SARRE (King's College London, online 18 January 2023)", "https://kclpure.kcl.ac.uk/ws/files/195929870/Co_producing_research_with_SARRE_Publishedonline18January2023_GREEN_AAM.pdf", NR + "Made together with those it is about, by its title; who they are is not known from the list.")
cand("shops", 516, A2, AC2, "The shops were only made for people who could walk (University of Plymouth; title from the file name)", "https://pearl.plymouth.ac.uk/bitstream/handle/10026.1/15672/The%20shops%20were%20only%20made%20for%20people%20who%20could%20walk.pdf?sequence=1", "FIRST TO READ of the works this search left. " + NR + "Disabled people's own words on getting into shops, by its title.")
cand("sustrans", 516, A2, AC2, "Disabled Citizens' Inquiry (Sustrans, 8 February 2023)", "https://www.sustrans.org.uk/our-blog/research/all-themes/all/disabled-citizens-inquiry", NR + "Disabled people on walking and wheeling in streets, by its title.")
cand("sci1", 520, A3, V, "Housing accessibility and participation among older adults with long-standing spinal cord injury", "https://openalex.org/W2908085877", "Not read. By its title about people with spinal cord injury, for whom few figures are held; goes with candidate 665.")
cand("sci2", 520, A3, V, "Successful Transition to Home Following a Spinal Cord Injury: A Resource Guide for Home Modifications", "https://openalex.org/W2797875633", "Not read. A guide to changing a home after a spinal cord injury, by its title.")
cand("pmd", 520, A3, AC2, "Powered mobility device use: participation and accessibility", "https://openalex.org/W1847242908", "Not read. Users of powered wheelchairs and scooters and what they can reach, by its title.")
cand("hma", 520, A3, V, "Home Modification Assessments for Accessibility and Aesthetics: A Rapid Review", "10.1177/1937586720960704", "Not read. A review of ways to judge changes to homes, by its title.")
cand("tier2", 520, A3, "post-occupancy-evaluation-global", "Justice-centered best practices for accessibility to public buildings in a tier II city: Insights from a Delphi expert consensus", "10.12688/f1000research.156920.1", "Not read. Public buildings; who the experts were is not known from the list.")
r("e510", "amend-search", "--exec-id", 510, "--append-note", C(747) + "'no work by disabled people on stairs' was judged from the list alone, which holds titles and addresses. Two listed works were left without a word and are candidates now (level changes on footways; disabled residents of tall buildings). Not opened: a newspaper piece, a United Nations design sheet, two British government pages and one statistical bulletin on disabled people's lives. Thin, not shown to be absent.")
r("e516", "amend-search", "--exec-id", 516, "--append-note", C(747) + "'none on stairs or thresholds' was judged from titles and addresses alone. Five listed works on disabled people's experience of access were left without a word and are candidates now; a sixth, core.ac.uk/download/4898469.pdf, is listed without a title and was not opened. Thin, not shown to be absent.")
r("e520", "amend-search", "--exec-id", 520, "--append-note", C(749) + "the description of the rest does not fit them. Five more are candidates now. Left, and why: on assessing or paying for changes to homes, by title without a tested measure (A Social-Ecological Approach to Identify Facilitators and Barriers of Home Modifications; Home modifications and repurposing); on housing policy, not disability, by title (minimum space standard in Indonesia); on the Housing Enabler or another instrument (its reliability; its Japanese version; HEAP-R in Brazil; a review of instruments in Portuguese); on concepts (accessibility, usability and universal design); on moving house and ageing at home (four); on cooking, food, an activity chair, empathy in design, a performance measure and assistive technology (seven, two of them parts of one German book); and the review report of a paper that is a candidate.")
r("g918", "amend-gap", "--gap-id", "GAP-918", "--append-note", C(747) + "the searches were judged from titles and addresses. Seven listed works on disabled people's experience of steps, streets and buildings had been left out and are candidates now, none read. Until they are, the gap says what was not seen and not what does not exist.")
r("g919", "amend-gap", "--gap-id", "GAP-919", "--append-note", C(743) + "the statement (REF-01185) also names failed door seals and more noise from machines as signs that a room has got worse; it gives them as examples only, and they have no row of their own (they stand in the quote of extraction 3095).")

# 748: where the search tool's answers stand
for i in (652, 656, 659, 660, 661, 663):
    b, = one("select notes from search_candidates where candidate_id=?", i)[0]
    r(f"cn{i}", "correct-cell", "--table", "search_candidates", "--row", i, "--set", "notes=" + b.replace("(in the session's transcript, not in the saved list)", "(in transcripts/harness_c9d53366/main.jsonl, not in the saved list)"), "--reason", C(748) + "the note did not name the file. The words were found in it on 2026-12-24.")

# 750 to 753
r("con47", "correct-cell", "--table", "connections", "--row", "CON-0047", "--set", "description=Korea limits a ramp by slope and height together: 1:12, with a landing within every 0.75 m of height (at 1:12 at most 9 m of length; the project's own sum, not in the annex). An approach path is at most 1:18, relaxed to 1:12 where the terrain makes that difficult, with a landing recommended every 30 m. The steeper 1:8 is allowed only where three conditions are met together: the ramp is in an existing building and not a new one; it is at most 1 m high and the structure makes 1:12 difficult; and staff are always at hand. No figure of slope may be shown without what goes with it.", "--reason", C(750) + "a condition and a relaxation were missing, and a sum of the project's own stood as if the annex gave it.")
h("chr", "Results; Figure 2, p. 28", QR12, KR_ + "; height of the counter. The paper gives 84 cm for those using a wheelchair and 85 cm for those not using a device, and does not say which the rollator users had", "HRr", [(29, "all 12 design features caused accessibility problems")], dict(role="finding", harm=NG + "kitchen counter height", kind="standard", notes=cnt("6 no problem, 4 minor", "5 no problem, 5 minor")))
h("bend", "Table V, observation notes", "Slightly bending to reach|work surface", "kitchen built to the standard; counter 84 cm high for wheelchair users, 85 cm for those with no aid. The paper does not say who bent and who raised the shoulders", "HA", [(29, "Slightly bending to reach down to the work surface")], dict(role="finding", harm=NG + "kitchen counter height", kind="standard"))
st(3111, lambda b: b.replace(", four of whom were seen to have a minor problem with it", ""), C(751) + "the result of the rollator users has a row of its own now.")
m, = one("select match_id from evidence_population_match where ref_id=? and target_population='LPA'", KR)[0]
r("lpa", "correct-cell", "--table", "evidence_population_match", "--row", m, "--set", "mismatch_note=Nobody was tested for this document, and it does not name people of short stature. The project links them to one item only, the second, lower handrail (7.다.(2), extractions 3205 and 3206), on its own inference; the figure is thin for them until a source ties the two together.", "--reason", C(753) + "the grade did not say that the group is the project's inference.")

# 757: the more cautious tier until the owner answers OD-181
r("t185", "amend-source", "--ref-id", BA, "--field", "evidence_type", "--replacement", "national_fw", "--tier", 5, "--reason", "Critic, pass 35, finding 757: a professional body's statement that cites no study. The tier system puts professional bodies' evidence-based standards at tier 2 and their design guides at tier 5. Until the owner answers OD-181 it takes the more cautious place; the choice can be undone.")
b, = one("select notes from evidence_sources where ref_id=?", BA)[0]
A = "Tier 2 as a professional body's standard (governance/tier-system.md, T2, stream b)."
if A in b: r("n185", "amend-source", "--ref-id", BA, "--field", "notes", "--replacement", b.replace(A, "Tier 5 for now, as a professional body's guidance (governance/tier-system.md, section 2, DR-2026-07-21), and not tier 2 as a professional body's evidence-based standard (same file, section 1): which of the two holds is OD-181, open."), "--reason", "The tier was changed; the note gave the old reason.")
r("sl1", "link-source-slug", "--ref-id", BA, "--slug", "acoustics-speech-intelligibility-disability", "--rationale", "Noise, reverberation and speech above noise for rooms where deaf children are taught.")
r("sl2", "link-source-slug", "--ref-id", HE, "--slug", SM, "--rationale", "A threshold of 2.5 cm tried by users of wheelchairs and rollators and by people without an aid.")
# The move to tier 5 asks for a clause number on each figure; it stood in source_section only
for x, cl in ((3090, "1"), (3092, "1"), (3093, "2"), (3094, "3")):
    for col, v in (("locator_scheme", "clause"), ("loc_section", "Section A"), ("loc_clause", cl)):
        hand("locator-cells-not-amendable", "source_value_extractions", "extraction_id", x, col, v, "The place already stood in source_section; a source of tiers 4 to 6 needs it in its own cells (rule R3), and no verb fills them afterwards.")
r("c 3441", "relate-extraction", "--from", 3441, "--to-extraction", eid("o.mapw"), "--relation", "condition_on", "--stated", "named", "--quote", find(KR, "일반안내도가 설치되어|할 수 있다.")[0])
# 752: two English texts whose row was changed after the reading; compared by this instance
for t in (2691, 2695):
    for col, v in (("reviewed_by_name", "claude-opus-5-6 (adjudicating instance)"), ("review_reason", "The row was trimmed or split after the second reading, so that reading did not see this pair. Compared with the Korean in full by the adjudicating instance, which had not written it; right.")):
        hand("review-of-a-reviewed-translation", "translations", "translation_id", t, col, v, C(752) + "the record named a reading that had not seen this pair of texts.")
r.end()
