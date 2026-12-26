"""The faults of the first reading. Settings are the readers' words, taken from their answers; the next reader is another. Resumable: fix1_ids.json."""
import sqlite3
from lib import *
r = Run("fix1_ids"); con = lambda: sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
gone = {10326: "The value held the experience and not the advice", 10358: "Filed under the layout of a room; it is about finding one's bus", 10405: "The danger stood inside a demand; written again as a demand and a finding", 10461: "The size of dots filed as the width of a strip", 10469: "Filed under a clearance kept for wheelchair users",
 10482: "A finding whose words were the demand", 10492: "Wrong subject, and the label named the good arrangement", 10497: "At least 6 to 7 seconds, stored as a range with an upper end", 10509: "Filed under fire doors inside a home", 10514: "Filed under a sound that tells that doors close", 10515: "Filed under mirrors through which one sees others", 10543: "Filed under mirrors through which one sees others",
 10523: "The label did not name what falls short", 10573: "Filed under the mirror of a lift car", 10591: "Filed under storage reached from a wheelchair", 10597: "Filed under pictures and labels", 10613: "The drawing does not say on which side of the door the handle is, and the quantity is the room on that side; named in a gap instead"}
for i, w in gone.items(): r(f"x{i}", "retire-extraction", "--extraction-id", i, "--reason", w + (". Written again" if i != 10613 else ""))
for n in ("p1", "p2", "p3", "p4", "p5"):
    for x in json.load(open(f"{W}/{n}_out.json"))["rows"]:
        i = x["id"]
        if x["ok"] is not False or i in gone: continue
        for f in x["faults"]:
            if f["field"] == "setting": r(f"s{i}", "correct-cell", "--table", "source_value_extractions", "--row", i, "--set", "setting=" + f["correct"], "--reason", "The second reader found the condition incomplete or wrong")
def en(i, t):
    k = con().execute("select translation_id from translations where source_table='source_value_extractions' and source_column='claim_text' and source_row_key=? and superseded_by_translation_id is null", (str(i),)).fetchone()[0]
    if f"en{i}" not in r.d: r(f"en{i}", "record-translation", "--source-table", "source_value_extractions", "--source-column", "claim_text", "--source-row-id", i, "--supersedes", k, "--target-language", "EN", "--stage", "judgment", "--text", t, "--translator-kind", "model", "--translator-name", "Claude, second reader of run 33")
en(10437, "Pedestrian crossings must be made at right angles to the pavement edges on both sides.")
en(10583, "Letter boxes should be large enough to hold publications in braille. They should therefore be at least 36 cm wide and 36 cm deep, with an opening at least 3 cm high and 32 cm long.")
for f, c in (("--identity", "DEAFBLIND"), ("--icf", "b230"), ("--needs", "A-TACTILE")): r(f"a10438{c}", "add-lens-link", "--extraction-id", 10438, f, c, "--basis", "context", "--basis-text", "kombineret syns- og hørehandicap", "--basis-reason", "A person who neither sees nor hears well has neither the light nor the sound to go by", "--connection-ref", "REF-01266")
r("g375", "add-gap", "--category", "ST", "--priority", "P3", "--section", "REF-01267", "--jurisdiction", "DNK", "--language", "EN", "--description", "The Danish paper on toilet rooms (REF-01267, page 297) suggests 375 mm between the door and the side wall for the room of a powered wheelchair, and its drawing shows 550 mm for the larger room. It does not say on which side of the door the handle is, so the figure is not filed under the room on the handle side.")
r("gstep", "add-gap", "--category", "CR", "--priority", "P3", "--section", "REF-01266", "--jurisdiction", "DNK", "--language", "DA", "--parameter", 24, "--description", "A threshold pulls two ways. The guide of the Danish association of the blind (REF-01266, page doere) says that people with a visual impairment often use the doorstep to notice, with the white cane, that a door has been passed. People who use wheelchairs or walk with difficulty are served by the lowest threshold. The guide does not ask for a raised one and gives no height. Owed: what else tells a blind person that a door has been passed where the floor is level (a change of floor covering, for instance), and any test of it.")
r.end()
