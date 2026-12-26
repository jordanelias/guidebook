from lib import *
import glob
def sha(ref, part):
    for m in glob.glob(R + "/retrieval-log/*/manifest.jsonl"):
        for l in open(m):
            j = json.loads(l)
            if ref in l and part in (j.get("artefact") or ""): return j["sha256"]
    raise SystemExit(ref + part)
