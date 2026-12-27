"""The first second reader's corrections (read_A_out.json). Resumable: v5_ids.json."""
P = "scratchpad/session_2026-12-27-value-session-4/work/"
exec(open(P + "v2.py").read().split("BE = ")[0].replace('Run("v2_ids")', 'Run("v5_ids")')); DRY = False
exec(open(P + "v1.py").read().split("DIR = [")[0].split("def flag")[1].join(["def flag", ""])); import sqlite3
def db(): c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True); c.row_factory = sqlite3.Row; return c
OUT = "Second reader (scratchpad/session_2026-12-27-value-session-4/work/read_A_out.json): "
CL = "; the distance is made up of climbs of 12 m, each followed at once by the way down, at most five climbs"
for e, s in db().execute("select extraction_id, setting from source_value_extractions where ref_id='REF-01161' and retired_at is null and (setting like 'a sloped way outdoors%' or setting like 'ramp 12 m long outdoors%')").fetchall():
    n = s.replace("a sloped way outdoors, tried on a ramp 12 m long set at five slopes", "laboratory ramp indoors, 12 m long, meant to stand for a slope outdoors, set at five slopes").replace("ramp 12 m long outdoors in Norway,", "laboratory ramp indoors in Norway, 12 m long, meant to stand for a slope outdoors,")
    if e in (1852, 1854, 1855, 1950, 1951, 1952, 1953, 1954, 1955, 9963, 9964): n += CL
    r(f"s{e}", "correct-cell", "--table", X, "--row", e, "--set", "setting=" + n, "--reason", OUT + "section 2.7 says that the tests were held indoors" + (", section 2.2 that each climb of 12 m was followed by the way down" if CL in n else ""))
r("c1863", "amend-extraction", "--extraction-id", 1863, "--field", "comparator", "--value", ">=", "--reason", OUT + "the sentence says at least 10 metres")
W1 = "auf einen Rollstuhl oder Rollator angewiesen"
for k in ("MOB", "d465", "d450", "A-EFFORT"):
    old = db().execute("select link_id from extraction_lens_links where extraction_id=116 and identity_code=? and retired_at is null", (k,)).fetchone()
    if old and f"n116{k}" not in r.d: r("x116", "retire-lens-link", "--link-id", old[0], "--reason", OUT + "the link gave no words; written again with those of the leaflet")
    tie(116, k, "REF-01161", W1, "The leaflet says that these people may depend on a ramp; how far they go up a slope without a rest was measured in the Norwegian test")
for l in db().execute("select link_id, coalesce(identity_code,icf_code,needs_code) k, basis_reason b from extraction_lens_links where extraction_id=9454 and retired_at is null and basis_text='frihøjde'").fetchall():
    r(f"x9454{l['k']}", "retire-lens-link", "--link-id", l["link_id"], "--reason", OUT + "the word does not stand in the source")
    r(f"m9454{l['k']}", "add-lens-link", "--extraction-id", 9454, flag(l["k"]), l["k"], "--basis", "context", "--basis-text", "fri højde", "--basis-reason", l["b"], "--connection-ref", "REF-01139")
