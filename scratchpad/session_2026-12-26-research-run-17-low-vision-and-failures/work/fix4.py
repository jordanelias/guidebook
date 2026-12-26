"""Faults of the second round (again_1, again_2), applied row by row. Resumable: fix4_ids.json."""
from lib import *
r = Run("fix4_ids"); V2 = json.load(open(W + "/row_ids_V2.json"))["carh"]["extraction_id"]
SC = "in buildings under the regulation, farm buildings and those for animals included; not small detached dwellings of one unit on one storey up to 30 m2, one-unit holiday homes, or lodgings for mountain farming, reindeer herding or forestry (§ 1-2 (2) and (3))"
SET = {5581: "communication routes " + SC, 5582: "communication routes " + SC, 5652: f"differences of level on communication routes, {SC}; they are to be marked as well as lit", 5653: f"openings in floors on communication routes, {SC}; the clause does not say how they are secured",
 V2: "buildings that are entered through a car park, if no adequate thought is given to a safe and accessible way in through it; an expectation, not a count",
 5422: "external doorways; where an upstand or weather bar cannot be avoided, it is at most 15 mm high and has chamfered edges",
 5520: "walls of a lift car, preferably in a colour that contrasts with the floor, which should also be matt; in smaller lifts (minimum 1400 x 1000 mm) a mirror at the rear, not the full height of the cabin, may be required to assist wheelchair users",
 5570: "light in every class of building; the Australian draft of 2009 specifies levels sufficient for people who have low vision only for the areas of public transport buildings (Class 9b) used by passengers (H2.12); no level is given here"}
for i, s in SET.items(): r(f"s{i}", "correct-cell", "--table", "source_value_extractions", "--row", i, "--set", "setting=" + s, "--reason", "Second round of reading: a scope, exception or condition of the source was missing.")
r("e5574", "amend-extraction", "--extraction-id", 5574, "--field", "echo_of", "--clear", "--reason", "The judgment is the source's own; the standard is named for the shape of the arrow only, in the setting.")
r("x5623", "retire-extraction", "--extraction-id", 5623, "--reason", "Filed under seating; the passage asks for level resting places and names no seat. Written anew under the intermediate landing.")
r.end()
