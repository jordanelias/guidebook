"""The questions beside step height (people who see little or nothing) and ramp length (wheelchair users) name the Spanish figures. Resumable: questions_ids.json."""
import sqlite3
from lib import *
r = Run("questions_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
OLD = "The 125 to 180 mm is from criteria from Québec for people with a visual impairment, for stairs inside and outside."
NEW = "The two ends come from two sources, and neither asks for this range itself. The most, 150 mm, is from the handbook of the Spanish organisation of the blind (2003), for stairs outdoors; it wants twice the height and the depth of the tread to make 620 to 640 mm together, and steps indoors to come close to 150 mm. The least, 125 mm, is from criteria from Québec for people with a visual impairment, which have 125 to 180 mm for stairs inside and outside."
OLD2 = "it is not shown as the answer, because it is for streets."; NEW2 = "it is for streets, and agrees with the most shown here."
OLDR = "At 5 percent (1:20) guidance"; NEWR = "A Spanish guide for schools, which follows the building code there, has 9 m for ramps of at most 6 percent. At 5 percent (1:20) guidance"
for g, p, l, code, d in c.execute("select gate_id,parameter_id,case when identity_code is not null then '--identity' when icf_code is not null then '--icf' else '--needs' end,coalesce(identity_code,icf_code,needs_code),detail from determination_gates where resolved_at is null and verdict='QUESTION' and parameter_id in (12,71)").fetchall():
    if p == 71 and OLD in d: n = d.replace(OLD, NEW); assert OLD2 in n; n = n.replace(OLD2, NEW2)
    elif p == 12 and OLDR in d: n = d.replace(OLDR, NEWR)
    else: continue
    if r(f"q{g}", "resolve-determination-gate", "--gate-id", g, "--rationale", "Written again with the Spanish figure recorded on 2026-12-27"): r(f"n{g}", "raise-determination-gate", "--verdict", "QUESTION", "--parameter-id", p, l, code, "--detail", n)
for t in (7018, 7019, 7020): r(f"t{t}", "review-translation", "--translation-id", t, "--verdict", "reviewed", "--reviewer-kind", "model", "--reviewer-name", "Claude, second reader t1 of run 37", "--reason", f"Read against the source by an instance that had not written it: scratchpad/{S}/work/t1_out.json")
r.end(); print([k for k in r.d if k[0] == "n"])
