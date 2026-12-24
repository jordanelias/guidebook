"""GAP-681: run 1's rows on a sloped traffic route leave the ramp parameters; new rows stand under path slope (66) and length of a sloped path section (67)."""
from lib import *
r = Run("refile_ids"); n = json.load(open(W + "/row_ids.json")); g = lambda k: n[k].get("extraction_id") or n[k].get("id")
A = "GAP-681: the rule sets a sloped traffic route apart from a ramp. "
for old, why in ((644, "It hung on extraction 502, filed under ramp slope and now refiled; the landing is written again on the refiled slope."),
                 (503, A + f"Refiled as extraction {g('old503')} under length of a sloped path section (67)."), (502, A + f"Refiled as extraction {g('old502')} under path slope (66)."), (501, A + f"Refiled as extraction {g('old501')} under path slope (66).")):
    r(f"retire{old}", "retire-extraction", "--extraction-id", old, "--reason", why)
r.end()
