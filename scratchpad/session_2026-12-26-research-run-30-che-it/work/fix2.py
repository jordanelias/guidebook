"""The faults of the second reading. Resumable: fix2_ids.json."""
import sqlite3
from lib import *
r = Run("fix2_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
A = {x["id"]: x for x in json.load(open(f"{W}/again_1_out.json"))["rows"]}
def put(i, s, why): r(f"s{i}", "correct-cell", "--table", "source_value_extractions", "--row", i, "--set", "setting=" + s, "--reason", why)
for i in (9459, 9460, 9461): put(i, [f["correct"] for f in A[i]["faults"]][0], "The second reader found that the paragraph covers shared ways and outdoor stairs only")
put(9561, "buildings, facilities and outdoor spaces open to the public, Switzerland; asked for by the session of disabled people of 2026; in lifts and in an emergency", "The second reader found that lifts had been left out")
r("b9562", "add-lens-link", "--extraction-id", 9562, "--icf", "b210", "--basis", "named_in_text", "--basis-text", "Persone con disabilità visive e uditive")
for i, s in c.execute("select extraction_id, setting from source_value_extractions where created_by_session=? and retired_at is null and setting like '%reached by a lift%'", (S,)).fetchall(): put(i, s.replace("reached by a lift", "reached by a lift or the like"), "Paragraph 53 says lift or the like")
for i, s in c.execute("select extraction_id, setting from source_value_extractions where created_by_session=? and retired_at is null and figure_role='finding' and ref_id='REF-01260' and setting like '%asked for by the%'", (S,)).fetchall(): put(i, s.replace("asked for by the session", "petition of the session"), "The row says what the petition finds, not what it asks for")
q, loc = json.load(open(W + "/ctx.json"))["O"]["l2"][1:]
o = r("v.o", "observe-term", "--ref-id", "REF-01261", "--surface-form", "Verifica dell’accessibilità nelle domande di costruzione", "--language", "IT", "--locator", "slide 27", "--context-quote", "Verifica dell’accessibilità\nnelle domande di costruzione".replace("\n", " "))
n = o and r("v.t", "add-term", "--from-observation", o["observation_id"], "--canonical-en", "check of accessibility in building applications", "--definition", "Whether plans handed in for a building permit are examined for access for disabled people, and what is found.", "--domain", "method", "--attestation", "other_source", "--distinct-from", "TERM-094", "--distinct-from", "TERM-355", "--rationale", "Held are an audit on site (TERM-094) and a certified person who examines plans (TERM-355); neither is the check of applications as such.")
if n:
    r("v.d", "decline-parameter", "--term-id", n["term_id"], "--reason", "Whether plans are examined, not a quantity.")
    r("v.x", "retire-extraction", "--extraction-id", 9557, "--reason", "Filed under a certified person, whom the slide does not name; written again under the check of applications")
    t = json.load(open(W + "/term_ids.json")); t["T:check"] = n["term_id"]; json.dump(t, open(W + "/term_ids.json", "w"))
r.end()
