"""Door width, step 1: a term and a parameter for the width of the door itself, readings of six codes for the clear width, and the rows moved or added. Every judged cell was written here by the reader of the passage. Resumable: d1_ids.json."""
from lib import *
r = Run("d1_ids")
D = "session_2026-12-06-ccr-806a116d-ef0v1t"
SHA = dict((a[:8], a) for a in ["f940ad1a06b0"])
def sha(ref, part):
    import glob
    for m in glob.glob(R + "/retrieval-log/*/manifest.jsonl"):
        for l in open(m):
            j = json.loads(l)
            if ref in l and part in (j.get("artefact") or ""): return j["sha256"]
    raise SystemExit(ref + part)
# 1. the width of the door itself
r("obs", "observe-term", "--ref-id", "REF-01048", "--surface-form", "largeur de la porte", "--language", "FR", "--locator", "PDF p. 107 to 108, clear space before a door", "--context-quote", "la largeur de la porte et un dégagement côté gâche")
o = r.d["obs"]["observation_id"]
r("term", "add-term", "--from-observation", o, "--canonical-en", "width of the door itself", "--definition", "Width of a door or of one of its leaves, as it is made or drawn. The opening left to pass through when the door stands open is smaller, and is the door width held as TERM-021.",
  "--rationale", "The guide of Québec says that a door must be wider than 800 mm to leave 800 mm clear, because the leaf, the stop and a push bar take from the opening; a French guide gives 90 cm of door for 83 cm of passage. A figure for the door cannot stand on the scale of the clear opening.", "--distinct-from", "TERM-021")
print(r.d.get("term")); r.end()
