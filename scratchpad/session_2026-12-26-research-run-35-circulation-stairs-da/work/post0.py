"""The narrow way holds with its passing places. Resumable: post0_ids.json."""
from lib import *
r = Run("post0_ids"); a = json.load(open(W + "/row_ids_A.json")); q = json.load(open(W + "/ctx.json"))["A"]["b6"][1]
r("on", "relate-extraction", "--from", a["b6"]["extraction_id"], "--relation", "condition_on", "--to-extraction", a["b7"]["extraction_id"], "--stated", "named", "--quote", q)
r.end()
