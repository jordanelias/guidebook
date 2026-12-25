"""Rows found wrong, or changed since their reader saw them (again_1.json), and rows never read (again_2.json), for readers who wrote neither."""
from export import *
Q = os.path.dirname(os.environ["GUIDEBOOK_DB_PATH"])
seen, bad = {}, set()
for p in "ABCDE":
    seen |= {y["id"]: y for y in json.load(open(f"{W}/read_{p}.json"))}
    bad |= {x["id"] for x in json.load(open(f"{W}/read_{p}_out.json"))["rows"] if x["ok"] is not True}
live = [i for i, in c.execute("select extraction_id from source_value_extractions where retired_at is null and ref_id in ('REF-01070','REF-01214','REF-01215') order by 1")]
P = {"1": [i for i in live if i in seen and (i in bad or one(i) != seen[i])], "2": [i for i in live if i not in seen]}
for k, v in P.items(): print(k, len(v))  # again_1 and again_2 stay as their readers saw them
print("changed though read as right", [i for i in P["1"] if i not in bad]); print("gone", [i for i in seen if i not in live]); print("bad and unchanged", [i for i in bad if one(i) == seen[i]])

last = dict(seen); ok = set(seen) - bad
for k in "123":
    if os.path.exists(f"{W}/again_{k}_out.json"):
        new = {y["id"]: y for y in json.load(open(f"{Q}/again_{k}.json"))}; last |= new
        for x in json.load(open(f"{W}/again_{k}_out.json"))["rows"]: (ok.add if x["ok"] is True else ok.discard)(x["id"])
v = [i for i in live if i not in ok or one(i) != last.get(i)]; json.dump([one(i) for i in v], open(f"{W}/again_4.json", "w"), ensure_ascii=False, indent=0); print(4, len(v), v)
