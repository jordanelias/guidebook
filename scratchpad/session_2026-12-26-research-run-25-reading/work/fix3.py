"""While the answers are retired: the two older slope rows of the Japanese order get their full setting and groups. Resumable: fix3_ids.json."""
from lib import *
r = Run("fix3_ids")
for x in json.load(open(W + "/read_J_out.json"))["rows"]:
    if x["id"] in (22, 23):
        r(f"s{x['id']}", "correct-cell", "--table", "source_value_extractions", "--row", x["id"], "--set", "setting=" + x["faults"][0]["correct"], "--reason", "read_J_out.json, the second reader.")
        for f, c in (("--icf", "d465"), ("--needs", "A-EFFORT")): r(f"{x['id']}.{c}", "add-lens-link", "--extraction-id", x["id"], f, c, "--basis", "context", "--basis-text", "勾配", "--basis-reason", "Concerns people who push or drive a wheelchair or walk with difficulty: a slope costs effort and is hard to control", "--connection-ref", "REF-01161")
if os.path.exists(W + "/row_ids_J2.json"):
    i = json.load(open(W + "/row_ids_J2.json"))
    r("k", "relate-extraction", "--from", i["k1b"]["extraction_id"], "--to-extraction", i["k1"]["extraction_id"], "--relation", "condition_on", "--stated", "named", "--quote", "ただし、高さが十六センチメートル以下のものにあっては、八分の一を超えないこと。")
r.end()
