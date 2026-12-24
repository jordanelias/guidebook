"""What the last reader asked for, word for word, and the two phrases of REF-00468 left open since November. Resumable: last_ids.json."""
from lib import *
from hand import hand
r = Run("last_ids"); F = json.load(open(W + "/review_part_5_out.json"))["faults"]; X = "source_value_extractions"
for f in F:
    if f["field"] == "setting": hand("setting-not-correctable", X, "extraction_id", int(f["id"]), "setting", f["correct"], "Last reader: " + f["problem"][:300])
import sqlite3
one = lambda q, *a: sqlite3.connect(os.environ["GUIDEBOOK_DB_PATH"]).execute(q, a).fetchone()[0]
n = one("select notes from source_value_extractions where extraction_id=4133")
hand("note-not-correctable", X, "extraction_id", 4133, "notes", n.replace("A remark of the authors; no person of small stature was tested as such.", "A remark of the authors; the report does not say whether anybody of small stature was among those tested."), "The report does not say that nobody of small stature was tested.")
r("c60", "correct-cell", "--table", "connections", "--row", "CON-0060", "--set", "description=" + [f for f in F if str(f["id"]) == "CON-0060"][0]["correct"], "--reason", "Last reader: 'more speech' read as an amount of speech.")
r("g954", "amend-gap", "--gap-id", "GAP-954", "--append-note", "In place of the sentence above that the study gives no figure for 350 ms: the text of the study gives no number for 350 ms; its figure 2 shows the results there, for every group between those without echo and those at 500 ms.")
d = one("select description from gaps where gap_id='GAP-957'")
hand("gap-text-not-correctable", "gaps", "gap_id", "GAP-957", "description", d.replace("All rows on reverberation time that name a need are filed so, in earlier runs too.", "All rows on reverberation time that name a need are filed so, in earlier runs too, except extraction 1551, which is filed under A-NOSIGHT."), "One row is filed otherwise (last reader).")
for l in (12246, 12247, 12248, 14157, 14158, 14159): r(f"l{l}", "correct-cell", "--table", "extraction_lens_links", "--row", l, "--set", "basis_reason=The section is headed 'Urinals for Persons with Ambulant Mobility Impairment'.", "--reason", "The Code names the group in the heading of section 5.5 (last reader).")
r("o97", "adjudicate-term", "--observation-id", 97, "--outcome", "NAMES-EXISTING", "--term-id", "TERM-003", "--rationale", "Read whole: the section uses the phrase for the room of every kind of turn; the full turn is held as the turning circle.")
r("a97", "add-alias", "--term-id", "TERM-003", "--observation-id", 97, "--alias-type", "BROADER", "--attestation", "other_source")
r("o98", "adjudicate-term", "--observation-id", 98, "--outcome", "NAMES-EXISTING", "--term-id", "TERM-002", "--rationale", "The width of a way at a right-angled turn; its figures are filed under corridor width with the turn in the setting.")
r("a98", "add-alias", "--term-id", "TERM-002", "--observation-id", 98, "--alias-type", "NARROWER", "--attestation", "other_source")
r.end()
