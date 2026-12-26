"""The adjudicator's corrections of run 29, on the scratch copy. Resumable: qc_ids.json."""
import os, sqlite3
os.environ["WHO"] = "Claude, adjudicator of run 29"
from lib import *
r = Run("qc_ids"); con = lambda: sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
X, H, G, A = "source_value_extractions", "REF-01255", "REF-01256", "Adjudicator of run 29: "
get = lambda t, k, i, c: con().execute(f"select {c} from {t} where {k}=?", (i,)).fetchone()[0] or ""
def cell(key, t, i, c, new, why): r(key, "correct-cell", "--table", t, "--row", i, "--set", f"{c}={new}", "--reason", A + why)
def swap(key, i, old, new, why):
    if key in r.d: return
    s = get(X, "extraction_id", i, "setting"); assert old in s, (i, s)
    cell(key, X, i, "setting", s.replace(old, new), why)
def note(key, t, k, i, c, more, why):
    if key not in r.d: cell(key, t, i, c, (get(t, k, i, c) + " " + more).strip(), why)

# 1169: what the text says stands in the setting; what this project thinks of it stands in the note
W1 = "1169: the setting held the recorder's judgment; it now says what the measure does and what the text leaves out, and the judgment stands in the note"
swap("s9393", 9393, "it takes control away from the person, on which the text is silent", "the person can then not work them from inside the room; the text says nothing of what the person wants", W1)
swap("s9398", 9398, "it takes control away from the person, on which the text is silent", "the person can then not work them from inside the room; the text says nothing of what the person wants", W1)
swap("s9423", 9423, "a carer runs it and decides, not the person who lives there; the text speaks of safety and not of the person's own say", "a family carer or care provider runs it; it covers going out as well as coming in; the text gives safety as the reason and says nothing of what the person who lives there wants", W1)
swap("s9391", 9391, "on which the person mostly has to be strapped in", "on which the person mostly has to be strapped in; the text says nothing of whether the person agrees", W1)
for i in (9391, 9393, 9398, 9423):
    note(f"n{i}", X, "extraction_id", i, "notes", "|| Judgment of this project, not of the source: advice that takes control away from the person. The source reports no harm, so the row carries no harm mark; what is owed is in GAP-1272.", "1169: the judgment moved here from the setting")
