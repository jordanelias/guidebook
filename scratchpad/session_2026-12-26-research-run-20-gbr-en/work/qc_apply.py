"""Corrections of the adjudicator of run 20, each with its reason. Resumable: qc_ids.json. The rows come out in qc_rows.json for the last reader."""
import sqlite3
from lib import *
os.environ["WHO"] = "Claude, adjudicator of run 20"
r = Run("qc_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
one = lambda q, *a: c.execute(q, a).fetchone()[0]
def cell(k, table, row, col, val, why): r(k, "correct-cell", "--table", table, "--row", row, "--set", f"{col}={val}", "--reason", why)
def before_trail(t, add): h, s, tail = t.partition(" || CORRECTED"); return h + " " + add + s + tail
def hand_row(key, table, pk, row, new, reason):
    """Several cells of one row that a CHECK holds together: one statement, one logged line a cell."""
    w = sqlite3.connect(os.environ["GUIDEBOOK_DB_PATH"]); cols = list(new); old = w.execute(f"SELECT {','.join(cols)} FROM {table} WHERE {pk}=?", (row,)).fetchone()
    if list(old) == list(new.values()): return
    st = f"UPDATE {table} SET {','.join(x + '=?' for x in cols)} WHERE {pk}=?"; w.execute(st, (*new.values(), row)); w.commit()
    assert list(w.execute(f"SELECT {','.join(cols)} FROM {table} WHERE {pk}=?", (row,)).fetchone()) == list(new.values())
    with open(f"{R}/scratchpad/{S}/spot-repairs.jsonl", "a", encoding="utf8") as f:
        for x, o in zip(cols, old):
            if o != new[x]: f.write(json.dumps(dict(issue_key=key, model=os.environ["WHO"], table=table, row_key=str(row), column=x, before=o, after=new[x], statement=st, reason=reason, recheck=f"read back as {new[x]}"), ensure_ascii=False) + "\n")
# 968: the direction stands; its reason names the upper end
cell("d70", "base_parameters", 70, "direction_rationale", "The source says that a greater going lets people with mobility difficulties or vision impairment place their feet square on a step, and that a larger going helps avoid accidents on a stair, above all going down (1.1.3.5 (g) and (l), 1.3.4.3 (i)). A second reader confirmed the sentences. The better direction holds up to an upper end: outside, the source asks for 300 to 450 mm (1.1.3.5 (l)) and gives no reason for the 450 mm. It says nothing in favour of a step deeper than that.", "Adjudication, finding 968: the upper end is said plainly.")
# 969: the note of the reading
s = json.load(open(W + "/scan_ids.json"))["scan"]["scan_id"]; o = one("select notes from source_scans where scan_id=?", s)
OLD = "in Diagram 19 the 1400 mm belong to the clothes hook, and the upright rail is marked at its lower end only."
if "scan" not in r.d: assert OLD in o
cell("scan", "source_scans", s, "notes", o.replace(OLD, "in Diagram 19 the mark of 1400 mm stands at the clothes hook, and the upright rail is marked at its lower end, 800 mm; it is 600 mm long, so it does end at 1400 mm, as Diagram 33 marks it. The typed labels are not complete: those of Diagram 19 leave out, on the plans, the clothes hooks (1050 and 1400 mm), the level pull rail on the door and, for the enlarged cubicle, the 200 mm by which the rail passes the toilet; those of Diagrams 21, 24, 27(a), 27(b) and 36 leave out some distances between fittings. Look at the page before a figure is taken from a drawing."), "Adjudication, finding 969: checked on the page pictures.")
# 970: relation 848 points at the row of the 1800 mm; 858 names no height
r("rel848", "relate-extraction", "--from", 6884, "--relation", "insufficient", "--to-extraction", 6883, "--repoint")
if "rel848" in r.d:
    hand_row("relation-stated-no-verb", "extraction_relations", "relation_id", 848, {"stated": "named"}, "'This space provision' is the 1800 by 1800 mm of the sentence before: the source names it. For a tool: correct-cell is to take the column stated.")
hand_row("relation-stated-no-verb", "extraction_relations", "relation_id", 858, {"to_kind": "unnamed", "stated": "unnamed"}, "The source speaks of 'the standard seat height' and gives neither a figure nor a survey. For a tool: correct-cell is to take the columns to_kind and stated together.")
# 972
cell("g1081", "gaps", "GAP-1081", "description", "Two searches on 2026-12-26 (616 and 617) listed no report that shows by its title or address that an organisation of disabled people wrote it on the British building rules. The lists hold research for the ministry, a charity's press release and a motion of the disabled members of a union (staged). Not proven absent: nothing was opened, some entries have no title (one of them, a report in the disability studies archive at Leeds, is staged as candidate 823), and only Aspire and Habinteg were named in a search. Inclusion London, Disability Rights UK and Transport for All are still to be searched for by name.", "Adjudication, finding 972: two organisations were named in search 617, and the lists were judged by title and address only.")
cell("g1081b", "gaps", "GAP-1081", "description", one("select description from gaps where gap_id='GAP-1081'").replace("some entries have no title (one of them, a report in the disability studies archive at Leeds, is staged as candidate 823)", "some entries do not tell their subject (one of them, a report in the disability studies archive at Leeds, is staged as candidate 823)"), "Adjudication: the report at Leeds has a title from its file name, but no subject.") if "g1081b" not in r.d else None
# 974: no verb corrects the guess and a tier is never changed by hand, so the note says what is wrong with it
for i, x in ((822, "The tier guessed, 2, is wrong: a motion is no synthesis of research. If disabled members wrote it, it may count as their own work once it is read."), (827, "The tier guessed, 5, is that of national guidance; this is a document of the occupational therapists' professional body, Co-2 if it is a guideline."), (828, "The tier guessed, 5, is that of national guidance; this is a document of the occupational therapists' professional body, Co-2 if it is a guideline.")):
    if f"c{i}" not in r.d: cell(f"c{i}", "search_candidates", i, "notes", one("select notes from search_candidates where candidate_id=?", i) + " " + x, "Adjudication, finding 974.")
# 975
r("al254", "add-alias", "--term-id", "TERM-254", "--alias", "Tip-up seat", "--language", "en", "--jurisdiction", "IRL", "--source-url", one("select url from evidence_sources where ref_id='REF-01018'"), "--source-page", "106", "--attestation", "instrument", "--alias-type", "BROADER")
# own finding: 200 mm to a washbasin is no distance to a wall
r("x7366", "retire-extraction", "--extraction-id", 7366, "--reason", "Adjudication: the 200 mm run from the middle line of the toilet to the washbasin; the subject is the distance to the side wall, which is 450 mm (7238). Held in the gap on measures without a quantity.")
if "g1078" not in r.d: cell("g1078", "gaps", "GAP-1078", "description", before_trail(one("select description from gaps where gap_id='GAP-1078'"), "Also: from the middle line of a toilet to the edge of the washbasin before it, in a small home (at least 200 mm, Diagram 37)."), "Adjudication: row 7366 held it as the distance to a side wall.")
# own finding: groups that rested on the words about another fitting
FL = {"i": "--identity", "f": "--icf", "n": "--needs"}
def relens(i, *new):
    if f"g{i}" in r.d: return
    want = {v: (k, b, w, why) for codes, b, w, why in new for k, v in zip("ifn", codes.split()) if v != "-"}
    have = {next(x for x in l[1:4] if x): l for l in c.execute("select link_id,identity_code,icf_code,needs_code,basis,basis_text from v_live_lens_links where extraction_id=? order by link_id", (i,))}
    for v, l in have.items():
        if v not in want or (l[4], l[5]) != want[v][1:3]: r(f"g{i}-{v}", "retire-lens-link", "--link-id", l[0], "--reason", "Adjudication: the words are about another fitting than this figure, or about doors.")
    for v, (k, b, w, why) in want.items():
        if v not in have or (have[v][4], have[v][5]) != (b, w): r(f"g{i}+{v}", "add-lens-link", "--extraction-id", i, FL[k], v, "--basis", b, "--basis-text", w, "--basis-reason", why)
    if not any(k.startswith((f"g{i}+", f"g{i}-")) for k, _ in r.fails): r.d[f"g{i}"] = {}; json.dump(r.d, open(r.p, "w"), ensure_ascii=False, indent=0)
    st(i, "the ground of its groups was rewritten")
def st(i, why):
    if one("select extraction_status from source_value_extractions where extraction_id=?", i) != "preliminary": r(f"p{i}", "amend-extraction", "--extraction-id", i, "--field", "extraction_status", "--value", "preliminary", "--reason", f"Adjudication: {why}; it is to be read again.")
CT = "context"; CUB = "Cubicle for Ambulant Disabled People"; MADE = "The drawing is of the cubicle made for them"; SIT = "A person moves over from a wheelchair, or sits down and rises with difficulty"; WCH = "The clause wants the door of this small toilet to help wheelchair users in; the room is to serve them too"
relens(6946, ("MOB d465 A-REACH", CT, "coin slot", "A person who sits in a wheelchair must reach it"))
relens(7050, ("MOB d530 A-SELFCARE", CT, "WC 480 mm", SIT))
for i in (7182, 7183): relens(i, ("MOB d530 A-SELFCARE", CT, CUB, MADE))
for i in (7186, 7358): relens(i, ("MOB d530 -", CT, CUB, MADE))
relens(7185, ("MOB d530 A-SELFCARE", CT, "Height of toilet seat", "Disabled people who walk sit down and rise with difficulty"))
for i in (7238, 7239): relens(i, ("MOB d530 A-SELFCARE", CT, "facilitating wheelchair access", WCH))
for i in (6884, 7263): st(i, "its relation was corrected")
r.end()
from export import one as row
ids = [6791, 6992, 7104, 7250, 7273, 7290, 7291, 7301, 7333, 7339, json.load(open(W + "/row_ids_G.json"))["au4c"]["extraction_id"], 6884, 7263, 6946, 7050, 7182, 7183, 7185, 7186, 7238, 7239, 7358]
json.dump({"rows": [row(i) for i in sorted(ids)]}, open(W + "/qc_rows.json", "w"), ensure_ascii=False, indent=0); print("rows", len(ids))
