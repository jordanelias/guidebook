"""The fault of the third reading. Resumable: fix4_ids.json."""
from lib import *
r = Run("fix4_ids")
r("x", "retire-extraction", "--extraction-id", 10396, "--reason", "The third reader: scaffolding is an open thing that stands in the way, not a railing or barrier, so the condition set on this row does not hold, and no verb withdraws such a relation. Written again without it")
from sqlite3 import connect
t = connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True).execute("select gate_id, detail from determination_gates where parameter_id=78 and resolved_at is null").fetchall()
if "n" not in r.d:
    g, d = t[0]
    for a, b in (("is for one kind of thing: display stands in the street made as open frames, which are to have a fixed bar or mark at that height that a cane can feel.", "is for two kinds of thing that stand open in the way: display stands in the street made as frames, and scaffolding on a pavement. Both are to have a fixed bar or mark at that height that a cane can feel."),
      ("others ask for 150 mm at the end of a railway platform (European Disability Forum), 100 mm around building works in Brussels, 51 mm where the American rules for streets close a way, 40 mm where the criteria from Québec close a stair for repairs.", "the European Disability Forum asks for 150 mm at the end of a railway platform, and others for at most 100 mm around building works in Brussels, at most 51 mm where the American rules for streets mark out a way in place of a closed one, and at most 40 mm where the criteria from Québec close a stair for repairs.")):
        assert a in d; d = d.replace(a, b)
    r("q", "resolve-determination-gate", "--gate-id", g, "--rationale", "The third reader: it left scaffolding out and misdescribed one American rule; written again")
    r("n", "raise-determination-gate", "--verdict", "QUESTION", "--parameter-id", 78, "--identity", "BLIND", "--icf", "b210", "--needs", "A-NOSIGHT", "--detail", d)
r.end()
