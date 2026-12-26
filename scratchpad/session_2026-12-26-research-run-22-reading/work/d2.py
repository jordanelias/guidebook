"""Data step D2, second part: the origin of figures that name a rule, each decided from the source's own words."""
from lib import *
r = Run("d2_ids"); RT = lambda i, w: r(f"t{i}", "amend-extraction", "--extraction-id", i, "--field", "root_type", "--value", "committee_assertion", "--reason", w)
Q = "The sheet marks this demand (C); its glossary (PDF p. 4) says (C) means demands drawn from the Code de construction du Québec, in force on 7 November 2000: a building code, not a study. The code is not held, so no root_ref_id."
for i in (1102, 1116, 1128, 1141, 1143, 1179, 1205, 1382): RT(i, Q)
RT(598, "The brochure says that protection against the noise of building services is ruled by DIN 4109 (PDF p. 8), a German standard; the summary repeats its limit. Not a study. The standard is not held.")
for i in (668, 669): RT(i, "The text gives the figure as a recommendation 'nach DIN 4109' (PDF p. 8), a German standard, not a study. The standard is not held.")
for i in (670, 671): RT(i, "The value comes from the equation of DIN 18041, which the brochure names for it: a German standard, not a study. The standard is not held.")
for i in (5937, 5938): RT(i, "The factor is reckoned from the contrast K that DIN 32975 asks for: a German standard, not a study. That it is reckoned and rounded up stands in the setting. The standard is not held.")
RT(1725, "The booklet takes the figure from NS 11001-1:2009, a Norwegian standard, not a study. The standard is not held.")
RT(1757, "The booklet takes the demand from the Norwegian building regulation TEK10 and its guidance, which it quotes: a rule, not a study. That edition is not held.")
for i in (2238, 2240, 2241): RT(i, "The paragraph opens 'Enligt gällande bostadsstandard' (by the housing standard in force, PDF p. 19), which the letter names as SS 91 42 21 throughout: a Swedish standard, not a study. It is not held.")
RT(2248, "The section opens by saying that the building rules point to SS 91 42 21 (PDF p. 20) and gives its measures: a Swedish standard, not a study. It is not held.")
for i in (87, 88):
    RT(i, "The table is headed with article 4.30 of the Bbl, the Dutch decree on buildings: a rule, not a study.")
    r(f"r{i}", "amend-extraction", "--extraction-id", i, "--field", "root_ref_id", "--value", "REF-01043", "--reason", "The decree is held as REF-01043.")
r.end()
