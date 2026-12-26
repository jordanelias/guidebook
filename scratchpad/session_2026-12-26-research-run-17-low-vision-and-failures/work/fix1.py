"""The second readers' faults of the first reading (read_A to read_D), applied row by row. Rows whose quote or subject was wrong are withdrawn and stand anew in rows_B2 and rows_N2. Resumable: fix1_ids.json."""
from lib import *
r = Run("fix1_ids"); t = Run("term_ids")
o = r("opn.o", "observe-term", "--ref-id", "REF-01083", "--surface-form", "Åpninger i gulv", "--language", "NO", "--locator", "§ 12-6 (4)", "--context-quote", "Åpninger i gulv skal sikres slik at personer og husdyr ikke utsettes for fare.")
n = o and r("opn", "add-term", "--from-observation", o["observation_id"], "--canonical-en", "opening in a floor", "--rationale", "A hole or shaft in the floor itself; the terms held are on a rail along a drop (TERM-411), on gratings and on guards.", "--definition", "A hole, shaft or gap in the floor of a way or room, by whether people are kept from falling into it.", "--domain", "circulation", "--attestation", "other_source", "--distinct-from", "TERM-411", "--distinct-from", "TERM-137", "--distinct-from", "TERM-138")
if n:
    r("opn.d", "decline-parameter", "--term-id", n["term_id"], "--reason", "A provision, described by how it is made safe; it is not one quantity.")
    d = json.load(open(W + "/term_ids.json")); d["opn"] = n["term_id"]; json.dump(d, open(W + "/term_ids.json", "w"))
SET = {5355: "approximate height above the ground up to which a long cane swept from side to side finds an object; what hangs above it is missed",
 423: "Columns and similar, in buildings required to meet universal design, marked at two heights as an alternative to 0.4 to the surroundings (12-6 (6) f). Scale of 0 to 1 as written (decimal comma); no formula named",
 5371: "longest distance comfortably covered at a stretch by many people, above all those who are older or have mobility impairments; not given for a slope: on a sloped path the handbook suggests a shorter interval",
 5412: "opening of an external door needed for a blind person with a guide dog; 1.2 m with a sighted guide; a caption on the same page recommends at least 1.2 m for either",
 5453: "adjustable reading lamp that raises the task area to 1,000 or 1,500 lux in an office lit to around 500 lux; the same lamp in an area lit to 50 lux will probably cause problems",
 5459: "daylight inside buildings, when it becomes more of a hindrance than a help; the handbook names film, tinted glass, shields and blinds as means",
 5460: "walls inside buildings; pale for walls and ceilings, so that light is spread; a soft sheen finish is satisfactory, but matt is preferable where glare may cause problems; small-patterned wallpaper may be used in given areas",
 5484: "signs in and outside buildings, in general; the chart on p. 68 asks instead for dark lettering on a white board where the sign stands against red brick, dark stone or green vegetation",
 5497: "signs likely to be obstructed, such as in a crowd, or signs fixed to the ceiling or standing out from walls; in addition to wall signs",
 5504: 'buildings in general; a suggestion ("could"); many people with sight loss are older and may also hear badly',
 5520: "walls of a lift car, preferably in a colour that contrasts with the floor, which should also be matt",
 5535: "escalators, whose entry and exit must also be clearly visible and well lit",
 5539: 'isolation valves, switches and fuse panels; the words as printed lack a "limited" before "physical agility"',
 5572: "seats in theatres, cinemas and other assembly buildings (Class 9b); the source suggests that they could be provided in the same ratio as wheelchair seating",
 5573: "braille and raised sign on a door, where it cannot stand on the wall beside it; given as an example of a place stated precisely; a distance that no parameter holds, so it stands in words"}
for i, s in SET.items(): r(f"s{i}", "correct-cell", "--table", "source_value_extractions", "--row", i, "--set", "setting=" + s, "--reason", "Second reading: a condition, strength or scope of the source was missing or overstated.")
def am(i, f, v): r(f"a{i}{f}", "amend-extraction", "--extraction-id", i, "--field", f, "--value", v, "--reason", "Second reading: the cell did not say what the passage says.")
for i, v in ((5355, "approx"), (5371, "<="), (5372, "approx"), (5493, "approx")): am(i, "comparator", v)
for i in (5506, 5508, 5549, 5570, 5574): am(i, "figure_role", "finding"); am(i, "root_type", "untraced"); r(f"rr{i}", "amend-extraction", "--extraction-id", i, "--field", "root_ref_id", "--clear", "--reason", "The passage reports; it names no source for it.")
am(5406, "echo_of", "RNIB, Seeing Streets Differently (2021)"); am(5409, "echo_of", "RNIB, Seeing Streets Differently (2021)"); am(5574, "echo_of", "AS1428.1")
for i, f, c, b, tx, y in ((5365, "--icf", "d450", "named_in_text", "those with mobility impairments", None), (5365, "--needs", "A-STABLE", "named_in_text", "those with mobility impairments", None),
 *[(5422, f, c, "context", "people with sight loss", "A raised threshold is not seen by people who see badly") for f, c in (("--identity", "BLIND"), ("--icf", "b210"), ("--needs", "A-NOSIGHT"))]):
    r(f"l{i}{c}", "add-lens-link", "--extraction-id", i, f, c, "--basis", b, "--basis-text", tx, *(["--basis-reason", y] if y else []))
for i, y in ((5373, "The quote lost the space in 'right angles' to a soft hyphen of the file; written anew with the space."), (5432, "Filed as the depth of the field; the drawing on the page shows that 400 mm is the plain floor before it. Written anew under the setback, with the depth of 800 mm as its own row."), (5445, "Filed under glare; the passage is on shadows and sudden change of light. Written anew there."), (5583, "The term is on light outdoors; the clause is on ways in buildings. Written anew under light suited to what people need to see."), (5584, "The term is on a rail along a drop; the clause is on openings in floors. Written anew under its own term.")): r(f"x{i}", "retire-extraction", "--extraction-id", i, "--reason", y)
g = json.load(open(W + "/post_ids.json"))["g2"]["gap_id"]
r("gap2", "correct-cell", "--table", "gaps", "--row", g, "--set", "description=RNIB's handbook Building Sight (REF-01223) disagrees with itself in four places. Light: around twice what the code gives for circulation (p. 48 and 55), or 25 to 50 per cent more (p. 56). Height of signs on a wall: 1.4 to 1.6 m (p. 67), or 1400 to 1700 mm (p. 73). Raised characters: 15 to 60 mm (p. 68), or 25 to 60 mm for numbers on doors (p. 64). Contrast of the tactile warning at an outside stair: 50 points (p. 42), a level that its own table on p. 60 does not have.", "--reason", "The drawing on p. 42 settles the fifth place: 400 mm is the floor before the tactile surface, 800 mm its depth.")
g1 = json.load(open(W + "/post_ids.json"))["g1"]["gap_id"]
r("gap1", "amend-gap", "--gap-id", g1, "--append-note", "Also without a parameter: how far the tactile field runs beyond the width of the steps on each side (at least 400 mm, drawing on p. 42), the size of a stud (25 mm across, 5 mm high, drawing on p. 29), a coloured band at the edge of a notice for people who have lost one side of their sight (p. 72), and in REF-01224 the distance of a sign from the latch side of a door (50 to 100 mm).")
r.end()
