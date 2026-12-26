"""What the last reader found: one reason and one sentence of the questions on slope to the side. Resumable: fix4_ids.json."""
import sqlite3
from lib import *
r = Run("fix4_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
if "d450" not in r.d:
    k, = c.execute("select link_id from v_live_lens_links where extraction_id=10007 and icf_code='d450'").fetchone()
    r("d450", "retire-lens-link", "--link-id", k, "--reason", "The last reader: the reason widened what the Belgian guide says, which speaks of a ramp only")
r("n450", "add-lens-link", "--extraction-id", 10007, "--icf", "d450", "--basis", "context", "--basis-text", "sicurezza pedonale per tutti", "--basis-reason", "The handbook asks for this strip for everybody who goes on foot; the Belgian guide says that a slope to the side on a ramp, together with the climb, asks too much effort and strength of a person who walks with difficulty", "--connection-ref", "REF-01254")
A, B = "Neither names a test, and so the mark is weak.", "Neither names a test. The handbook takes the figure from the law, and no study held confirms it, and so the mark is weak."
G = [(48, "MOB", "d465", "A-REACH"), (49, None, None, "A-EFFORT"), (50, "BLIND", "b210", "A-NOSIGHT"), (51, None, "d450", None)]
for g, i, f, n in G:
    t, = c.execute("select detail from determination_gates where gate_id=?", (g,)).fetchone()
    assert A in t; t = t.replace(A, B)
    if g == 51: t = t.replace("No slope to the side is better still. ", "").replace("says that a slope to the side of a ramp asks too much effort and strength", "says that a slope to the side of a ramp, together with the climb, asks too much effort and strength")
    r(f"r{g}", "resolve-determination-gate", "--gate-id", g, "--rationale", "The last reader: one sentence gave the wrong reason for the weak mark, and the one on walking said more than is held; a corrected question takes its place")
    r(f"n{g}", "raise-determination-gate", "--verdict", "QUESTION", "--parameter-id", 34, *[y for k, v in (("--identity", i), ("--icf", f), ("--needs", n)) if v for y in (k, v)], "--detail", t)
r.end()