row("de3", "REF-01040", 12, "claim", "10", "Die Längsneigung darf grundsätzlich 3 % nicht überschreiten. Sie darf \nbis zu 6 % betragen, wenn in Abständen von höchstens 10 m Zwischenpodeste mit einem Längsgefälle von \nhöchstens 3 % angeordnet werden.", "footpath outdoors on the plot of a building open to the public, Germany (standard of 2010, part 1); part 2 asks the same for homes; where its slope is more than 3 and up to 6 %; the landings themselves may slope up to 3 %; not a ramp, whose runs are at most 600 cm", "DIN 18040-1:2010-10, 4.2.1, printed p. 8 (PDF p. 9)", "DEU", ("MOB", "d465", "d450", "A-EFFORT"), "context", "Rollstuhl- und Rollatornutzer", "The clause is on paths that people with a wheelchair or a rollator can travel easily; how far they go up a slope without a rest was measured in the Norwegian test", "REF-01161", "m", "<=", "höchstens 10 m", "The slope along the way may in principle not exceed 3 %. It may be up to 6 % if intermediate landings with a slope along the way of at most 3 % are placed at intervals of at most 10 m.", ("--locator-scheme", "section", "--loc-section", "4.2.1"))
d = db().execute("select detail from determination_gates where gate_id=34").fetchone()[0]
new = d.replace("A Norwegian test on a ramp outdoors,", "A Norwegian test on a ramp set up indoors,"); assert new != d
for g in db().execute("select gate_id, identity_code, icf_code, needs_code from determination_gates where parameter_id=66 and resolved_at is null and detail like '%A Norwegian test on a ramp outdoors,%'").fetchall():
    r(f"g{g[0]}", "resolve-determination-gate", "--gate-id", g[0], "--rationale", "The Norwegian test was held indoors; the question is written again with that")
    r(f"gn{g[0]}", "raise-determination-gate", "--verdict", "QUESTION", "--parameter-id", 66, *sum(([a, v] for a, v in zip(("--identity", "--icf", "--needs"), g[1:]) if v), []), "--detail", new)
r.end()
q = json.load(open(W + "/questions.json"))
def sub(k, a, b):
    if b in q[k]["text"]: return
    assert a in q[k]["text"], (k, a); q[k]["text"] = q[k]["text"].replace(a, b)
sub("q11", "Indoors no source held asks for as much:", "Indoors no source held asks for as much above people on foot:")
sub("q12", "2 m at 1:12 in Britain and Ireland.", "2 m at 1:12 in Britain and Ireland. Some allow longer stretches at 1:20: 12 m in the Danish handbook on streets, 15 m in the rule of Singapore, 18 m in a guide by the occupational therapists of an English city.")
sub("q12", "In a Norwegian test outdoors all 21 people, five of them helpers pushing a wheelchair, went at least 10 m without a rest at every slope from 1:20 to 1:10; at 1:10 one gave up after 10 m, four after 24 m and two after 48 m.", "In a Norwegian test on a ramp of 12 m, set up indoors, all 21 people, five of them helpers pushing a wheelchair, went up at least 10 m at every slope from 1:20 to 1:10. Going up, down and up again at 1:10, one gave up in the first climb, with blisters and in a borrowed chair, four after two climbs and two after four.")
sub("q12w", "In a Norwegian test outdoors nine people", "In a Norwegian test on a ramp set up indoors nine people")
sub("q12w", "wants a landing to rest on every 12 m.", "wants a landing to rest on every 12 m on ramps steeper than 1:25.")
sub("q70", "Two figures go further, each for a case of its own:", "Three figures go further, each for a case of its own:")
sub("q70", "a Swiss leaflet calls 350 to 520 mm best.", "a Swiss leaflet calls 350 to 520 mm best; and the Portuguese rule has, for stairs in the street, a tread of 750 mm with steps of 125 to 150 mm.")
json.dump(q, open(W + "/questions.json", "w"), ensure_ascii=False, indent=1)
j = json.load(open(W + "/judgment.json"))
for x in j["directions"]:
    if x["parameter"] == 35 and "Québec" not in x["reason"]: x["reason"] += ". One source sets a limit without a figure: criteria from Québec for people with a visual impairment ask that the landing before an outside stair be not excessively deep"
for x in j["same_case"]:
    if x["from"] == 242: x["reason"] = x["reason"].replace("In a Norwegian test everyone went at least 10 m without a rest,", "In a Norwegian test on a ramp of 12 m everyone went up at least 10 m,") if "ramp of 12 m" not in x["reason"] else x["reason"]
    if x["from"] == 242 and "footpaths" not in x["reason"]: x["reason"] += ". For footpaths outdoors, which are not ramps, the German standard itself lets landings lie 10 m apart"
json.dump(j, open(W + "/judgment.json", "w"), ensure_ascii=False, indent=1)