r("g1272", "amend-gap", "--gap-id", "GAP-1272", "--append-note", "The same guide says that a person on a stairlift mostly has to be strapped in (p. 10), and says nothing of whether the person agrees. The control of who goes in and out covers the person's own going out.")
r("g1272b", "amend-gap", "--gap-id", "GAP-1272", "--append-note", "It also describes a camera that watches a person day and night and reports when they leave the bed or the room (p. 7), and a device worn on the body that tells when a person walks off (p. 10). It says nothing of privacy or of the person's agreement.")
# 1170
r("a1761", "adjudicate-term", "--observation-id", 1761, "--outcome", "NAMES-EXISTING", "--term-id", "TERM-595", "--rationale", "The guide's sentence is about deciding who may go into or out of the home, run by a carer. That is TERM-595. The door entry system (TERM-360), under which the word was first put, is the device by which a visitor asks to be let in; the guide names none.")
r("a1758", "adjudicate-term", "--observation-id", 1758, "--outcome", "NOT-OURS", "--rationale", "A loose cushion on which a person is cared for lying down. It is no bench (TERM-289) and no part of a building; no provision is held for it. What the guide says of it stands in GAP-1270.")
r("al595", "add-alias", "--term-id", "TERM-595", "--observation-id", 1761, "--alias-type", "SYNONYM")
# 94
r("a94", "adjudicate-term", "--observation-id", 94, "--outcome", "NOT-OURS", "--rationale", "The whole article has now been read. The phrase names a treadmill tilted 5 degrees up or down as a condition of a test, not a ramp or a path. The figures stay filed under ramp gradient, because they say what a slope costs a person; the phrase itself is no name for that quantity.")
# 1171, 1172, 1180: who made the handbook
r("corp", "correct-source", "--ref-id", H, "--contributor", "corp|Regionale Commissie van Mobiliteit")
r("credit", "amend-source", "--ref-id", H, "--field", "notes", "--replacement", "The ministry of the Brussels region issued it. The foot of each page reads 'Ministerie van het Brussels Hoofdstedelijk Gewest - Mobiel Brussel - Ruimten-Mobiliteit - BCBS'; BCBS is the Belgian confederation of blind and partially sighted people. 'Ruimten-Mobiliteit' is not explained; it may be the Dutch for Espace Mobilité. Page 71 of the file thanks, as outside associations and groups that took part in drawing the document up: BCBS, Blindenzorg Licht en Liefde, Espace Mobilité (a consultancy, 'Studiebureau'), the transport company MIVB, NVHPH, and all members of the regional mobility commission, above all its subcommittee on people with reduced mobility. Many of the drawings are marked '© anlh' or '© anlh-cooparch'; ANLH is the French name of NVHPH, the national association for the housing of disabled people. The running title on each page is 'Vademecum voor de aanpassing van de voetpaden aan de noden van personen met beperkte mobiliteit'. Tier 5: the ministry issues it and thanks the associations for taking part; taking part is not authorship.", "--reason", "1171 and 1172: the page foot, the credits of the drawings and the ground of the tier stood nowhere")
P = "session_2026-12-26-resea-REF-01255-"
cell("pMOB", "evidence_population_match", P + "MOB", "mismatch_note", "Written for people who use a wheelchair. The national association for housing disabled people took part, and drawings that carry measures are marked with its French initials (anlh); whether the measures come from people it asked or tested is not told.", "1180: part of what the association gave is told, the drawings")
cell("pBLIND", "evidence_population_match", P + "BLIND", "mismatch_note", "Written for them too. The Belgian confederation of blind and partially sighted people is named in the foot of each page and, with Blindenzorg Licht en Liefde, among those who took part. What they said is not told.", "1171: the page foot was left out")
# 1173
cell("dir34", "base_parameters", 34, "direction_rationale", "The handbook says it of pavements for people who use a wheelchair (PDF page 22): a slope across of more than 2 percent is tiring and can tip a wheelchair over, more than 5 percent makes the pavement unusable, and the person must work against the slope all the way. It names no study, but measured results held here agree: in the studies gathered in a review (REF-01239) the force needed on the wheels rose with the slope across (0, 3 and 6 degrees, 25 wheelchair users), speed fell, and the force inside the shoulder on the lower side, as computed with a model, was greater at 1.4 degrees than on the level (7 people with spinal cord injury). Another guide (REF-01223, extraction 5362) says that too much slope across may lead a blind person off the way. No source held asks for a least slope or a steeper one for any group. Some people who see badly told a Scottish study (extraction 7389) that they can sometimes find their direction by a slope towards the road; it does not say that steeper is better. Many rules allow a slight slope only to let water run off.", "1173: the direction holds, but the reason named only a source without a study and left out the measurements held")
# 1174
def srch(i, more): r(f"se{i}", "amend-search", "--exec-id", i, "--append-note", more)
srch(681, "Several of the ten entries carry only a site name or a file number, so that the list cannot show what they are. None with a readable title is a review.")
srch(684, "Most entries carry only a site name or a file number, so that the list cannot show what they are. The words 'by title none' hold only for those with a readable title.")
srch(689, "Two Dutch pages, a news page of personal stories on people with a disability who avoid shops and a consumer forum, may hold accounts by disabled people. They are not Belgian and were not opened. Entries without a readable title could not be judged.")
srch(690, "For this topic the search for disabled people's own work ran last and should have run first (R1). It ran before any source was admitted.")
# 1175
swap("s8558", 8558, "lower coat hook, beside a higher one", "lower coat hook, beside a higher one at 140 cm", "1175: the height of the upper hook stood only in the quoted words")
swap("s8707", 8707, "between the toilet and the rest of the room", "drawn between the door and the side of the room with the toilet; the drawing does not say what it screens", "1175: the drawing labels it and does not say what it divides")
# 1176
note("scan282", "source_scans", "scan_id", 282, "notes", "The authors say that a sloped treadmill is harder to walk on than a slope over the ground, and that their test says less of walking in real life; all taking part had mild multiple sclerosis and used no walking aid. Going down cost about 40 percent less than the level in healthy adults and about 30 percent less in people with multiple sclerosis; that figure has no row.", "1176: the limits the authors set were in no cell")
# Own findings
r("t9424", "record-translation", "--source-table", X, "--source-column", "claim_text", "--source-row-id", 9424, "--target-language", "EN", "--stage", "judgment", "--text", "An alarm system with motion detection works with sensors. An infrared sensor notices body heat. A signal follows when there is movement. An optical sensor gives a warning signal when someone sits up or stands up.", "--translator-kind", "model", "--translator-name", os.environ["WHO"], "--supersedes", 5301)
rel = 1228
r("rel9372", "correct-cell", "--table", "extraction_relations", "--row", rel, "--set", "stated=inferred", "--set", "to_kind=standard", "--set", "to_label=the European recommendation of less than 5 cm that the same page gives", "--reason", A + "the sentence does not itself say that the gap shuts people out; it sets it against the recommendation of less than 5 cm beside it")
r("rel9372back", "correct-cell", "--table", "extraction_relations", "--row", rel, "--set", "stated=unnamed", "--set", "to_kind=unnamed", "--set", "to_label=Bij de voertuigen van het Brusselse netwerk is de afstand echter minimum 6,5cm", "--reason", A + "put back as it was: in this relation the label names what falls short, which is the gap at the Brussels vehicles and not the recommendation")
for t, w in ((5116, H), (5117, G)): r(f"rv{t}", "review-translation", "--translation-id", t, "--verdict", "reviewed", "--reviewer-kind", "model", "--reviewer-name", os.environ["WHO"], "--reason", "Read against the title page of the source")
r.end()
