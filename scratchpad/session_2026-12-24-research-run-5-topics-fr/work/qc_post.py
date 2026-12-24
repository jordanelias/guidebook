"""Quality control of run 5, second part: lead, notes, connections, gaps, the register, the hand fixes. Resumable: qc_post_ids.json."""
import sqlite3, datetime
from lib import *
r = Run("qc_post_ids"); q = json.load(open(W + "/qc_ids.json")); DB = os.environ["GUIDEBOOK_DB_PATH"]; assert DB.endswith("scratchpad/g2.db")
g = lambda k: q[k]["extraction_id"]; F = f"{R}/scratchpad/{S}/"; now = lambda: datetime.datetime.now(datetime.timezone.utc)
AC, GE = "acoustics-speech-intelligibility-disability", "accessible-circulation-geometry"
# 569
r("ryhl13", "add-locator", "--title", "Accessibility and sensory experiences: Designing dwellings for the visual and hearing impaired", "--authors", "Ryhl, C.", "--pub-year", 2013, "--url", "http://arkitekturforskning.net/na/article/view/69", "--recovered-from", "REF-01060, Bibliographie, p. 61", "--status", "REFERENCE-ONLY", "--notes", f"Printed as NA, 22(1/2), Article 1/2. Source of the statement that surfaces which absorb too much make it hard for blind and partially sighted people to judge distances (extractions 452 and {g('toosoft')} of REF-01060). Not retrieved.")
RY = r.d["ryhl13"].get("ref_id") or r.d["ryhl13"].get("id")
r("mCb", "log-mining", "--slug", AC, "--ref", "REF-01060", "--direction", "backward", "--notes", f"Correction: Ryhl 2013 was not a lead already. REF-00966, named in the note before this one, is another work (MacLennan and others 2023). Ryhl 2013 is now staged as {RY}.")
# 570
T = "the written summary that the search tool returned with its list of results. It is in the session's transcript (transcripts/harness_55116e7b/main.jsonl) and not in the saved result list, which holds titles and addresses only. Nobody opened the page for these words."
for x, w in ((452, "The figures of the French rules (1.50 m, 1.70 m, 2.20 m) come from " + T), (453, "The thesis dumas-01812712 was tried once and gave no answer (GAP register, retrieval: curl exit 28). Its title is not known here, so it has no candidate row."), (454, "What the note of the candidate on the guide of the Isère calls 'the search page' is " + T), (455, "What the notes on the candidates of Gatineau (1500 mm, 1800 mm) and of the Agence Qualité Construction call 'the search page' is " + T), (456, "What the notes on the candidates of the question in parliament (125 cm by 75 cm) and of CEREMH call 'the search page' is " + T)):
    r(f"s{x}", "amend-search", "--exec-id", x, "--append-note", w)
