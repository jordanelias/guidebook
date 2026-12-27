"""The adjudicator's corrections, run 36. Resumable: qc_ids.json."""
import sqlite3
from lib import *
os.environ.setdefault("WHO", "Claude, adjudicator of run 36")
r = Run("qc_ids"); X = "source_value_extractions"
c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True); touched = []
COL = {"BLIND": "--identity", "AUT": "--identity", "MOB": "--identity", "DEAFBLIND": "--identity"}
flag = lambda k: COL.get(k) or ("--needs" if k.startswith("A-") else "--icf")
def link(i, k, text, reason, ref, why, basis="context", old=True):
    """The link to code k on row i, withdrawn and written again: the cells that say what it rests on have no verb that changes them in place."""
    if old and f"r{i}.{k}" not in r.d:
        l = [z[0] for z in c.execute("select link_id from v_live_lens_links where extraction_id=? and ? in (identity_code,icf_code,needs_code)", (i, k))]
        if len(l) != 1: r.fails.append((f"r{i}.{k}", f"{len(l)} live links")); return
        r(f"r{i}.{k}", "retire-lens-link", "--link-id", l[0], "--reason", why)
    r(f"a{i}.{k}", "add-lens-link", "--extraction-id", i, flag(k), k, "--basis", basis, "--basis-text", text, *(["--basis-reason", reason, "--connection-ref", ref] if basis == "context" else []))
    if i not in touched: touched.append(i)
def cell(key, table, row, col, val, why): r(key, "correct-cell", "--table", table, "--row", row, "--set", f"{col}={val}", "--reason", why)
# 1319, 1320: the regulation names no group, so it cannot be the source of the connection; held sources are
W1 = "Finding 1319: the regulation names no group, so it is not the source of the connection; a held source is"
AU = "The regulation names no group. The autistic adults asked in REF-01140 were troubled most often by noise and light, and spoke for control over what the senses meet"
for i, t in {11405: "estímulos sensoriales", 11421: "estímulos sensoriales", 11422: "estímulos sensoriales", 11423: "dichos estímulos", 11430: "necesidades sensoriales", 11441: "estímulos sensoriales", 11442: "estímulos sensoriales"}.items():
    for k in ("AUT", "b156", "A-STIMULUS"): link(i, k, t, AU, "REF-01140", W1 + ("; and finding 1320: the words quoted are not those of this clause" if i in (11423, 11430) else ""))
for i, t in {11420: "recursos táctiles", 11429: "en audio o táctil"}.items():
    for k in ("BLIND", "b210", "A-NOSIGHT"): link(i, k, t, "The regulation names no group. REF-01139 asks, for people with a visual impairment, that signs can also be read by touch, and that sound may complete them", "REF-01139", W1)
for k in ("MOB", "d465"): link(11406, k, "movilidad", "The principle names mobility and no group. REF-01028 asks that a wheelchair user can come up to a device", "REF-01028", W1)
link(11406, "A-REACH", "el alcance", None, None, "The principle itself names reach", basis="named_in_text")
# 1321, 1325: the basis words of run 35's links, in full
for i in range(11013, 11020):
    for k in ("BLIND", "b210", "A-NOSIGHT"): link(i, k, "synshandicappede med en synsrest", "The section says that its advice is above all for people with a visual impairment who have some sight left", "REF-01270", "Finding 1321: the words quoted left out that these people have some sight left")
DB = "synshandicappede med nedsat hørelse, herunder døvblinde"; W2 = "Finding 1325: the words quoted were cut short"
for k in ("BLIND", "b210", "A-NOSIGHT", "DEAFBLIND"): link(11043, k, DB, "The opening sentence of the section names them among those its advice is above all for", "REF-01270", W2, old=k != "DEAFBLIND")
for i in (10925, 10926): link(i, "b250–b279", "personer med anden sansemæssig funktionsnedsættelse", "Section 4.2.3 describes these people, some of whom have a reduced sense of touch, and says this of what they need", "REF-01270", "Finding 1325: the reason said for whom the materials are, which the section does not")
for i in touched: r(f"p{i}", "amend-extraction", "--extraction-id", i, "--field", "extraction_status", "--value", "preliminary", "--reason", "Its links were rewritten by the adjudicator of run 36; to be read again")
# 1323, 1324
cell("m986", "evidence_population_match", "session_2026-09-16-resea-REF-00986-MOB", "mismatch_note", "Ten able-bodied people who had trained one week before, not wheelchair users. The authors name this as a limitation. They cite an earlier study in which the force in the shoulder joint did not differ between able-bodied people and people with paraplegia, and was higher in people with tetraplegia.", "Finding 1323: read from page 7 of the study")
cell("l1573", "extraction_relations", 1573, "to_label", "high force of one shoulder muscle over a longer time", "Finding 1324: the longer time is of the muscle force, not of the slope")
# 1326 and the adjudicator's own: settings
ST = lambda i: c.execute(f"select setting from {X} where extraction_id=?", (i,)).fetchone()[0]
def sub(i, a, b, why, tail=""):
    s = ST(i)
    if f"s{i}" in r.d: return
    if a not in s: r.fails.append((f"s{i}", "words not found")); return
    cell(f"s{i}", X, i, "setting", s.replace(a, b) + tail, why)
