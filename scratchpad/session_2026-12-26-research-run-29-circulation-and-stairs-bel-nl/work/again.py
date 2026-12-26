"""The rows to be read again: new ones and those changed since they were read."""
from export import *
seen = {}
for n in sys.argv[2:]:
    for y in json.load(open(f"{W}/{n}.json"))["rows"]: seen[y["id"]] = y
ids = [i for i, in c.execute("select extraction_id from source_value_extractions where ref_id in ('REF-01255','REF-01256','REF-01035') and retired_at is null order by 1")]
out = [one(i) for i in ids if one(i) != seen.get(i)]
json.dump({"rows": out}, open(f"{W}/{sys.argv[1]}.json", "w"), ensure_ascii=False, indent=0); print(sys.argv[1], len(out), "of", len(ids))