r("g805", "amend-gap", "--gap-id", "GAP-805", "--append-note", "That the French rules rest on an occupied manual wheelchair of 125 by 75 cm is what the search tool's summary says of question 8983 (National Assembly, 13th legislature). The question has not been read, so this is a lead and not a finding.")
# 574, 577 and the reading of the drawings
r("g803", "amend-gap", "--gap-id", "GAP-803", "--append-note", f"(2) is answered. The drawing of page 9 is a section through an aisle and shows no corner: at least 0.90 m wide, and at least 1.05 m at floor level up to at least 0.20 m. These are the figures of the French rule of 2014 for the lesser aisles of existing public buildings (REF-01038), illustrated in the state's guide of 2019 (REF-01030), from which the memento says its drawings come. The caption makes cut-off corners of them. Extractions 1483 and 1590 now have that rule as their root. (5) Also without a row: a sliding door of 1.15 m by 2.02 m (page 13; the size of the door, not its clear passage); a door leaf of 90 cm (pages 6 and 9; named in the settings); a third space of 1.50 m across, in the example of page 13; a grab bar fixed to the wall and one on the opposite side; 'un lave-mains accessible et proche'; pipe joints that come apart easily and waste pipes with plugs. The plan of page 13 has further figures that its caption does not repeat.")
r("g804", "amend-gap", "--gap-id", "GAP-804", "--append-note", "The numbers: 2071 is the total over all the studies of the review, and those of autistic people are 18 adults and 3 primary school pupils; their sum, 21, is ours.")
r("g806", "amend-gap", "--gap-id", "GAP-806", "--append-note", f"Levels of single sounds and of speech, for which there is no parameter. Large classroom (p. 26): whispers 45 to 60 dBA, door closing 68, chairs creaking 65 to 70, lecture with a microphone 50 to 65. Small classroom (p. 26): whispers before the teacher came 50 to 65, stirring and whispers after 45 to 50, chairs scraping on the floor 85, lecture without a microphone 50 to 60, facing the board 55. Piano beside the atrium 65 to 80 (p. 30). After Lazarus 1986 (p. 28): normal talk in a quiet place about 55 dBA at 1 m; people raise their voice from about 45 dBA of noise; to talk at a distance in 70 dBA takes 72 (loud) to 78 dBA (very loud). Rows were added for the study area above the piano ({g('piano')}) and the meeting room ({g('meet35')}).")
r("g779", "amend-gap", "--gap-id", "GAP-779", "--append-note", "The critic of research run 5 (pass 27) found these figures without a row and missed this gap: all of them are listed here. Of the figures that critic lists, none is missing from the list.")
# 576
r("d21", "delete-connection", "--con-id", "CON-0021", "--reason", "It says that the door opens towards the person, which the words of the source do not, and gives its confidence as high. Critic, pass 27, finding 576. Filed anew.")
r("d22", "delete-connection", "--con-id", "CON-0022", "--reason", "It says that loud music hinders all of these people; the source has one blind person's account, and others whom music helps. One of its figures was written again. Critic, pass 27, finding 576. Filed anew.")
r("d23", "delete-connection", "--con-id", "CON-0023", "--reason", "It says that reverberation makes the hand dryer louder still; the source says that the room holds the sound and that this is noticed most when the dryer runs. Quality control. Filed anew.")
con = lambda k, ty, cf, slug, d, *a: r(k, "add-connection", "--connection-type", ty, "--confidence", cf, "--status", "PENDING", *a, "--filed-in", slug, "--source-skill", "run-pipeline", "--description", d)
X = lambda *xs: [y for x in xs for y in ("--extraction", x)]
con("c21", "CROSS-PARAMETER", "MODERATE", GE, "The space in front of a door can be wider than the corridor that leads to it. For opening a door REF-01147 asks for 2.20 m of length in a space about 1.20 m wide, and gives 90 cm as the least width of a corridor. A corridor of 90 cm then has to widen at such a door. The source does not draw this conclusion. Its drawing shows a door pulled towards the person; its words do not say which way the door opens.", "--parameter", 48, "--parameter", 4, *X(1591, 1592, 1483))
con("c22", "CROSS-POPULATION", "MODERATE", AC, "Sound serves some and hinders others. People who hear with difficulty and people whom noise distracts are better served by less reverberation and less noise; blind people use echoes and small sounds to find walls, doors and counters, and surfaces that absorb too much take these away. Of music REF-01060 has both: it hid the sounds by which one blind person finds the tills of a shop, and more than 30 % of the students surveyed play music to cover other noise. The report answers with places of different kinds in one building, not with one level. Adds to CONF-0002, which sets reverberation alone.", "--identity", "BLIND", "--identity", "DEAF", "--identity", "ADHD", *X(1551, g("toosoft"), 1566, 1565, 1572, 1556, 1562))
con("c23", "CROSS-PARAMETER", "MODERATE", AC, "In a toilet room the hard tiled surfaces chosen for hygiene hold the sound in, and by REF-01060 (p. 29) this is noticed most when a jet hand dryer runs. The report gives the level of the dryer and not the reverberation time of the room.", "--parameter", 7, "--parameter", 85, *X(1555, 1534))
# the register and the hand fixes
done = {(d["table"], d["row_key"], d["column"], str(d["after"])) for d in map(json.loads, open(F + "spot-repairs.jsonl", encoding="utf8"))}
def issue(k, tool, msg, cmd, held):
    if any(json.loads(l)["issue_key"] == k for l in open(F + "issues.jsonl")): return
    open(F + "issues.jsonl", "a").write(json.dumps(dict(issue_key=k, ts=now().strftime("%Y-%m-%dT%H:%M:%SZ"), session=S, tool=tool, message=msg, command=cmd, held_back=held), ensure_ascii=False) + "\n")
