"""The faults of the first reading. A setting, a comparator and an English text take the reader's words, copied from the answer files. Resumable: fix1_ids.json."""
import sqlite3
from lib import *
r = Run("fix1_ids"); X = "source_value_extractions"; con = lambda: sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
WHY = "Second reading of run 28: "
GONE = {8727, 8742, 8798, 8827, 9069, 9076, 9096, 9110, 9132, 9133, 8970, 8971, 8976, 8980, 8981, 8990, 8992, 8995, 8998, 9008, 9011}
for n in (1, 2, 3, 4):
    for x in json.load(open(f"{W}/read_{n}_out.json"))["rows"]:
        i = x["id"]
        if x["ok"]: continue
        if i in GONE:
            r(f"gone{i}", "retire-extraction", "--extraction-id", i, "--reason", WHY + " ".join(z["problem"] for z in x["faults"])[:400] + (" Row 8975 holds the words already." if i == 8976 else " Written again under the right subject.")); continue
        for z in x["faults"]:
            if z["field"] == "setting": r(f"set{i}", "correct-cell", "--table", X, "--row", i, "--set", "setting=" + z["correct"], "--reason", WHY + z["problem"])
            if z["field"] == "comparator": r(f"cmp{i}", "amend-extraction", "--extraction-id", i, "--field", "comparator", "--value", z["correct"].strip(), "--reason", WHY + z["problem"])
def drop(i, codes, why):
    for l, a, b, c in con().execute("select link_id, identity_code, icf_code, needs_code from v_live_lens_links where extraction_id=?", (i,)).fetchall():
        if (a or b or c) in codes: r(f"rl{l}", "retire-lens-link", "--link-id", l, "--reason", WHY + why)
def add(i, codes, basis, text, reason=None):
    for f, v in codes: r(f"nl{i}{v}", "add-lens-link", "--extraction-id", i, f, v, "--basis", basis, "--basis-text", text, *(["--basis-reason", reason] if reason else []))
D = [("--identity", "DEAF"), ("--icf", "b230")]; HA = "The sound reaches the person through the hearing aid"
drop(8782, {"DEAF", "b230", "A-NOSOUND"}, "the reason spoke of sight; quiet rooms help people hear"); add(8782, D, "context", "personen met een auditieve beperking", "Echoes and noise drown speech for people who hear little")
drop(8783, {"DEAF", "b230", "A-NOSOUND", "BLIND", "b210", "A-NOSIGHT"}, "sound amplification is asked for people who hear little, and works through the ear"); add(8783, D + [("--needs", "A-AT")], "context", "gehoorprothese", HA)
for i in (8982, 9062): drop(i, {"DEAF", "b230", "A-NOSOUND"}, "a loop carries sound, not sight"); add(i, D + [("--needs", "A-AT")], "context", "gehoorprothese", HA)
drop(9157, {"DEAF", "b230", "A-NOSOUND"}, "horns that lead by sound give nothing to a person who does not hear")
drop(9024, {"MOB", "d465", "A-EFFORT"}, "the reason spoke of a slope"); add(9024, [("--identity", "MOB"), ("--icf", "d465"), ("--needs", "A-EFFORT")], "context", "vertraging van de rolstoelgebruikers", "Carpet slows a person who pushes a wheelchair and the wheels catch in it")
add(8793, [("--identity", "BLIND"), ("--icf", "b210"), ("--needs", "A-NOSIGHT")], "context", "Blinden of slechtzienden hebben een parkeerplaats dichtbij de toegang nodig", "Close to the entrance they run less risk of losing their way")
add(9094, [("--icf", "d440"), ("--needs", "A-PRECISION")], "named_in_text", "personen die problemen hebben om dingen vast te grijpen en te bedienen")
for i in (9148, 9154):
    t = [z["correct"] for x in json.load(open(W + "/read_4_out.json"))["rows"] if x["id"] == i for z in x["faults"] if z["field"] == "english"][0]
    o, = con().execute("select translation_id from translations where source_table=? and source_column='claim_text' and source_row_key=? and superseded_by_translation_id is null", (X, str(i))).fetchone() if f"en{i}" not in r.d else (0,)
    old = con().execute("select translated_text from translations where translation_id=?", (o,)).fetchone()
    if i == 9148 and old: t = t + " " + old[0].split("on a die. ", 1)[1]
    r(f"en{i}", "record-translation", "--source-table", X, "--source-column", "claim_text", "--source-row-id", i, "--target-language", "EN", "--stage", "judgment", "--text", t, "--translator-kind", "model", "--translator-name", "Claude, second reading instance of run 28", "--supersedes", o)
r.end()
