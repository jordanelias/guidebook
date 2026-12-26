"""The faults of the reading after the adjudicator, in its reader's words. Resumable: fix5_ids.json."""
import sqlite3
from lib import *
r = Run("fix5_ids"); X = "source_value_extractions"; c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
WHY = "Reading of run 27 after the adjudicator: "
B = "Some people with a balance disorder or a hip replacement cannot walk up a ramp and need a stair or a lift beside it"
for l, i, n, t in c.execute("select link_id, icf_code, needs_code, basis_text from v_live_lens_links where extraction_id=8455 and (icf_code='d450' or needs_code='A-STABLE')").fetchall():
    r(f"rl{l}", "retire-lens-link", "--link-id", l, "--reason", WHY + "the reason did not say what the report says of these people")
    r(f"nl{l}", "add-lens-link", "--extraction-id", 8455, *(["--icf", i] if i else ["--needs", n]), "--basis", "context", "--basis-text", t, "--basis-reason", B)
r("d450", "add-lens-link", "--extraction-id", 8535, "--icf", "d450", "--basis", "context", "--basis-text", "slipvrij oppervlak", "--basis-reason", "A foot slips on a wet floor")
r("s8604", "correct-cell", "--table", X, "--row", 8604, "--set", "setting=" + [z["correct"] for x in json.load(open(W + "/qc_read_out.json"))["rows"] if x["id"] == 8604 for z in x["faults"]][0], "--reason", WHY + "the setting did not say what the remote control stands in for")
r("t4597", "review-translation", "--translation-id", 4597, "--verdict", "reviewed", "--reviewer-kind", "model", "--reviewer-name", "Claude, reading instance after the adjudicator of run 27", "--reason", f"scratchpad/{S}/work/qc_read_out.json")
for g, k, fl in ((21, "q24", ["--identity", "MOB", "--icf", "d465", "--needs", "A-REACH"]), (19, "q24w", ["--icf", "d450", "--needs", "A-STABLE"])):
    d = c.execute("select detail from determination_gates where gate_id=?", (g,)).fetchone()[0]; a = "the American rule allows 13 mm."
    assert a in d
    r(f"g{g}", "resolve-determination-gate", "--gate-id", g, "--rationale", WHY + "the question left out that the American rule asks for a bevelled edge above 6.4 mm; a question that says so takes its place")
    r(k, "raise-determination-gate", "--verdict", "QUESTION", "--parameter-id", 24, *fl, "--detail", d.replace(a, "the American rule allows 13 mm, with the part above 6.4 mm bevelled."))
r.end()
