"""Turning circle: two figures that describe wheelchairs and ask for nothing become findings; the rows read once are translated, their origin recorded, their settings completed. Resumable: a2_ids.json."""
from lib import *
r = Run("a2_ids"); WHO = "Claude, author instance of value session 2"; X = "source_value_extractions"
for i in (712, 713): r(f"role{i}", "amend-extraction", "--extraction-id", i, "--field", "figure_role", "--value", "finding", "--reason", "Value session 2: the sentence (p. 89) gives the turning circle that such wheelchairs have; what the study asks for is the space it works out from it two sentences later, 1.85 by 1.85 m, held as extractions 722 and 1039")
DEC = "Tillgänglighetsförordningen, "; ACT = "The figure is the rule's own or quotes a rule; the source states it and measures nothing"
ROWS = [ # row, source of the figure (held number), rule as the source names it, setting or None, English
 (342, "REF-01040", None, None, "150 cm wide and 150 cm long for changes of direction and manoeuvring"),
 (343, "REF-01040", None, "circulation area (Bewegungsfläche) of the shared ways of a building with barrier-free dwellings, up to the entrance of the dwellings, for change of direction and manoeuvring; a square of 150 cm by 150 cm (side length), not a circle", "150 cm wide and 150 cm long for changes of direction and manoeuvring"),
 (344, "REF-01040", None, None, "a space of at least 150 cm × 150 cm for turning is there"),
 (298, "REF-01017", DEC + "5 § 2 mom.", "connecting route inside a building other than a home, or in the common rooms of a residential building, that is narrower than 1 500 mm: a turning space at intervals of 15 m; the guide gives the decree's words ('minst 15 meters mellanrum', at least 15 metres apart, where the decree itself in Finnish has at most 15)", "a turning space that corresponds to a circle with a diameter of at least 1 500 millimetres"),
 (299, "REF-01017", DEC + "6 § 2 mom.", "hall and kitchen of a home in a residential building that by 7 § must have a lift besides stairs; the guide gives the decree's words and says that the space makes them fit for people who use a wheelchair or a wheeled walking aid", "a turning space that corresponds to a circle with a diameter of at least 1 300 millimetres"),
 (308, "REF-01017", DEC + "6 § 3 mom.", "hall and kitchen of a home meant for service housing or supported living of people with a mobility or functional impairment, whatever the number of storeys; the guide gives the decree's words", "there shall be in the hall and the kitchen of homes meant for service housing or for supported housing for people with impaired mobility or functional capacity a turning space that corresponds to a circle with a diameter of at least 1 500 millimetres."),
 (315, None, "Code de construction du Québec, 3.8.3.2. 1) b)", "each side of any door that gives access to a suite of article 3.8.2.12. (in hotels and motels, the suites that must be barrier-free, at least 10 percent); the guide gives the building code's words", "a manoeuvring area at least 1500 mm in diameter on each side of any door"),
 (270, "REF-01044", None, "landing of a lift adapted to people with reduced mobility, in a building in Brussels that must be accessible", "the landing has a turning area at least 1.50 m in diameter"),
 (274, "REF-01045", None, "corridor inside a building in Taiwan narrower than 150 cm: a turning space every 10 m, and at its end or within 350 cm of the end", "Corridors narrower than 150 cm shall have a turning space at least 150 cm in diameter every 10 metres and at the end of the corridor or within 350 cm of the end"),
 (292, "REF-01046", None, "lobbies, corridors and passages of a building in Wallonia that must be accessible; clear of any door swing; the text does not say that the figure is a diameter", "Lobbies, corridors and passages have a turning area of at least 1.5 metres, not counting any door swing."),
 (306, "REF-01046", None, "level resting place at each end of a slope, in a building in Wallonia that must be accessible; the text does not say that the figure is a diameter", "a horizontal resting landing with a manoeuvring area of 1.5 metres is obligatory"),
]
for i, root, echo, st, en in ROWS:
    r(f"rt{i}", "amend-extraction", "--extraction-id", i, "--field", "root_type", "--value", "committee_assertion", "--reason", ACT)
    if root: r(f"rr{i}", "amend-extraction", "--extraction-id", i, "--field", "root_ref_id", "--value", root, "--reason", ACT)
    if echo: r(f"ec{i}", "amend-extraction", "--extraction-id", i, "--field", "echo_of", "--value", echo, "--reason", "The guide prints the rule's clause and names it")
    r(f"mp{i}", "amend-extraction", "--extraction-id", i, "--field", "measurement_paradigm", "--value", "stated_unmeasured", "--reason", ACT)
    r(f"dc{i}", "amend-extraction", "--extraction-id", i, "--field", "device_class", "--value", "not_device_scoped", "--reason", ACT)
    if st: r(f"st{i}", "correct-cell", "--table", X, "--row", i, "--set", "setting=" + st, "--reason", "The clause was read again with its opening and its exceptions")
    r(f"en{i}", "record-translation", "--source-table", X, "--source-column", "claim_text", "--source-row-id", i, "--target-language", "EN", "--stage", "judgment", "--text", en, "--translator-kind", "model", "--translator-name", WHO)
r.end()
