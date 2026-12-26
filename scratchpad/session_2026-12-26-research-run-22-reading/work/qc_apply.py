"""The adjudicator's corrections to run 22. Resumable: qc_ids.json. After load.py Q REF-01017 (the two condition rows)."""
import sqlite3
from lib import *
r = Run("qc_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
Q = json.load(open(W + "/row_ids_Q.json")); LEVEL, NARROW = Q["q1"]["extraction_id"], Q["q2"]["extraction_id"]
def cell(k, table, row, why, *sets, clear=()): r(k, "correct-cell", "--table", table, "--row", row, *[y for s in sets for y in ("--set", s)], *[y for s in clear for y in ("--clear", s)], "--reason", why)
def amend(k, i, f, v, why): r(k, "amend-extraction", "--extraction-id", i, "--field", f, *(["--clear"] if v is None else ["--value", v]), "--reason", why)
def cond(a, b, q): r(f"c{a}", "relate-extraction", "--from", a, "--to-extraction", b, "--relation", "condition_on", "--stated", "named", "--quote", q)

# Finding 1024: conditions of the decree
cond(7520, LEVEL, "Jos korkeusero on enintään 1 000 millimetriä, luiskan kaltevuus saa kuitenkin olla enintään kahdeksan prosenttia.")
cond(250, 7520, "Tällöin yhtäjaksoisen luiskan korkeusero saa olla enintään 500 millimetriä")
cond(7521, 7520, "Tällöin yhtäjaksoisen luiskan korkeusero saa olla enintään 500 millimetriä, jonka jälkeen kulkuväylällä on oltava vaakasuora vähintään 2 000 millimetriä pitkä välitasanne.")
T = "Jos 1 momentissa tarkoitettu kulkuväylä on leveydeltään alle 1 500 millimetriä, kulkuväylällä on oltava vähintään 15 metrin välein kääntymistila, jonka halkaisija on vähintään 1 500 millimetriä."
cond(7538, NARROW, T); cond(7539, NARROW, T)

# Finding 1025: a link that named a source which does not tie the group to the thing is written again with one that does, or with none
THIN = "The source named does not tie the group to this measure, and no source held was found that does; the link stands without one."
def again(i, ref, why, reason=None):
    for l, a, b, d, t, w in c.execute("select link_id,identity_code,icf_code,needs_code,basis_text,basis_reason from extraction_lens_links where extraction_id=? and connection_ref_id in ('REF-00468','REF-01161')", (i,)).fetchall():
        if not (a or b) and not d: continue
        k = a or b or d
        r(f"u{i}{k}", "retire-lens-link", "--link-id", l, "--reason", why)
        r(f"l{i}{k}", "add-lens-link", "--extraction-id", i, *(("--identity", a) if a else ("--icf", b) if b else ("--needs", d)), "--basis", "context", "--basis-text", t, "--basis-reason", reason or w, *(["--connection-ref", ref] if ref else []))
for i in (7513, 7516): again(i, "REF-01237", "REF-00468 measured people and chairs, not surfaces. REF-01237 watched wheelchair users on uneven ways.", "An uneven or loose surface catches the wheels of a wheelchair or a walking frame and shakes the person")
for i in (7546, 7547): again(i, "REF-01223", "REF-00468 gives no size of a lift car. REF-01223 says what size lets a wheelchair user in.", "The size of the car decides whether a person in a wheelchair gets in")
again(7518, None, THIN, "A raised edge keeps the wheel of a wheelchair or a walking frame on the ramp")
again(7539, None, THIN, "On a narrow way a person in a wheelchair can turn round only where there is a turning place")
again(7521, None, THIN)

# Own finding: the width of the way was linked to people for whom the clause gives other words (even, non-slip, easy to notice)
for l, k in c.execute("select link_id, coalesce(identity_code,icf_code,needs_code) from v_live_lens_links where extraction_id=7512 and coalesce(identity_code,icf_code,needs_code) in ('BLIND','d460','A-NOSIGHT','d450','A-STABLE')").fetchall():
    r(f"u7512{k}", "retire-lens-link", "--link-id", l, "--reason", "The reason given is about a surface that does not slip or a way that is easy to notice; it says nothing on a width of 1200 mm. The link stands on 7513, which holds those words.")

# Finding 1027: the definition was narrower than nearly every figure held under it
r("t113", "amend-term", "--term-id", "TERM-113", "--field", "definition", "--replacement", "Clear width beside a door on its handle side, up to the nearest wall or obstacle; measured from the edge of the leaf or of the opening, or in some rules from the handle, as the setting of each figure says.", "--reason", "Most rules held under this quantity measure from the edge of the door, and only the German one from the handle.")
r("g30", "add-gap", "--category", "AUDT", "--priority", "P3", "--section", "handle-side door clearance", "--parameter", 30, "--description", "The figures for the free width beside a door start from two different points. The German rule (REF-01120, rows 481, 482 and 529) measures from the handle; most others measure from the edge of the leaf or of the opening, among them Hong Kong, the United Kingdom, Ireland, Portugal, Canada, Sweden and Finland (row 7527, 400 mm). The handle sits a little in from the edge, so equal figures do not give equal room. Before a value is worked out, the two kinds are to be kept apart or brought to one starting point.")

# Finding 1028: what a figure shares with a rule is not what it takes from it
def own(i, what):
    amend(f"e{i}", i, "echo_of", None, f"The booklet does not say that it takes this measure from a rule: it says that its details rest on members' experience, and that its demands build on the building regulation and agree in the main with the Norwegian standard. {what} So the origin stays open (untraced), and the agreement is told here, not in the cell for the work a figure is taken from.")
own(1725, "The same measure, 480 to 500 mm, stands in NS 11001-1:2009, as a Norwegian tribunal quotes it (REF-01156 is older than that decision and names the standard only in its reading list).")
own(1726, "The same height, 800 mm, stands in sheet 879.201 of SINTEF Byggforsk, as a Norwegian tribunal quotes it.")
own(1809, "An earlier critic named sheet 879.201 of SINTEF Byggforsk, which is not held; nothing in the booklet names it.")

# Finding 1029: what falls short is the rule the sentence names
cell("r950", "extraction_relations", 950, "The sentence says that the two codes fall short, not the signal.", "to_label=The NBC and NFC", "to_kind=standard", "stated=named", "quote=The NBC and NFC emphasize audible fire alarm signaling, but do not consistently require visual or vibrating alerts in most residential settings.")
cell("r947", "extraction_relations", 947, "The frameworks are rules, and the next sentence names them (the National Building Code and National Fire Code).", "to_kind=standard", "stated=inferred")
cell("r951", "extraction_relations", 951, "What falls short is the requirements; the buildings are where they hold.", "to_label=Some visual alarm requirements", "to_kind=standard", "stated=named", "quote=Some visual alarm requirements exist—for example, in buildings primarily intended for people with hearing loss—but these provisions are limited and not universally applied.")
cell("r956", "extraction_relations", 956, "The codes stand in the quote as the thing that falls short.", "to_kind=standard", "stated=named")

# Finding 1030
cell("a3585", "term_aliases", 3585, "The phrase holds this decree's own figure, 15 m; it is one case of the term.", "alias_type=NARROWER")
for i, w in ((3582, "The phrase names the gender of the two people, not a room."), (3583, "The phrase names the rooms; the term is those that suit disabled people."), (3584, "The phrase is any distance from the back wall; the term is that of the toilet.")): cell(f"a{i}", "term_aliases", i, w, "alias_type=BROADER")

# Finding 1031
for l, i, k in c.execute("select link_id, extraction_id, coalesce(identity_code,needs_code) from v_live_lens_links where (identity_code='DEAFBLIND' or needs_code='A-TACTILE') and basis='context' and extraction_id in (select extraction_id from source_value_extractions where ref_id='REF-01241')").fetchall():
    if k == "A-TACTILE" and i in (7599, 7601, 7606): r(f"u{i}{k}", "retire-lens-link", "--link-id", l, "--reason", "The sentence says nothing of an alert that is felt.")
    else: cell(f"b{l}", "extraction_lens_links", l, "The old reason said more than the paper: many DeafBlind people have some sight or hearing.", "basis_reason=" + ("The title of the paper names Deaf-Blind people among those it is meant to protect" if k == "DEAFBLIND" else "The sentence asks for, or misses, an alert that can be felt; the title of the paper names Deaf-Blind people among those it is meant to protect"))

# Finding 1032
cell("t856", "search_candidates", 856, "Not read: a statement of a professional body is tier 2 where it names its studies or gives its results and tier 5 where it does not (OD-181), so nothing is guessed before it is read.", clear=("tier_guess",))
def dated(i): n = c.execute("select notes from search_candidates where candidate_id=?", (i,)).fetchone()[0]; return n[n.index(" || CORRECTED"):]
for i, s in ((827, "Not read. FIRST TO READ of the occupational therapists' documents for the United Kingdom."), (828, "Not read.")):
    cell(f"n{i}", "search_candidates", i, "The reason given for emptying the guess was wrong: by OD-181 tier 5 can be right for such a document.", f"notes={s} A document of the occupational therapists' professional body: tier 2 if it names its studies or gives its results, tier 5 if it does not (OD-181). No tier is guessed before it is read." + dated(i))

# Finding 1033: the study tried this very limit on its own people. The edition it names is not the one held (REF-00987), so the rule is named in words
def conf(i, stated, q): r(f"k{i}", "relate-extraction", "--from", i, "--relation", "confirms", "--to-label", "current ADA-ABA standard", "--to-kind", "standard", "--stated", stated, "--quote", q, "--notes", "Only of those in the sample who could do the task at all; the setting of 4132 and 4142 gives them.")
for i, st in ((4132, "named"), (4142, "inferred"), (4250, "inferred")): conf(i, st, c.execute("select claim_text from source_value_extractions where extraction_id=?", (i,)).fetchone()[0].strip())

# Findings 1034, 1036, 1035, 1037
r("g1090", "amend-gap", "--gap-id", "GAP-1090", "--append-note", "2026-12-26, adjudicator of run 22: what was left open is answered. The tool now flags one page of REF-00139 (41): its picture is the lower part of a drawing with '1200 min', which the saved text holds. REF-01015 (Ireland, edition of 2010) has never been read whole; its successor of 2022, REF-01018, was read with its pictures and is the one to use.")
for i in (761, 762): cell(f"h{i}", "search_candidates", i, "Read whole: the source tells of harm to Deaf people, which its rows carry.", "harm_finding=1")
M = "session_2026-12-26-resea-REF-01240-DEAF"
cell("m1240", "evidence_population_match", M, "The statement also names people who write with confidence and people who use their voices.", "mismatch_note=The association speaks for Deaf people: those who sign, those confident in written language and those who can use their voices. People who are hard of hearing are not named, and nobody is said to have been asked.")
s = c.execute("select setting from source_value_extractions where extraction_id=7511").fetchone()[0]
if "751/2023" not in s: cell("s7511", "source_value_extractions", 7511, "683/2024 (read, 68d1924313aab75c.xml) replaced the act that the quoted wording names.", f"setting={s}; since 1 January 2025 the decree names the Building Act (751/2023), section 42, in place of the act in the quote, and the rest reads the same")

# Own finding
r("g1149", "amend-gap", "--gap-id", "GAP-1149", "--append-note", "2026-12-26, adjudicator of run 22: two sources held speak of such corners without a measure: REF-00139 (row 4026, splayed or rounded corners) and REF-01215 (row 5288, curved and bevelled wall corners).")

# Changed rows are to be read again
for i in (250, 7512, 7513, 7516, 7518, 7520, 7521, 7538, 7539, 7546, 7547, 7599, 7600, 7601, 7602, 7603, 7604, 7605, 7606, 7607, 7609, 7610, 7611, 7612, 7613, 7614, 7622, 7624, 4132, 4142, 4250):
    amend(f"p{i}", i, "extraction_status", "preliminary", "The adjudicator of run 22 changed its groups, relations or their words; to be read again.")
r.end()
