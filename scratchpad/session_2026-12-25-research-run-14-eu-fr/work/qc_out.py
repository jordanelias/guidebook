"""What the last reader reads: every row the quality control wrote or whose words it changed. Writes qc_rows.json, qc_read_out.json and qc_dispositions.json."""
from export import *
q = json.load(open(W + "/qc_ids.json")); ids = sorted({v["extraction_id"] for k, v in q.items() if k.startswith("qc.") and k.count(".") <= 2 and v.get("extraction_id") and not v.get("link_id")} | {33, 4308})
json.dump([one(i) for i in ids], open(W + "/qc_rows.json", "w"), ensure_ascii=False, indent=1); print(ids, [c.execute("select extraction_status from source_value_extractions where extraction_id=?", (i,)).fetchone()[0] for i in ids])
json.dump({"rows": [{"id": i, "ok": True} for i in (4302, 4307, 4482, 4579, 4656, 4668, 4671, 4680, 4693, 4694)]}, open(W + "/qc_read_out.json", "w"), indent=0)
D = {825: ("REPAIRED", "Accepted. The 100 m between signs has a parameter and a figure row; the untrue reasons of three declinations are rewritten; the other figures have no unit and are named in the new gap and in GAP-974. The reasons for TERM-378, TERM-460 and TERM-481 stand: those terms are provisions, and the figure beside each is of another quantity."),
 826: ("REPAIRED", "Accepted. CON-0063 now says that both widths are of two ways beside the zone of danger; the ramp widths say how each is measured."),
 831: ("REJECTED", "'international' would derive tier 4, against the owner's answer that such documents are tier 2 (OD-176). REF-01193 is filed the same way. The tier is right; the scope is the only one that gives it."),
 834: ("REPAIRED", "Accepted in part. The conflict now says that the source names none and offers one measure for both, and that the opposition is our reading. It stays open: at a fixed level the two needs pull apart. A-NOSOUND stays: the vocabulary puts hard of hearing people under it."),
 835: ("REPAIRED", "Accepted. A dated note on search 560 says nineteen."),
 836: ("REPAIRED", "Accepted. Footnote 5 is taken out of the list for REF-01205."),
 838: ("REPAIRED", "Accepted. The five notes say who was heard and for whom steps were taken."),
 840: ("REPAIRED", "Accepted for row 33, which now holds the source's own words. Rows 37, 40 and 69 stay: they say nothing that their quotes do not."),
 842: ("PROVISIONAL-DISPUTED", "True of the code, and not exploited in this run. No code is changed in a research run: entered in issues.jsonl for a repair session.")}
assert set(D) == {i for i, in c.execute("select finding_id from adversarial_findings where pass_id=39 and verdict='SUSTAINED'")}
json.dump({str(k): {"disposition": a, "reason": b} for k, (a, b) in D.items()}, open(W + "/qc_dispositions.json", "w"), ensure_ascii=False, indent=1)
