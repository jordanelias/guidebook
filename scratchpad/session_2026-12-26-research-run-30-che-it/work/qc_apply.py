"""The adjudicator's corrections of run 30, on the scratch copy. Resumable: qc_ids.json. After it: load.py Q REF-01261."""
import os, sqlite3
os.environ["WHO"] = "Claude, adjudicator of run 30"
from lib import *
r = Run("qc_ids"); con = lambda: sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
X, P, D, A = "source_value_extractions", "REF-01260", "REF-01261", "Adjudicator of run 30: "
get = lambda t, k, i, c: con().execute(f"select {c} from {t} where {k}=?", (i,)).fetchone()[0] or ""
def cell(key, t, i, c, new, why): r(key, "correct-cell", "--table", t, "--row", i, "--set", f"{c}={new}", "--reason", A + why)
def link(i, code): return [z[0] for z in con().execute("select link_id from v_live_lens_links where extraction_id=? and coalesce(identity_code,icf_code,needs_code)=?", (i, code))]
def drop(i, code, why):
    for l in link(i, code) if f"dl{i}{code}" not in r.d else (): r(f"dl{i}{code}", "retire-lens-link", "--link-id", l, "--reason", A + why)
def add(i, f, code, *a): r(f"nl{i}{code}", "add-lens-link", "--extraction-id", i, f, code, *a)
M = "session_2026-12-26-resea-REF-01260-"
# 1183: the list and the author's own words do not agree
W1 = "1183: the organiser's list files the second author under visual disabilities, while her own words beside it call her a deaf woman; the notes did not say so"
cell("pDEAF", "evidence_population_match", M + "DEAF", "mismatch_note", "One of the two authors calls herself a deaf woman, in her own words in the organiser's list of members; the list files her under visual disabilities. Which is right is not decided here. Other members stand in the list under hearing disabilities.", W1)
cell("pBLIND", "evidence_population_match", M + "BLIND", "mismatch_note", "The organiser's list has members under visual disabilities, one of the two authors among them; in her own words beside it she speaks of being deaf and not of her sight. What blind members said of this text is not told.", W1)
cell("pDEAFBLIND", "evidence_population_match", M + "DEAFBLIND", "mismatch_note", "Asked for by name in the petition. No member is called deafblind on the pages read. One of the two authors stands in the organiser's list under visual disabilities and calls herself a deaf woman; whether she is deafblind is not told and is not concluded here.", W1)
r("prov", "amend-source", "--ref-id", P, "--field", "co1_provenance", "--replacement", "Petition of the commission on accessibility, information and mobility of the session of persons with disabilities 2026. Its authors, Sina Eggimann and Tatjana Binggeli, are two of the 44 disabled people elected to the session. The organiser's list of members gives Eggimann under physical disabilities. Binggeli calls herself a deaf woman in her own words there, while the list files her under visual disabilities; which is right is not decided here. The organiser, Pro Infirmis, says that the members decided on the content and wrote the petitions (its pages on the session and on the 44 members, fetched 2026-12-26). The heads of the four commissions were members of parliaments.", "--reason", W1)
# 1184: what the slides do not say
OLD, NEW = "as this summary of the rules of 2020 gives it", "as this summary of the Swiss rules, made in 2020, gives it"; B = "Switzerland; buildings open to the public, blocks of flats and workplaces, "
for i, in con().execute(f"select extraction_id from {X} where ref_id=? and retired_at is null and extraction_id between 9470 and 9556 order by 1", (D,)).fetchall():
    if f"s{i}" in r.d: continue
    s = get(X, "extraction_id", i, "setting"); assert s.startswith(B + OLD), (i, s)
    out = i <= 9475
    cell(f"s{i}", X, i, "setting", s.replace(B + OLD, "Switzerland, " + NEW if out else B + NEW), "1184: 2020 is the year the file was made, not the year of the rules" + ("; the kinds of building are those of the norm SIA 500, and the slides put parking and ways outdoors under another norm as well" if out else ""))
for i in range(9470, 9476): r(f"e{i}", "amend-extraction", "--extraction-id", i, "--field", "echo_of", "--value", "Norma SIA 500 or SN 640 075; the slides do not say which", "--reason", A + "1184: slide 9 puts parking and pavements under the norm SN 640 075, and no slide says which norm a measure comes from")
# 1185: the relation of the retired row now carries that row's own sentence (the schema lets only a same-case judgment be withdrawn)
r("rel1242", "correct-cell", "--table", "extraction_relations", "--row", 1242, "--set", "to_label=le informazioni sono spesso esclusivamente acustiche", "--set", "quote=le informazioni sono spesso esclusivamente acustiche", "--reason", A + "1185: it carried the words of another sentence; its row is retired and row 9559 stands in its place")
# 1186
for i, words, why in ((9428, "jævn fast belægning", "A wheel sinks in or catches on ground that is loose or uneven"), (9500, "persone in carrozzella", "A door that opens outwards takes no floor from the room in which a wheelchair must turn")):
    for f, x in (("--identity", "MOB"), ("--icf", "d465"), ("--needs", "A-REACH")):
        drop(i, x, "1186: the report on the size of wheelchairs does not speak of this, and the reason was that of a width"); add(i, f, x, "--basis", "context", "--basis-text", words, "--basis-reason", why)
