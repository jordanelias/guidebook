"""Hand fixes on the scratch copy, one logged line per cell (owner's rulings of 2026-12-02, 2026-12-07 and 2026-12-23). Each is checked against its expected value before, so a second run changes nothing."""
import sqlite3, os, json
S = open("/home/user/guidebook/scratchpad/CURRENT").read().strip(); c = sqlite3.connect(os.environ["GUIDEBOOK_DB_PATH"]); c.execute("pragma foreign_keys=on")
out = open(f"/home/user/guidebook/scratchpad/{S}/spot-repairs.jsonl", "a"); NOW = c.execute("select strftime('%Y-%m-%d %H:%M','now')").fetchone()[0]
def fix(key, table, pk, row, col, after, reason):
    b = c.execute(f"select {col} from {table} where {pk}=?", (row,)).fetchone()[0]
    if b == after: return
    c.execute(f"update {table} set {col}=?, updated_at=?, updated_by_session=? where {pk}=?" if "updated_at" in [r[1] for r in c.execute(f"pragma table_info({table})")] else f"update {table} set {col}=? where {pk}=?", (after, NOW, S, row) if "updated_at" in [r[1] for r in c.execute(f"pragma table_info({table})")] else (after, row))
    a = c.execute(f"select {col} from {table} where {pk}=?", (row,)).fetchone()[0]
    out.write(json.dumps(dict(issue_key=key, model="claude-opus-5-6", table=table, row_key=str(row), column=col, before=b, after=a, statement=f"UPDATE {table} SET {col}=? WHERE {pk}={row}", reason=reason, recheck=f"read back as {a!r}"), ensure_ascii=False) + "\n")
D = "Critic, pass 24, on run 2's repair: the rationale says 'Inference, not a statement of the source', and a direction is set only from a source that states it; no live determination uses it"
for p in (5, 9, 48, 63):
    old = c.execute("select direction_rationale from base_parameters where parameter_id=?", (p,)).fetchone()[0]
    for col, v in (("direction_ref_id", None), ("accessibility_direction", None), ("direction_rationale", old if old.startswith("No direction") else "No direction is set: no admitted source states one. " + old)): fix("direction-cannot-be-unset", "base_parameters", "parameter_id", p, col, v, D)
fix("direction-cannot-be-unset", "base_parameters", "parameter_id", 68, "direction_rationale", "The source states it: 'Spaltbreiten sollen möglichst nahe Null sein' (gap widths should be as near to zero as possible), the Swiss centre for barrier-free building in the statement of Inclusion Handicap.", "Critic, pass 24: the sentence is printed in blue, the centre's words")
for i in (785, 786, 787, 792, 795, 848, 849, 850, 851, 860, 861, 862, 863): fix("measurement-paradigm-not-amendable", "source_value_extractions", "extraction_id", i, "measurement_paradigm", "stated_unmeasured", "Critic, pass 24: surveyors recalled these defects; nothing was observed or measured for the study")
fix("title-has-no-writer-without-payload", "evidence_sources", "ref_id", "REF-01133", "pub_title", "Untersuchungsbericht zur Sicherheit Rollstuhlzugang bei Bahnperrons mit Längsneigungen > 6% bis ≤ 18%", "Critic, pass 24: the title page (PDF page 1, saved as 21b00e9c47232047.pdf) goes on '> 6% bis ≤ 18%'")
Z = "stair-ramp-threshold-biomechanics-accessibility"; new = "What two unnamed organisations object to in a platform slope of 3 percent and Inclusion Handicap in one of 5 percent, the federal office's trial at 2 and 6 percent, and limits of gap and height when boarding."
old = c.execute("select relevance_note from source_slug_links where ref_id='REF-01134' and slug=?", (Z,)).fetchone()[0]
if old != new:
    c.execute("update source_slug_links set relevance_note=?, updated_at=?, updated_by_session=? where ref_id='REF-01134' and slug=?", (new, NOW, S, Z))
    out.write(json.dumps(dict(issue_key="slug-rationale-not-amendable", model="claude-opus-5-6", table="source_slug_links", row_key="REF-01134|" + Z, column="relevance_note", before=old, after=new, statement="UPDATE source_slug_links SET relevance_note=? WHERE ref_id='REF-01134' AND slug=" + repr(Z), reason="Critic, pass 24: the source does not say who the two organisations are", recheck="read back as " + repr(new)), ensure_ascii=False) + "\n")
c.commit()
