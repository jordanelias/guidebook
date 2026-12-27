"""The rows to be read again: new ones and those changed since they were read. again.py NAME PARTS PACKET..."""
from export import *
seen = {}
for n in sys.argv[3:]:
    for y in json.load(open(f"{W}/{n}.json"))["rows"]: seen[y["id"]] = y
ids = [i for i, in c.execute("select extraction_id from source_value_extractions where created_by_session=? and retired_at is null order by ref_id, 1", (S,))]
out = [z for z in map(one, ids) if z != seen.get(z["id"])]; k = int(sys.argv[2])
for j in range(k):
    p = out[j * len(out) // k:(j + 1) * len(out) // k]; json.dump({"rows": p}, open(f"{W}/{sys.argv[1]}{j + 1}.json", "w"), ensure_ascii=False, indent=0); print(sys.argv[1], j + 1, len(p), {y["ref"] for y in p})
