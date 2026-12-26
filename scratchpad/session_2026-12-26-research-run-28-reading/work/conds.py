"""What each narrower figure hangs on. Resumable: cond_ids.json."""
from lib import *
r = Run("cond_ids"); H = json.load(open(W + "/row_ids_H.json")); K = json.load(open(W + "/row_ids_K.json")); L = json.load(open(W + "/row_ids_L.json")); C = json.load(open(W + "/ctx.json"))
q = lambda f, t: C[f][t][1]
for k, a, b, qt in (("95", H["d9.1"], K["n1"], q("K", "n1")), ("90", H["e32.1"], K["n2"], q("K", "n2")),
    ("L7l", L["e22.1"], L["e22.2"], q("H", "e22")), ("L8l", L["e23.1"], L["e23.2"], q("H", "e23")), ("L12l", L["e24.1"], L["e24.2"], q("H", "e24")),
    *((f"L{n}x", L[f"e{t}.1"], K["n3"], q("K", "n3")) for n, t in (("7", 22), ("8", 23), ("12", 24)))):
    r(k, "relate-extraction", "--from", a["extraction_id"], "--relation", "condition_on", "--to-extraction", b["extraction_id"], "--stated", "named", "--quote", qt)
r.end()