# 1187
cell("al3859", "term_aliases", 3859, "alias_type", "BROADER", "1187: the guide uses the plural for ordinary cushions, which it calls mostly not big enough for older children and adults; the term is the big one")
r("ad1758", "adjudicate-term", "--observation-id", 1758, "--outcome", "NAMES-EXISTING", "--term-id", "TERM-597", "--rationale", "Adjudicator of run 30, in place of the two earlier decisions on this word (a synonym; not ours): the plural here names ordinary cushions for care, which the guide says are mostly not big enough for older children, young people and adults. It is the wider word; the term is the big, firm one.")
r("g1269", "amend-gap", "--gap-id", "GAP-1269", "--append-note", "Two rows of run 29 now hold one occurrence: forms 3862 and 3866, the same word under TERM-595. One should go when a verb can withdraw an alias. The first letters of form 3873 carry the article ('Gli allarmi antincendio'); no verb corrects the word itself.")
# 1189
r("n1004", "amend-source", "--ref-id", "REF-01004", "--field", "notes", "--replacement", "Nobody has asked the Internet Archive for a copy yet. On 2026-12-26 its address that tells whether a copy exists answered other sessions, while its saved pages could not be fetched from the place where the research runs. The question whether a copy exists is still to be asked.", "--reason", A + "1189: the note said that the archive refuses to be asked; no request had been made, and the address for asking answers")
# 1190
r("ctype", "amend-source", "--ref-id", P, "--field", "co1_source_type", "--replacement", "dpo_position_statement", "--reason", A + "1190: the cell was empty; a petition in which elected disabled people say what they ask for is a statement of position, the nearest of the three kinds")
r("pnote", "amend-source", "--ref-id", P, "--field", "notes", "--replacement", "The petition is in Italian here; the organiser publishes it in other languages too, and does not say which text came first. The other versions were not read. The session is a gathering of elected disabled people that Pro Infirmis organises; it is not itself an organisation of disabled people.", "--reason", A + "1190: only the note on the search said that the Italian is one of several language versions")
# 1191
if "scan" not in r.d: cell("scan", "source_scans", 287, "notes", get("source_scans", "scan_id", 287, "notes") + " Not recorded: three counts of people who meet barriers (50'000, 1.6 million and 80 million, slide 4; for which places the text does not say); the sizes from which the federal law applies (more than 8 flats, more than 50 workplaces, slide 7), which are no measures of a building; 37 cm in the drawing of slide 23, by the washbasin, which nothing explains.", "1191: the note did not say what was left out")
# 1192
for a, w in ((3895, "the words mean any free area; here a strip beside a parking bay"), (3896, "the words mean any free room; here the floor of a kitchen"), (3874, "the petition asks for systems with which deaf and deafblind people talk with rescuers; a button is one part of such a system")): cell(f"al{a}", "term_aliases", a, "alias_type", "BROADER", "1192: " + w)
# 1193: touch only where the sentence names touch or vibration
T = "1193: the words quoted name the people and not touch"
for i in (9525, 9526, 9527, 9528, 9562): drop(i, "A-TACTILE", T)
for i, w in ((9525, "sistemi di guida tattili"), (9526, "allarmi vibranti"), (9528, "sistemi tattili o vibranti")): add(i, "--needs", "A-TACTILE", "--basis", "named_in_text", "--basis-text", w)
# 1194
cell("c955", "search_candidates", 955, "notes", "Fetched on 2026-12-26 (address and checksum in the retrieval log), 28 pages, not read. A search of its whole text for numbers with cm, mm, m, lux or per cent found none.", "1194: the note did not say how it was known that the leaflet gives no measures")
cell("c956", "search_candidates", 956, "notes", "Not read: on 2026-12-26 the address gave a web page in place of the file. The title here is put together from the address; the real title was not seen, nor what the thesis is about.", "1194: the title was not said to come from the address")
cell("c954", "search_candidates", 954, "notes", "Fetched on 2026-12-26 (address and checksum in the retrieval log), 42 pages; only the first page was read. Amendments that speak in the name of disabled people in Ticino, on political rights first; the word accessibile stands in it many times. To be read for what it asks of buildings. The guess of tier 1 rests on that first page alone; who wrote the amendments is still to be shown.", "1194: the guess of the tier rests on one page")
# 1195
r("t598", "amend-term", "--term-id", "TERM-598", "--field", "definition", "--replacement", "A way out of a building in danger that disabled people can use without meeting barriers.", "--reason", A + "1195: the petition speaks of barriers and does not name steps")
r("t599", "amend-term", "--term-id", "TERM-599", "--field", "definition", "--replacement", "Radius of the bend of a way where it changes direction.", "--reason", A + "1195: the slide speaks of ways and names no ramp")
# the English of the two titles
for t, w in ((5304, "Read against the title on page 1"), (5305, "Read against slide 1; 'senza ostacoli' is 'without obstacles'")): r(f"rv{t}", "review-translation", "--translation-id", t, "--verdict", "reviewed", "--reviewer-kind", "model", "--reviewer-name", os.environ["WHO"], "--reason", w)
r("pnote2", "amend-source", "--ref-id", P, "--field", "notes", "--replacement", "The text read is the Italian one; the organiser publishes the petition in other languages too. The other versions were not read, and which text came first is not known here. The session is a gathering of elected disabled people that Pro Infirmis organises; it is not itself an organisation of disabled people.", "--reason", A + "1190: the first wording said that the organiser does not tell which text came first, which was not looked up")
r.end()
