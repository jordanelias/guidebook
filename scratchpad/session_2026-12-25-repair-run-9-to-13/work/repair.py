"""Puts the four readers' corrections (read_A..D_out.json) into the rows, on the database GUIDEBOOK_DB_PATH names, in the readers' own
words unless said here. Resumable: repair_ids.json. What is not taken, and why, stands in SKIP."""
import sqlite3
from lib import *
import db, dbcore
r = Run("repair_ids"); X = "source_value_extractions"
c = sqlite3.connect(os.environ["GUIDEBOOK_DB_PATH"]); c.row_factory = sqlite3.Row
one = lambda i: c.execute(f"select * from {X} where extraction_id=?", (i,)).fetchone()
F = {p: f"scratchpad/{S}/work/read_{p}_out.json" for p in "ABCD"}
rows = {x["id"]: (p, x) for p in F for x in json.load(open(R + "/" + F[p]))["rows"]}
SKIP = {(2727, "comparator"): "The sentence says how much more a child needs, 'up to'; <= would read as a most allowed. Its three neighbours in the same sum are held the same way, and the setting says 'at the most'.",
        (18, "role"): "Filed as finding on purpose: what the code states beside its governing ceiling.", (26, "role"): "The same.", (29, "role"): "The same.", (35, "role"): "The same.",
        (33, "role"): "It names no measure; an older decision.", (458, "role"): "Confirmed as finding on 2026-12-15."}
REFILE = {36: "says which buildings an Australian standard covers, no gradient", 39: "says boarding ramps are among the least accessible elements, no gradient", 41: "says ramps bring problems of their own, no gradient",
          42: "slope of gravel park trails, parameter 66", 43: "slope of gravel park trails, parameter 66; the harm is not marked", 456: "judges the Japanese mandatory standards as a whole, no gradient",
          2701: "a condition (from what depth on the free floor is asked for), with no row it limits", 2710: "a condition (up to what height a side approach is allowed), with no row it limits"}
NOTE = "Second reader: "
for i, (p, x) in rows.items():
    for f in x.get("faults") or []:
        k, v, why = f["field"], f["correct"], NOTE + f["problem"][:400]
        if (i, k) in SKIP: continue
        if k == "setting":
            if one(i)["setting"]: r(f"set{i}", "correct-cell", "--table", X, "--row", i, "--set", f"setting={v}", "--reason", why)
            else: r(f"set{i}", "amend-extraction", "--extraction-id", i, "--field", "setting", "--value", v, "--reason", why)
        elif k == "comparator": r(f"cmp{i}", "amend-extraction", "--extraction-id", i, "--field", "comparator", "--value", v, "--reason", why)
        elif k == "where": r(f"where{i}", "amend-extraction", "--extraction-id", i, "--field", "source_section", "--value", v, "--reason", why)
# conditions: the edge first, where a held figure depends on it
r("edge1412", "relate-extraction", "--from", 1412, "--to-extraction", 1365, "--relation", "condition_on", "--stated", "named", "--quote", one(1365)["claim_text"])
for i in (1365, 2700): r(f"role{i}", "amend-extraction", "--extraction-id", i, "--field", "figure_role", "--value", "condition", "--reason", NOTE + rows[i][1]["faults"][0]["problem"][:400])
# the same fault in rows no reader was given, named by the readers
SCOPE = "in those that must be of universal design (one in ten and at least one on a floor that has them; the only one where there is only one); "
for i in range(1797, 1805):
    s = one(i)["setting"]
    r(f"set{i}", "correct-cell", "--table", X, "--row", i, "--set", "setting=" + s.replace("a workplace; ", "a workplace, " + SCOPE), "--reason", NOTE + "the excerpt's scope was left out, as in 1826 and 1828.")
for i in (2368, 2371, 2373, 2376, 2378): r(f"set{i}", "correct-cell", "--table", X, "--row", i, "--set", f"setting={one(i)['setting']}; not asked for at the entry door of a hospital patient room", "--reason", NOTE + "the exception in 404.2.4 was left out, as in 2703.")
r("set2124", "correct-cell", "--table", X, "--row", 2124, "--set", f"setting={one(2124)['setting']}; an example", "--reason", NOTE + "the drawing is titled 'One example', as for 2271.")
# groups
link = lambda i, code: c.execute("select link_id from v_live_lens_links where extraction_id=? and ? in (identity_code, icf_code, needs_code)", (i, code)).fetchone()
def drop(i, code, why):
    l = link(i, code)
    if l and f"drop{i}{code}" not in r.d: r(f"drop{i}{code}", "retire-lens-link", "--link-id", l[0], "--reason", NOTE + why)
