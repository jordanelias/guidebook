"""What each narrower figure hangs on. Resumable: cond_ids.json."""
from lib import *
r = Run("cond_ids"); H = json.load(open(W + "/row_ids_H.json")); K = json.load(open(W + "/row_ids_K.json")); C = json.load(open(W + "/ctx.json"))
q = lambda f, t: C[f][t][1]
for k, a, b, qt in (("95", H["d9.1"], K["n1"], q("K", "n1")), ("90", H["e32.1"], K["n2"], q("K", "n2")),
    ("7l", H["e22.1"], H["e22.2"], q("H", "e22")), ("8l", H["e23.1"], H["e23.2"], q("H", "e23")), ("12l", H["e24.1"], H["e24.2"], q("H", "e24")),
    *((f"{n}x", H[f"e{t}.1"], K["n3"], q("K", "n3")) for n, t in (("7", 22), ("8", 23), ("12", 24)))):
    r(k, "relate-extraction", "--from", a["extraction_id"], "--relation", "condition_on", "--to-extraction", b["extraction_id"], "--stated", "named", "--quote", qt)
r.end()
