"""Who stands behind the two Belgian sources, by the groups their rows are linked to. Resumable: grade_ids.json."""
from lib import *
r = Run("grade_ids")
SV = "Nobody is said to have been tested. Associations of blind people and of disabled people took part in drawing the handbook up, with the region's transport bodies."
for g, n in (("MOB", "Written for people who use a wheelchair; the national association for housing disabled people took part. What it said is not told."), ("BLIND", "Written for them too; the Belgian confederation of blind and partially sighted people and Blindenzorg Licht en Liefde took part. What they said is not told."), ("DEAF", "One page is about them; no association of deaf people is named among those who took part."), ("DEAFBLIND", "Named in one sentence; no association of deafblind people took part.")):
    r("V" + g, "add-population-match", "--ref-id", "REF-01255", "--target-population", g, "--study-population", SV, "--match-grade", "PROXY", "--mismatch-note", n)
for g, n in (("ID", "Written for them and their families; nobody of the group is said to have been asked."), ("BRAIN", "Named once, in the introduction, as people who may be meant; nobody of the group is said to have been asked."), ("DEM", "Named once, in the introduction, as people with dementia at a young age who may be meant; nobody of the group is said to have been asked.")):
    r("I" + g, "add-population-match", "--ref-id", "REF-01256", "--target-population", g, "--study-population", "Nobody is said to have been asked: advice of the Flemish agency for accessibility to families and carers.", "--match-grade", "PROXY", "--mismatch-note", n)
r.end()