OLD = "in new streets and buildings, and in existing ones only on renovation or works (art. 7.3)"
NEW = "developed public spaces newly built, and existing ones when they are renovated (art. 7.3); new buildings, large works on existing ones, and in other works only the parts the work touches (art. 7.3)"
T = {11421: "; such designs are to be promoted, not required; either this or information in advance", 11422: "; such designs are to be promoted, not required; either this or control of the stimuli", 11423: "; where the activities of daily life are carried out"}
for i in (11419, 11420, 11421, 11422, 11423, 11424): sub(i, OLD, NEW, "Finding 1326: article 7.3 sets large works apart from other works" + ("; and the condition in the clause" if i in T else ""), T.get(i, ""))
sub(11426, "; an old building that is left as it is owes nothing", "", "Finding 1326: the article does not say it")
sub(11463, "what a team should judge, beside coming in, being received and using the toilet", "a use the guide finds it interesting to think of including in what a team judges, beside coming in, being received and using the toilet", "Page 42 says no more than that")
for i in (11454, 11455):
    w = "The principles of pages 18 to 21 are introduced on page 18 as those of that study, as rows 11452 and 11453 say"
    r(f"e{i}", "amend-extraction", "--extraction-id", i, "--field", "echo_of", "--value", "Belinchón y cols., 2014", "--reason", w)
    r(f"rr{i}", "amend-extraction", "--extraction-id", i, "--field", "root_ref_id", "--clear", "--reason", w)
    r(f"rt{i}", "amend-extraction", "--extraction-id", i, "--field", "root_type", "--value", "untraced", "--reason", w)
# gaps
G = {z[0]: z[1] for z in c.execute("select gap_id,description from gaps where gap_id in ('GAP-1365','GAP-1366','GAP-1368')")}
def gap(g, a, b, why):
    if g in r.d: return
    if a not in G[g]: r.fails.append((g, "words not found")); return
    cell(g, "gaps", g, "description", G[g].replace(a, b), why)
gap("GAP-1365", "The catalogue of pictograms for signs that the decree 707/2026 orders is due by September 2029.", "The decree 707/2026 (second additional provision) has a working group propose a catalogue of pictograms for signs within three years of publication, so by September 2029; the ministry is then to approve it.", "Finding 1326: a proposal is due then, not the catalogue")
gap("GAP-1366", "is not said, and no source held was looked up for it. Another sign beside the colour (a word, an arrow, a shape) is not proposed there.", "is not said there. Sources held speak against colour by itself: REF-00992 asks that red and green not be used together to show on and off (row 2134), REF-01069 says that people who do not tell red from green see red as dark grey (row 5829), REF-01207 asks that colours can be told apart by colour-blind people (row 4935). The team also proposes a notice of welcome over the way in (row 11491), so colour would not stand alone there; for the way out nothing beside the colour is proposed.", "The adjudicator looked up the sources held, and page 119 does propose a notice over the entrance")
gap("GAP-1368", "No page of a body of autistic people, and none of the occupational therapists' colleges, came up.", "No page of a body of autistic people, and none of the occupational therapists' colleges, came up; that does not show that there is none: Autismo España stood only as last words in a search for another body (search 739), and the colleges in one search full of words on bathrooms (search 743). Each is owed a search of its own.", "The wording of the two searches was not fit to show an absence")
r("cand", "add-candidate", "--exec-id", 739, "--suggested-slug", "intellectual-disability-built-environment-design", "--disposition", "PENDING-VERIFICATION", "--title", "Accesibilidad cognitiva en los centros educativos (Belinchón y cols., 2014)", "--locator", "https://www.larioja.org/edu-aten-diversidad/es/materiales-recursos/recursos-accesibilidad-cognitiva.ficheros/1767555-Accesibilidad-cognitiva-en-los-centros-educativos.pdf", "--locator-status", "UNVERIFIED", "--tier-guess", 3, "--surfaced-in", f"retrieval-log/{S}/2d616c31dd5ea181.json", "--surfaced-quote", "1767555-Accesibilidad-cognitiva-en-los-centros-educativos.pdf", "--notes", "Listed by searches 739 and 747; not fetched. By its title the work from which REF-01273 takes its principles (rows 11449, 11452 to 11455, 11508); to be read before those rows are taken as the guide's own finding.")
cell("a4096", "term_aliases", 4096, "alias_type", "BROADER", "The words name any information on safety; the term is such information that everyone can understand")
r.end()
