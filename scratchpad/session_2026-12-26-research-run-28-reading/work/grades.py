"""Who stands behind the guide, by identity group its figures are linked to. Resumable: grade_ids.json."""
from lib import *
r = Run("grade_ids"); SP = "Nobody is said to have been tested or asked. Five of the 19 associations of a Belgian collective whose members represent the different kinds of disability wrote the guide from what they know."
W2 = {"MOB": "Written for them; the guide does not say that they were asked, and tested nobody.", "BLIND": "Written for them too; associations of blind people belong to the collective, but are not among the five named as authors.", "DEAF": "Written for them too; the guide does not say that they were asked.", "ID": "Written for them too; the guide does not say that they were asked."}
for g in sys.argv[1:]:
    r(g, "add-population-match", "--ref-id", "REF-01254", "--target-population", g, "--study-population", SP, "--match-grade", "PROXY", "--mismatch-note", W2.get(g, "Named or meant in a few places only; nobody of the group is said to have been asked."))
r.end()
