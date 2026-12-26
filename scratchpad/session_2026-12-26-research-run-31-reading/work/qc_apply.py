"""The adjudicator's corrections of run 31, on the scratch copy. Resumable: qc_ids.json. Before it: load.py Q REF-01263 (one row that was left out)."""
import os, sqlite3
os.environ["WHO"] = "Claude, adjudicator of run 31"
from lib import *
r = Run("qc_ids"); con = lambda: sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
A = "Adjudicator of run 31: "; X = "source_value_extractions"
def cell(key, t, i, c, new, why): r(key, "correct-cell", "--table", t, "--row", i, "--set", f"{c}={new}", "--reason", A + why)
def drop(i, codes, why):
    for l, x in con().execute("select link_id,coalesce(identity_code,icf_code,needs_code) from v_live_lens_links where extraction_id=? and created_by_session=?", (i, S)).fetchall():
        if x in codes and f"d{i}{x}" not in r.d and f"n{i}{x}" not in r.d: r(f"d{i}{x}", "retire-lens-link", "--link-id", l, "--reason", A + why)
def add(i, codes, text, reason, src=None):
    for x in codes: r(f"n{i}{x}", "add-lens-link", "--extraction-id", i, "--identity" if x.isupper() and "-" not in x else "--needs" if "-" in x else "--icf", x, "--basis", "context", "--basis-text", text, "--basis-reason", reason, *(["--connection-ref", src] if src else []))
def swap(i, old, new, text, reason, why, src=None): drop(i, old, why); add(i, new, text, reason, src)
WC, WK, SEE = ("MOB", "d465", "A-REACH"), ("d450", "A-STABLE"), ("BLIND", "b210", "A-NOSIGHT")
wu, pm, pv = "wheelchair user", "person with reduced mobility", "person with a visual impairment"
# 1207: the body the handbook thanks above all others
r("credit", "correct-source", "--ref-id", "REF-01255", "--contributor", 'corp|subcommissie " personen met beperkte mobiliteit "')
# 1208: how the edition in force was reached
r("s619", "amend-search", "--exec-id", 619, "--append-note", "The saved list of this search holds the handbook's web pages up to the edition of 2022, not the text that was admitted. On 2026-12-26 the edition of April 2026 was reached from the publisher's own list of its editions (retrieval-log/session_2026-12-26-research-run-31-reading/c0a407c7c2f966ed.html), by following up the lead of 2022.")
# 1210
swap(9615, WC, ("MOB", "d465", "A-EFFORT"), wu, "A slope costs a person who uses a wheelchair effort and is hard to control", "1210: the row is about a slope across, not about room to pass or turn", "REF-01161")
# the source first put here (REF-01161) tried slopes along the way only; the handbook of the Brussels region speaks of the slope across
for i in (9591, 9615):
    if f"y{i}" not in r.d:
        for l, x in con().execute("select link_id,coalesce(identity_code,icf_code,needs_code) from v_live_lens_links where extraction_id=? and connection_ref_id='REF-01161'", (i,)).fetchall(): r(f"x{i}{x}", "retire-lens-link", "--link-id", l, "--reason", A + "the source named tried slopes along the way and none across it")
        r.d[f"y{i}"] = {}
    for x in ("MOB", "d465", "A-EFFORT"): r(f"z{i}{x}", "add-lens-link", "--extraction-id", i, "--identity" if x == "MOB" else "--icf" if x == "d465" else "--needs", x, "--basis", "context", "--basis-text", wu, "--basis-reason", "A slope across the way tires a person who uses a wheelchair and can tip it", "--connection-ref", "REF-01255")
swap(9683, WC, ("MOB", "d450", "A-TIME"), pm, "A person who moves slowly is not struck by the closing door", "1210: the row is about doors that must not strike a person, not about room to pass or turn")
# 1213
cell("s9884", X, 9884, "setting", "review of 25 studies on wayfinding in buildings, 2000 to 2023; in one of the four studies sighted people wore goggles that blur the sight; no level is given", "1213: one of the four studies named had sighted people wear goggles")
# own findings: a reason that belongs to another subject
CL = "the reason spoke of steps, rests and rails; the row is about the floor"
for i in (9597, 9598, 9618): swap(i, WK, WK, pm, "A person who walks with difficulty slips or trips on an uneven, slippery or changing floor", CL)
swap(9600, WK, WK, pm, "A person who walks with difficulty catches a foot or a stick in a grating or trips on it", CL)
F = "the reason, that something is found by it, does not fit this row"
for ids, why in (((9770, 9794), "A person who sees little or nothing strikes the head on what hangs low"), ((9792, 9793, 9923), "A person who sees little or nothing walks into a thing that stands out where the cane does not meet it"),
                 ((9772, 9773), "The barrier keeps a person who sees little or nothing from stepping over the edge"), ((9727, 9728), "A person who sees little or nothing misses one or two steps that nothing announces"),
                 ((9717,), "A person who sees little or nothing counts on each step being like the one before"), ((9636,), "The guarding keeps a person who sees little or nothing from walking into the door leaf"),
                 ((9742,), "A person who sees little or nothing takes the paving for the sign of steps and is misled where the ramp begins")):
    for i in ids: swap(i, SEE, SEE, pv, why, F)
r("r9644", "amend-extraction", "--extraction-id", 9644, "--field", "figure_role", "--value", "finding", "--reason", A + "the sentence tells what lets two wheelchair users pass and asks for nothing; the same sentence on ramps (row 9755) is recorded so, and what is asked of corridors is 1.2 m (row 9645)")
cell("al3911", "term_aliases", 3911, "alias_type", "NARROWER", "a lowered kerb is one of the two things the term takes in, the other being a slope built up to the kerb")
P = "REF-01262"
r("ctype", "amend-source", "--ref-id", P, "--field", "co1_source_type", "--replacement", "dpo_position_statement", "--reason", A + "the cell was empty; the sister petition REF-01260 has it")
r("pnote", "amend-source", "--ref-id", P, "--field", "notes", "--replacement", "The text read is the Italian one; the organiser publishes the petition in other languages too. The other versions were not read, and which text came first is not known here. The session is a gathering of elected disabled people that Pro Infirmis organises; it is not itself an organisation of disabled people.", "--reason", A + "only the note on the candidate said that the Italian is one of several versions, as on REF-01260")
r("rv5446", "review-translation", "--translation-id", 5446, "--verdict", "reviewed", "--reviewer-kind", "model", "--reviewer-name", os.environ["WHO"], "--reason", "Read against the title on page 1")
# 1212: what no run may change by hand
r("g1212", "add-gap", "--category", "SW", "--priority", "P3", "--section", "scripts/assess/assess_cell.py", "--description", "The sentence on an answer that names further sources in support counts a source that only repeats one already governing it. Met on the two answers on contrast (quantity 8, BLIND and b210) in run 31: the review REF-00522 is named in support, though its one figure (row 9888, about 65 percent) is taken from REF-00530, which governs the answer, and its other rows on contrast give no figure. The value shown does not change. To be done: leave out of that sentence a source whose figures all have a governing source as their origin (root_ref_id).")
r.end()
