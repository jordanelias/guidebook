"""What the last reader of the quality control reads: every row written or changed, in the shape of export.py. Writes qc_rows.json."""
from export import *
q = json.load(open(W + "/qc_ids.json")); rep = [json.loads(l) for l in open(f"{R}/scratchpad/{S}/spot-repairs.jsonl", encoding="utf8")]
new = {v["extraction_id"] for v in q.values() if v.get("extraction_id") and v.get("ref_id", 1) and v["extraction_id"] > 4249}
chg = {int(k[3:]) for k in q if re.match(r"(pre|loc)\d+$", k)}
rows = [{**x, "what": "new" if x["id"] in new else "changed", "ref": ref} for ref in ("REF-00139", "REF-00468", "REF-01031", "REF-01194", "REF-01195") for x in out(ref) if x["id"] in new | chg]
json.dump(rows, open(W + "/qc_rows.json", "w"), ensure_ascii=False, indent=1)
st = dict(c.execute("select extraction_id, extraction_status from source_value_extractions"))
print(len(new), "new", sorted(new), len(chg), "changed", sorted(chg), "written", len(rows), "not preliminary", [x["id"] for x in rows if st[x["id"]] != "preliminary"])
