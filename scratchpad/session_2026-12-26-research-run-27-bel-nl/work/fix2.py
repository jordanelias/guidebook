"""The faults of the second round. A setting takes the words of the reader who named the fault, copied from the answer file; the rest is judged here. Resumable: fix2_ids.json."""
import sqlite3
from lib import *
r = Run("fix2_ids"); X = "source_value_extractions"; c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
FL = "building open to the public in Flanders, Belgium, or the shared parts of larger blocks of flats, in the parts built, altered or extended with a permit; binding rule"
OVER = {252: "level difference that a ramp steeper than four percent and no longer than 10 m may bridge before it needs a landing; the clause can also be read as the whole height of the ramp, while its report asks for a landing for every 50 cm; " + FL}
for i in (8462, 8466): r(f"gone{i}", "retire-extraction", "--extraction-id", i, "--reason", "Filed the shorter side of the landing, 120 cm, as its length; the report to the rule gives 150 cm as the length. Written again (second reading of run 27)")
for f in ("again_D2", "again_D1", "again_H"):
    for x in json.load(open(f"{W}/{f}_out.json"))["rows"]:
        if x["ok"] or x["id"] in (8462, 8466): continue
        for z in x["faults"]:
            i = x["id"]; why = f"Second reading of run 27: {z['problem']}"
            if z["field"] == "setting": r(f"set{i}", "correct-cell", "--table", X, "--row", i, "--set", "setting=" + OVER.get(i, z["correct"] + (f"; {FL}" if i == 8467 else "")), "--reason", why)
            if z["field"] == "comparator": r(f"cmp{i}", "amend-extraction", "--extraction-id", i, "--field", "comparator", "--value", z["correct"], "--reason", why)
            if z["field"] == "echo_of": r(f"rt{i}", "amend-extraction", "--extraction-id", i, "--field", "root_type", "--value", "committee_assertion", "--reason", why); r(f"echo{i}", "amend-extraction", "--extraction-id", i, "--field", "echo_of", "--value", "Koninklijk Besluit van 9 mei 1977" if i == 8660 else "Belgian law of 17 July 1975 and its decree of 9 May 1977", "--reason", why)
r("w252", "amend-extraction", "--extraction-id", 252, "--field", "source_section", "--value", "Artikel 19 §4", "--reason", "The rule is a government order, not a decree; the place is the article")
for i in (8470, 8471):
    for f, v in (("--identity", "BLIND"), ("--needs", "A-TACTILE")): r(f"b{i}{v}", "add-lens-link", "--extraction-id", i, f, v, "--basis", "context", "--basis-text", "personen met een visuele handicap", "--basis-reason", "The report to the rule says that the rail running on over the landings and beyond the ends guides people who do not see")
W1 = "It concerns how a person does the laundry from a wheelchair"
for l, a, n in c.execute("select link_id, identity_code, needs_code from v_live_lens_links where extraction_id=8599 and basis_reason like '%cooks%'").fetchall():
    r(f"rl{l}", "retire-lens-link", "--link-id", l, "--reason", "The reason spoke of cooking; the sentence is about the washing machine and the dryer"); r(f"nl{l}", "add-lens-link", "--extraction-id", 8599, *(["--identity", a] if a else ["--needs", n]), "--basis", "context", "--basis-text", "wasmachine en de droger", "--basis-reason", W1)
t = c.execute("select translation_id, translated_text from translations where source_table=? and source_column='claim_text' and source_row_key='8675' and superseded_by_translation_id is null", (X,)).fetchone()
r("en8675", "record-translation", "--source-table", X, "--source-column", "claim_text", "--source-row-id", 8675, "--target-language", "EN", "--stage", "judgment", "--text", t[1].replace("roughly level with the seat", "roughly in line with the seat"), "--translator-kind", "model", "--translator-name", "Claude, second reading instance of run 27", "--supersedes", t[0])
r("en30", "record-translation", "--source-table", X, "--source-column", "claim_text", "--source-row-id", 30, "--target-language", "EN", "--stage", "judgment", "--text", "five per cent for level differences of 50 cm or more", "--translator-kind", "model", "--translator-name", "Claude, author instance of run 27")
r.end()
