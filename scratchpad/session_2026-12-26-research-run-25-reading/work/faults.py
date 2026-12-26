import json,sys,os
W=os.path.dirname(os.path.abspath(__file__))
d=json.load(open(f"{W}/{sys.argv[1]}_out.json"))
for f in sys.argv[2:] or ["row_ids_P","row_ids_P2","row_ids_J","row_ids_A"]: pass
inv={}
for f in os.listdir(W):
    if f.startswith("row_ids_"):
        for k,v in json.load(open(f"{W}/{f}")).items():
            if isinstance(v,dict) and v.get("extraction_id") and not k.endswith(".en") and "link_id" not in v: inv.setdefault(v["extraction_id"],k)
print("ok",sum(x["ok"] is True for x in d["rows"]),"of",len(d["rows"]))
for x in d["rows"]:
    if x["ok"] is not True:
        for f in x.get("faults",[{"field":"?","problem":x.get("why"),"correct":""}]): print(f'{x["id"]} {inv.get(x["id"])} [{f["field"]}] {f["problem"][:330]} => {str(f.get("correct"))[:420]}')
for m in d.get("missing",[]): print("MISSING",m.get("clause"),"|",m.get("quote","")[:300],"|",m.get("what","")[:200])
