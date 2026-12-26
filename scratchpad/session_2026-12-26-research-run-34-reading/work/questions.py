"""Three questions beside answers now name what very heavy people need. Resumable: questions_ids.json."""
import sqlite3
from lib import *
r = Run("questions_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True); d = dict(c.execute("select gate_id, detail from determination_gates where gate_id in (12,17,28)"))
END = " The guide tried this in a full-size model with three men of 205 to 300 kg, and nobody outside its makers is said to have reviewed it."
for g, p, codes, add in ((12, 5, ["--needs", "A-SIZE"], " Very heavy people need more when others help them: a Danish guide of 2012 asks for 2500 mm where two helpers turn a person in a wheelchair or commode chair. A person who turned a tilted wheelchair alone needed 1750 mm." + END),
    (17, 9, ["--icf", "d450"], " Very heavy people need more: a Danish guide of 2012 asks for at least 1000 mm for a person who walks without an aid and 1100 mm for one with a rollator." + END),
    (28, 9, ["--identity", "MOB", "--icf", "d465", "--needs", "A-REACH"], " Very heavy people need more: a Danish guide of 2012 asks for at least 1500 mm where two or more helpers move a person in a wheelchair or commode chair, a bed or a shower trolley, draws 1100 mm for a wheelchair with one helper, and asks for 1100 mm for a person with a rollator." + END)):
    if r(f"q{g}", "resolve-determination-gate", "--gate-id", g, "--rationale", "It named no figure for people in larger bodies; written again with what REF-01269 asks for them"): r(f"n{g}", "raise-determination-gate", "--verdict", "QUESTION", "--parameter-id", p, *codes, "--detail", d[g] + add)
r.end()
