"""The text of the 48 saved pages of the guide, one after the other, each under its own heading line, registered with the retrieval log's own record_file."""
import glob, hashlib
from tibs import *
sys.path.insert(0, R + "/scripts/research"); import retrieval_log as rl
def build(ref):
    keys = [k for k in sorted(out) if "/" in k and not k.startswith("http")] ; t = ""
    for k in keys: t += f"[PAGE {k}]\n" + out[k][1] + "\n\n"
    p = f"{D}/{out['udearealer/strand'][0][:0]}tibs-full-text.txt"; open(p, "w", encoding="utf8").write(t); print(len(keys), len(t))
    head = [json.loads(l) for l in open(D + "/manifest.jsonl")]
    a = next(d["artefact"] for d in head if d["url"].rstrip("/").endswith("tilgaengelighed-i-natur-og-bebyggede-miljoe") and d["status"] == 200)
    print(rl.record_file(p, S, a, purpose=f"text of the {len(keys)} pages under this address, tags stripped, each headed by the last part of its address; {ref}", ref_id=ref, kind="text-extraction"))
if __name__ == "__main__": build(sys.argv[1])