def hand(k, table, pk, row, col, after, reason):
    if (table, str(row), col, str(after)) in done: return
    c = sqlite3.connect(DB, isolation_level=None); c.execute("PRAGMA foreign_keys = ON"); before = c.execute(f'SELECT "{col}" FROM "{table}" WHERE "{pk}" = ?', (row,)).fetchone()[0]
    assert before != after, (table, row, col)
    cols = [x[1] for x in c.execute(f'PRAGMA table_info("{table}")')]
    c.execute(f'UPDATE "{table}" SET "{col}" = ?' + (", updated_at = ?, updated_by_session = ?" if "updated_at" in cols else "") + f' WHERE "{pk}" = ?', (after, *([now().strftime("%Y-%m-%d %H:%M"), S] if "updated_at" in cols else []), row))
    back = c.execute(f'SELECT "{col}" FROM "{table}" WHERE "{pk}" = ?', (row,)).fetchone()[0]; assert back == after; c.close()
    open(F + "spot-repairs.jsonl", "a", encoding="utf8").write(json.dumps(dict(issue_key=k, model="claude-opus-5-6", table=table, row_key=str(row), column=col, before=before, after=after, statement=f"UPDATE {table} SET {col}=? WHERE {pk}={row!r}", reason=reason, recheck=f"read back as {str(back)[:80]}"), ensure_ascii=False) + "\n")
def old(sql, *a): return sqlite3.connect(DB).execute(sql, a).fetchone()[0]
# forms of phrases judged again
K = "alias-of-rejudged-observation"
issue(K, "scripts/db.py adjudicate-term", "When an observation is judged again, its form stays under the first term and no verb moves or withdraws it", "adjudicate-term --observation-id 527 --outcome NOT-OURS", "Two forms: one moved, one turned into the phrase that names the term")
hand(K, "term_aliases", "form_id", 2683, "term_id", "TERM-166", "Finding 573: the phrase names the recess for feet and knees, not a counter. Solution: the form stands under the term of the new judgment")
O = q["grip.obs"]["observation_id"]; w = "Finding 566: 'sols glissants' names the opposite of the term and is judged not ours. Solution: the form holds the phrase of the same sentence that names the term"
if ("term_aliases", "2700", "alias", "dallage qui accroche") not in done:
    n = old("select notes from term_aliases where form_id = 2700")
    hand(K, "term_aliases", "form_id", 2700, "alias", "dallage qui accroche", w); hand(K, "term_aliases", "form_id", 2700, "observation_id", O, w)
    hand(K, "term_aliases", "form_id", 2700, "notes", re.sub(r"observation 527, REF-01147 at '[^']*'", f"observation {O}, REF-01147 at 'p. 7'", n), w)
r("cell2700", "correct-cell", "--table", "term_aliases", "--row", 2700, "--set", "alias_type=NARROWER", "--reason", "Paving is one kind of surface. Critic, pass 27, finding 566.")
# candidates set aside unread
K = "resolution-says-read-when-unread"
issue(K, "scripts/db.py resolve-candidate", "resolve-candidate writes 're-described from the source' into the note of every candidate it settles, also of one set aside without having been read", "resolve-candidate --candidate-id 62 --disposition OUT-OF-SCOPE", "Four notes said that a source had been read; corrected by hand")
for x in (62, 100, 103, 120):
    n = old("select notes from search_candidates where candidate_id = ?", x); a, b = n.rsplit("R15, re-described from the source: ", 1)
    if "run-5-topics-fr" in a[-90:]: hand(K, "search_candidates", "candidate_id", x, "notes", a + "set aside without reading the source, from its title and what this row already said: " + b, "Finding 570: nothing was retrieved for this candidate in the run. Solution: the note says so")
