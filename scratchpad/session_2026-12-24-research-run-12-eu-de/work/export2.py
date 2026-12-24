"""Part 6 and 7 for a further reader: every row that is new or differs from what the first five parts showed. The rest was read and left as it is (unchanged.json: ids)."""
from lib import *
import export as E
old = {}
for n in range(1, 6):
    for x in json.load(open(f"{W}/review_part_{n}.json")):
        old.setdefault(json.dumps({k: v for k, v in x.items() if k not in ("id",)}, sort_keys=True, ensure_ascii=False), x["id"])
bad = set()
new = E.out("REF-00139") + E.out("REF-01192") + E.out("REF-01193"); same, ch = [], []
for x in new: (same if json.dumps({k: v for k, v in x.items() if k != "id"}, sort_keys=True, ensure_ascii=False) in old else ch).append(x)
json.dump([x["id"] for x in same], open(W + "/unchanged.json", "w")); h = len(ch) // 2
json.dump(ch[:h], open(W + "/review_part_6.json", "w"), ensure_ascii=False, indent=0); json.dump(ch[h:], open(W + "/review_part_7.json", "w"), ensure_ascii=False, indent=0); print(len(same), len(ch))
