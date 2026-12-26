"""What each steeper slope hangs on. Resumable: cond_ids.json."""
from lib import *
r = Run("cond_ids"); U = json.load(open(W + "/row_ids_U.json")); q = json.load(open(W + "/ctx.json"))["U"]["c4b"][1]
for a, b in ((1, 2), (3, 4), (5, 6)): r(f"c{a}", "relate-extraction", "--from", U[f"c4b.{a}"]["extraction_id"], "--relation", "condition_on", "--to-extraction", U[f"c4b.{b}"]["extraction_id"], "--stated", "named", "--quote", q)
r.end()