drop(1830, "b210", "a mirror reaching down serves those who sit or are short, not a function of seeing.")
drop(1622, "A-NOSOUND", "the words name no one and say nothing of hearing; no person took part in the test.")
for i, flag, code, basis, text, why in (
        (1956, "--icf", "b280", "named_in_text", "spasmesmerter", None), (1961, "--icf", "b280", "named_in_text", "svært smertefullt", None),
        (1963, "--icf", "d450", "context", "To rullatorbrukere", "The two walked behind a rollator"), (1963, "--needs", "A-STABLE", "named_in_text", "dårlig balanse", None),
        (1835, "--icf", "d445", "context", "He also had a physical impairment that inﬂuenced his decisions on adapting his home", "What he tells of is reach, which his physical impairment bears on"),
        (1835, "--needs", "A-REACH", "context", "He also had a physical impairment that inﬂuenced his decisions on adapting his home", "What he tells of is reach, which his physical impairment bears on")):
    drop(i, code, "the words given do not bear this group; others do.")
    r(f"add{i}{code}", "add-lens-link", "--extraction-id", i, flag, code, "--basis", basis, "--basis-text", text, *(["--basis-reason", why] if why else []))
# harms: what falls short is named first
for i, what in ((38, "steep ramp slope when boarding a transit bus"), (40, "ramp inclines of 6.5 and 12 percent"), (455, "a ramp steeper than 1:8"), (1415, "protection of the living space from loud, uncontrolled, repeated or intermittent noise")):
    r(f"short{i}", "relate-extraction", "--from", i, "--relation", "insufficient", "--to-label", what, "--to-kind", "unnamed", "--stated", "unnamed", "--quote", one(i)["claim_text"])
for i in (37, 38, 40, 41, 455, 1415): r(f"harm{i}", "correct-cell", "--table", X, "--row", i, "--set", "harm_finding=1", "--reason", NOTE + "the source says that this hurts or fails people.")
r("retire1974", "retire-extraction", "--extraction-id", 1974, "--reason", NOTE + "how many are tired by company at home because of their hearing is no measure of noise in a room, and no parameter or provision fits it.")
# words of a qualitative value: no verb (GAP-759)
L = R + f"/scratchpad/{S}/spot-repairs.jsonl"
for i, v in ((33, rows[33][1]["faults"][0]["correct"]), (37, rows[37][1]["faults"][0]["correct"]), (40, "ramp ascent transfers a load of 2 to 3 times body weight through the shoulders, forces which can be directly linked to shoulder injury"),
             (69, "the slopes gave no difficulty to the wheelchair users"), (1976, rows[1976][1]["faults"][0]["correct"])):
    was = one(i)["claimed_value"]
    if was == v or f"hand{i}" in r.d: continue
    why = NOTE + next(f["problem"] for f in rows[i][1]["faults"] if f["field"] in ("value", "quote"))
    c.execute(f"UPDATE {X} SET claimed_value=?, notes=trim(coalesce(notes,'') || ?), updated_at=?, updated_by_session=? WHERE extraction_id=?", (v, f" || {dbcore.now()[:10]} claimed_value SET {was} -> {v} ({why})", dbcore.now(), S, i)); c.commit()
    open(L, "a").write(json.dumps({"issue_key": "claimed-value-names-the-example", "model": "claude-opus-5-6", "table": X, "row_key": str(i), "column": "claimed_value", "before": was, "after": v, "statement": f"UPDATE {X} SET claimed_value=? WHERE extraction_id={i}", "reason": why, "recheck": "read back"}, ensure_ascii=False) + "\n")
    r.d[f"hand{i}"] = {"extraction_id": i}; json.dump(r.d, open(r.p, "w"), ensure_ascii=False, indent=0)
# standing
for i, (p, x) in rows.items():
    if i == 1974: continue
    y = one(i); scan = db._covering_scan(c, y["ref_id"], y["parameter_id"])
    if i in REFILE: to, why = "preliminary", f"Read by a second instance ({F[p]}): {REFILE[i]}. Awaits filing anew."
    elif scan is None or scan["text_scope"] != "full": to, why = "reviewed", f"Checked against the source by a second instance ({F[p]}); no full reading of the source is recorded for its parameter (OR-11a)."
    else: to, why = "verified", f"Checked against the source by a second instance that had not written it ({F[p]}); its corrections are in the row."
    r(f"st{i}", "amend-extraction", "--extraction-id", i, "--field", "extraction_status", "--value", to, "--reason", why)
r.end()
import collections; print(collections.Counter(one(i)["extraction_status"] for i in rows))