# edges
K = "edge-kind-not-amendable"
issue(K, "scripts/db.py relate-extraction", "No verb corrects the kind of the thing an edge points at", "relate-extraction (adds an edge, changes none)", "Eight edges of restated studies called the thing the source's own sample")
for x, w in ((144, "Gaines 2014"), (145, "Parmar 2021"), (147, "Nair 2022"), (148, "Nair 2022"), (149, "Gaines 2014"), (151, "Zazzi and Faragher 2018"), (152, "Nair 2022"), (169, "Drever 2017")):
    hand(K, "extraction_relations", "relation_id", x, "to_kind", "prior_source", f"Finding 571: what is found wanting is a matter of an earlier study ({w}) that the source restates, not of its own sample. Solution: prior_source")
# who is restated
K = "echo-of-not-amendable"
issue(K, "scripts/db.py amend-extraction --field echo_of", "echo_of is set only when a figure is written, so a restated author left out then cannot be named", "amend-extraction --field echo_of", "Restated studies and one standard named by hand")
w = "Findings 577 and 588: the quote or its table names who is restated and the column was empty. Solution: the name, as the source gives it"
for e, xs in {"Gaines 2014": (1432, 1442, 1443, 1444, 1459, 1461), "Parmar 2021": (1433, 1438, 1452), "Nair 2022": (1435, 1439, 1449, 1453, 1457, 1460), "Williams and Vouchilas 2013": (1436, 1441, 1446), "Shabha and Gaines 2013": (1437,), "Mostafa 2008": (1445,), "Zazzi and Faragher 2018": (1456, 1458), "Nilsson 2007": (1547,), "Canning 2015": (1548,), "IES (Illuminating Engineering Society of North America)": tuple(range(1286, 1315, 2))}.items():
    for x in xs: hand(K, "source_value_extractions", "extraction_id", x, "echo_of", e, w)
# a setting, a population note, a note on a reading
hand("setting-takes-a-reformat-only", "source_value_extractions", "extraction_id", 1529, "setting", old("select setting from source_value_extractions where extraction_id = 1529").replace(". More than two thirds of the students surveyed had trouble concentrating on the teacher because of other conversations", ". The survey of students is about rooms of this kind, not about this one"), "Finding 577: the share of students was attached to the one room that was measured. Solution: the setting says what the survey was about") if ("source_value_extractions", "1529", "setting") not in {d[:3] for d in done} else None
K = "population-note-cannot-be-corrected"
issue(K, "scripts/db.py amend-population-match", "amend-population-match appends to the note and cannot change a wrong sentence in it", "amend-population-match (study population)", "One sentence corrected by hand")
P = "session_2026-12-24-resea-REF-01060-ADHD"
hand(K, "evidence_population_match", "match_id", P, "study_population", "The same: 212 students surveyed, 27 of them interviewed, 25 people in the co-creation. The report gives one share, about 50 %, for attention disorders and generalised or social anxiety together (p. 16); how many have an attention disorder is not told.", "Finding 575: the report gives one 'environ 50 %' after both groups, not one for each. Solution: the sentence says so")
K = "scan-note-not-amendable"
issue(K, "scripts/db.py record-scan", "No verb amends the notes of a recorded reading", "record-scan (a second reading only)", "One sentence on the drawings corrected by hand")
n = old("select notes from source_scans where scan_id = 186"); A_ = "were looked at on page renders and agree with their captions."; B_ = "were looked at on page renders. They agree with their captions but for page 9, whose drawing is a section through an aisle and shows no corner (GAP-803)."
if A_ in n: hand(K, "source_scans", "scan_id", 186, "notes", n.replace(A_, B_).replace("(heights beside the toilet on page 13, 0.40 m beside a door on page 10)", "(among them heights beside the toilet and widths of corridor and passage on page 13, 0.40 m beside a door on page 10)"), "Critic's smaller items under finding 577: the drawing of page 9 does not show what its caption says, and page 13 holds more figures. Solution: the note says so")
r.end()
