"""Data step D2: the origin of five figures, each decided from the source's own words. Every cell was judged by the reader named in the reason."""
from lib import *
r = Run("d2_ids")
Q = "The sheet marks this demand (C); its glossary (PDF p. 4) says (C) means demands drawn from the Code de construction du Québec, in force on 7 November 2000: a building code, not a study. The code is not held, so no root_ref_id."
for i in (1108, 1109, 1115): r(f"t{i}", "amend-extraction", "--extraction-id", i, "--field", "root_type", "--value", "committee_assertion", "--reason", Q)
H = "The rule is held: REF-00987, the 2010 ADA Standards, is made up of the 2004 ADAAG (36 CFR part 1191, appendices B and D) and the regulations."
A = {218: "The report would keep the limit the American standard sets for opening doors, and says the limit rests on what door closers can do, not on its own measurements (PDF p. 113): the figure is the rule's.",
     4155: "The 457 mm is what the American standard demands beside a recessed door (PDF p. 114); the report tested 800 and 406 mm and judges the rule's figure acceptable from that. The figure is the rule's; the test stands in row 4177 and is linked as confirming it."}
for i, w in A.items():
    r(f"t{i}", "amend-extraction", "--extraction-id", i, "--field", "root_type", "--value", "committee_assertion", "--reason", w)
    r(f"r{i}", "amend-extraction", "--extraction-id", i, "--field", "root_ref_id", "--value", "REF-00987", "--reason", H)
r("c4177", "relate-extraction", "--from", 4177, "--relation", "confirms", "--to-extraction", 4155, "--stated", "named", "--quote", "demonstrate that \nan 457 mm (18 in.) clearance required in recessed doors is acceptable")
r.end()
