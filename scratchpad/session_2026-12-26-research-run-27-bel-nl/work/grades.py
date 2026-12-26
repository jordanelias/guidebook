"""Who stands behind the two new sources. Resumable: grade_ids.json."""
from lib import *
r = Run("grade_ids")
r("H", "add-population-match", "--ref-id", "REF-01252", "--target-population", "MOB", "--study-population", "Four wheelchair users, two in manual and two in powered wheelchairs, named as the document's group of users", "--sample-size", 4, "--match-grade", "PARTIAL", "--mismatch-note", "The document names them and does not say what they did or said. It was written by two staff of an accessibility association; no test is reported.")
r("C", "add-population-match", "--ref-id", "REF-01253", "--target-population", "MOB", "--study-population", "Nobody is said to have been asked: advice of the Flemish agency for accessibility on toilet rooms with a bench and hoist.", "--match-grade", "PROXY", "--mismatch-note", "Written for people who are helped at the toilet; it names no user who was asked and no test.")
r.end()
