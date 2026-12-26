"""The faults of the second reading, the comparator of one contrast figure, and the conditions of the bars under railings. The answers on 8, 30 and 78 are withdrawn while it runs. Resumable: fix2_ids.json."""
from lib import *
r = Run("fix2_ids"); SB = "larger buildings, not homes, Denmark; advice of the Danish association of the blind that binds nobody; "
r("x10631", "retire-extraction", "--extraction-id", 10631, "--reason", "The stored words were the condition only. Written again")
for n in ("q1", "q2"):
    for x in json.load(open(f"{W}/{n}_out.json"))["rows"]:
        for f in x.get("faults", []):
            if f["field"] == "setting": r(f"s{x['id']}", "correct-cell", "--table", "source_value_extractions", "--row", x["id"], "--set", "setting=" + f["correct"], "--reason", "The second reader found the condition incomplete or wrong")
WHY = "The second reader: only the duty comes from the building regulations; that the rail helps as a line to follow is the guide's own finding"
r("e10650", "amend-extraction", "--extraction-id", 10650, "--field", "echo_of", "--clear", "--reason", WHY); r("rr10650", "amend-extraction", "--extraction-id", 10650, "--field", "root_ref_id", "--clear", "--reason", WHY); r("rt10650", "amend-extraction", "--extraction-id", 10650, "--field", "root_type", "--value", "untraced", "--reason", WHY)
r("c10570", "amend-extraction", "--extraction-id", 10570, "--field", "comparator", "--value", ">=", "--reason", "The guide writes 'på 30' here without a word of direction; for the same measure it writes 'Min. 30' on its page on colours indoors and 'minimum 30' on doors, and for the same fittings at home a lightness of at least 0.4, the value it equates with 30. The figure is a least contrast")
r("s10570", "correct-cell", "--table", "source_value_extractions", "--row", 10570, "--set", "setting=" + SB + "toilet, washbasin, towel holder and soap dispenser against what is behind them; the sentence says a difference of 30, elsewhere the guide says at least 30 for the same measure", "--reason", "The least value rests on the guide's other pages, which the setting must say")
for i, to, q, n in ((10321, 10322, "en bred græsrabat, værn eller håndlister med stokkeværn på 20 cm.", "The bar is part of a railing that parts a footway from other traffic; it is no height for things that stand out into a way"),
  (10328, 10636, "med stokkeværn i 20 cm højde", "The bar is part of the guard round a stairwell; it is no height for things that stand out into a way"),
  (10344, 10342, "Afskærmningen af fritstående trapper etableres med værn i højden 1,2 m samt stokkeværn på 0,2 m.", "The bar is part of the guard that closes the space under a stair; it is no height for things that stand out into a way"),
  (10377, 10376, "Etableres stihegn", "The bar is part of a fence along a path; it is no height for things that stand out into a way"),
  (10390, 10389, "Stibomme bør udføres med en lav tværbom/stokkeværn i 15-30 centimeters højde", "The bar is part of a barrier that closes a path; it is no height for things that stand out into a way"),
  (10396, 10395, "Stilladser skal have vandrette markeringer dels i 20 cm højde", "The mark is on scaffolding round building works; it is no height for things that stand out into a way")):
    r(f"k{i}", "relate-extraction", "--from", i, "--relation", "condition_on", "--to-extraction", to, "--stated", "inferred", "--quote", q, "--notes", n)
r.end()
