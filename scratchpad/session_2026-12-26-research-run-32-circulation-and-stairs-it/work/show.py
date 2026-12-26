import json,sys
from lib import W
for n in sys.argv[1:]:
    d=json.load(open(f"{W}/{n}_out.json")); print("##",n,len(d["rows"]))
    for x in d["rows"]:
        if x["ok"] is not True: print(x["id"],x.get("why",""),*[f"\n   [{f['field']}] {f['problem']} => {f['correct']}" for f in x.get("faults",[])])
    for m in d.get("missing",[]): print("MISSING",m.get("page"),m.get("clause"),"|",m["quote"],"|",m["what"])
