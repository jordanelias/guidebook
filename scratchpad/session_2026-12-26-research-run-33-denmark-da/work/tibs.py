"""Prints the body text of the saved pages of blind.dk/tibs, one after the other."""
import re,html,json,sys
from lib import *
D=f"{R}/retrieval-log/{S}"; out={}
for l in open(D+"/manifest.jsonl"):
    d=json.loads(l)
    if "blind.dk/tibs" in d["url"] and d.get("status")==200:
        t=open(f"{D}/{d['artefact']}",encoding="utf8").read(); m=re.search(r"<main.*?</main>",t,re.S); b=re.sub(r"<(script|style).*?</\1>","",m[0] if m else t,flags=re.S)
        out[d["url"].split("bebyggede-miljoe/")[-1].strip("/")]=(d["artefact"],re.sub(r"\s*\n\s*","\n",html.unescape(re.sub(r"<[^>]+>","\n",b))).strip())
if __name__=="__main__":
    for k in sorted(out): print("=====",k,out[k][0],len(out[k][1]),re.findall(r"<img[^>]+(?:src|alt)=\"([^\"]+)\"","")); 
    json.dump(out,open("/tmp/claude-0/s/996029780578/scratchpad/tibs.json","w"),ensure_ascii=False)
