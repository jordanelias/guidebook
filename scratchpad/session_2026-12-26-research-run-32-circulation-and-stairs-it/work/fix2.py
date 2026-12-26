"""The faults of the second reading. Resumable: fix2_ids.json."""
import sqlite3
from lib import *
r = Run("fix2_ids"); con = lambda: sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
for n in ("c1", "c2", "c3"):
    for x in json.load(open(f"{W}/{n}_out.json"))["rows"]:
        i = x["id"]
        for f in x.get("faults", []) if x["ok"] is False else []:
            if f["field"] == "setting": r(f"s{i}", "correct-cell", "--table", "source_value_extractions", "--row", i, "--set", "setting=" + f["correct"], "--reason", "The second reader found the condition incomplete or wrong")
            if f["field"] == "role": r(f"r{i}", "amend-extraction", "--extraction-id", i, "--field", "figure_role", "--value", "finding", "--reason", "The second reader: the sentence reports and asks for nothing of its own")
            if f["field"] == "comparator": r(f"k{i}", "amend-extraction", "--extraction-id", i, "--field", "comparator", "--value", f["correct"], "--reason", "The second reader: the list is headed least dimensions")
def swap(i, old, new, text, reason, basis="context"):
    for k, a, b, d in con().execute("select link_id,identity_code,icf_code,needs_code from v_live_lens_links where extraction_id=? order by link_id", (i,)).fetchall():
        z = a or b or d
        if z in old and f"d{i}{z}" not in r.d:
            m = new.get(z)
            if m and m != z: add(i, m, text, reason, basis)
            r(f"d{i}{z}", "retire-lens-link", "--link-id", k, "--reason", "The second reader: the reason did not fit this row")
            if m == z: add(i, z, text, reason, basis)
def add(i, x, text, reason, basis="context"):
    r(f"a{i}{x}", "add-lens-link", "--extraction-id", i, "--identity" if x.isupper() and "-" not in x else "--needs" if "-" in x else "--icf", x, "--basis", basis, "--basis-text", text, *(["--basis-reason", reason] if basis == "context" else []))
swap(10099, ("MOB", "d465"), dict(MOB="MOB", d465="d465"), "persone con scarsa sensibilità termica e tattile", "A person who does not feel the heat is scalded by water that comes too hot")
swap(10123, ("MOB", "A-REACH"), {"MOB": "MOB", "A-REACH": "A-REACH"}, "ad altezza raggiungibile", "A person reaches the flush button from the toilet at that height")
swap(10274, ("A-EFFORT",), {"A-EFFORT": "A-STABLE"}, "non essere di inciampo", "A person stumbles or a wheel catches on tiles that stand up")
swap(10287, ("A-EFFORT",), {"A-EFFORT": "A-REACH"}, "vietato alle sedie a rotelle", "", "named_in_text")
for z in ("d450", "A-STABLE"): add(10287, z, "pericoloso camminare", "", "named_in_text")
swap(10293, ("MOB", "d420", "A-REACH"), {"MOB": "MOB", "d420": "d465", "A-REACH": "A-REACH"}, "sedia a ruote", "A wheelchair or shower chair rolls in only where there is no edge")
swap(10294, ("MOB", "d420", "A-REACH"), {"MOB": "MOB", "d420": "d420", "A-REACH": "A-STABLE"}, "sedia a ruote", "A person moves over from the wheelchair to the seat")
r.end()
