"""The faults of the first reading. Settings are the readers' words, taken from their answers; the next reader is another. Resumable: fix1_ids.json."""
import sqlite3
from lib import *
r = Run("fix1_ids"); con = lambda: sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
WHY = "The second reader found the condition incomplete or wrong"
gone = {10010, 10063, 10064}
for n in ("a1", "a2", "a3", "b1", "b2"):
    for x in json.load(open(f"{W}/{n}_out.json"))["rows"]:
        i = x["id"]
        if x["ok"] is not False or i in gone: continue
        for f in x["faults"]:
            if f["field"] == "setting": r(f"s{i}", "correct-cell", "--table", "source_value_extractions", "--row", i, "--set", "setting=" + f["correct"], "--reason", WHY)
            if f["field"] == "role": r(f"r{i}", "amend-extraction", "--extraction-id", i, "--field", "figure_role", "--value", "finding", "--reason", "The second reader: the sentence reports and asks for nothing of its own")
for i in (10079, 10080, 10081):
    r(f"c{i}", "amend-extraction", "--extraction-id", i, "--field", "root_ref_id", "--clear", "--reason", "The handbook gives these words as a quotation of the decree; the text of the decree held as REF-01039 has no such words")
    r(f"e{i}", "amend-extraction", "--extraction-id", i, "--field", "echo_of", "--value", "DM 236/89, as the handbook quotes it", "--reason", "The second reader: given as words of the decree")
    r(f"t{i}", "amend-extraction", "--extraction-id", i, "--field", "root_type", "--value", "committee_assertion", "--reason", "The second reader: the work named is a rule")
    s, = con().execute("select setting from source_value_extractions where extraction_id=?", (i,)).fetchone()
    if f"s{i}" not in r.d: r(f"s{i}", "correct-cell", "--table", "source_value_extractions", "--row", i, "--set", "setting=" + s + "; the handbook gives it as words of DM 236/89; the text of the decree held here has no such words", "--reason", WHY)
r("c10059", "amend-extraction", "--extraction-id", 10059, "--field", "root_ref_id", "--clear", "--reason", "The figure comes from the city's handbook")
r("e10059", "amend-extraction", "--extraction-id", 10059, "--field", "echo_of", "--value", "Quaderno Tecnico del comune di Torino", "--reason", "The second reader: taken from the technical handbook of the city")
r("t10059", "amend-extraction", "--extraction-id", 10059, "--field", "root_type", "--value", "committee_assertion", "--reason", "The second reader: a municipal rule book")
r("k9973", "amend-extraction", "--extraction-id", 9973, "--field", "comparator", "--value", "approx", "--reason", "The second reader: 160 cm is given as an average")
r("k10133", "amend-extraction", "--extraction-id", 10133, "--field", "comparator", "--value", "=", "--reason", "The second reader: 'about' governs the 10 mm only")
def drop(i, codes, why):
    for k, a, b, d in con().execute("select link_id,identity_code,icf_code,needs_code from v_live_lens_links where extraction_id=?", (i,)).fetchall():
        if (a or b or d) in codes: r(f"d{i}{a or b or d}", "retire-lens-link", "--link-id", k, "--reason", why)
OTHER = "The second reader: the group belongs to the other half of the sentence"
drop(10045, ("MOB", "d410", "A-STABLE"), OTHER); drop(10046, ("BLIND", "b210", "A-NOSIGHT"), OTHER); drop(10048, ("MOB", "d450", "A-TIME"), OTHER); drop(10049, ("LMB", "d445", "A-REACH"), OTHER)
drop(10050, ("BLIND", "b210", "A-NOSIGHT"), OTHER); drop(10051, ("MOB", "d465", "A-REACH"), OTHER); drop(10057, ("d450", "A-EFFORT"), OTHER)
for i in (10097, 10099): drop(i, ("A-REACH",), "The second reader: it is about burns, not about reach")
def add(i, codes, text, reason):
    for x in codes: r(f"a{i}{x}", "add-lens-link", "--extraction-id", i, "--identity" if x.isupper() and "-" not in x else "--needs" if "-" in x else "--icf", x, "--basis", "context", "--basis-text", text, "--basis-reason", reason)
if "a10123d530" not in r.d: drop(10123, ("MOB", "d420", "A-REACH"), "The reason belongs to a grab bar") if False else None
add(10123, ("d530",), "sedia a ruote", "A person reaches the flush button from the toilet at that height"); drop(10123, ("d420",), "The second reader: a flush button is reached and pressed, not moved over with")
add(10205, ("MOB", "d450", "A-STABLE"), "problemi di orientamento o mobilità", "A person who walks with difficulty holds on to the bars"); drop(10205, ("BLIND", "b210"), "The second reader: the passage speaks of holding on and of seeing to the sides, not of contrast"); add(10205, ("b114",), "orien- tamento", "Seeing to the sides helps a person know where they are on the stair")
# rows written again: wrong subject, or a relation that quotes the other half
for i, w in ((10010, "Filed under where a lowered kerb must be; the sentence is about dangerous slopes. Written again under ramp gradient"), (10063, "Filed under the way into a pool; it is a step at a shop door. Written again under level difference"), (10064, "Filed under upkeep; the sentence blames the material. Written again under tactile paving"), (10046, "Its relation quotes the other shortfall. Written again")): r(f"x{i}", "retire-extraction", "--extraction-id", i, "--reason", w)
t, = con().execute("select translation_id from translations where source_table='source_value_extractions' and source_column='claim_text' and source_row_key='10060' and superseded_by_translation_id is null").fetchone()
r("en10060", "record-translation", "--source-table", "source_value_extractions", "--source-column", "claim_text", "--source-row-id", 10060, "--supersedes", 5578, "--target-language", "EN", "--stage", "judgment", "--text", "Place them at the start and end of the roadside strips used for parking, so that they are near the pedestrian crossing.", "--translator-kind", "model", "--translator-name", "Claude, second reader of run 32")
s, = con().execute("select setting from source_value_extractions where extraction_id=10203").fetchone()
if "s10203" not in r.d: r("s10203", "correct-cell", "--table", "source_value_extractions", "--row", 10203, "--set", "setting=" + s + "; the text beside the table says that railings of at most 90 cm only are allowed along the flight", "--reason", "The second reader: the source contradicts itself")
r.end()
