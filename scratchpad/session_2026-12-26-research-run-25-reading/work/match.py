from lib import *
r = Run("scan_ids")
r("pmB", "add-population-match", "--ref-id", "REF-01249", "--target-population", "BLIND", "--study-population", "Nobody is said to have been asked: a chapter by two teachers of mobility in the handbook of the American council of blind people.", "--match-grade", "PARTIAL", "--mismatch-note", "It speaks to and for blind pedestrians and reports their disagreement on a spoken countdown; the tests it names, some with blind people, are not described.")
r("pmD", "add-population-match", "--ref-id", "REF-01249", "--target-population", "DEAFBLIND", "--study-population", "Nobody is said to have been asked: a chapter by two teachers of mobility in the handbook of the American council of blind people.", "--match-grade", "PROXY", "--mismatch-note", "People who neither see nor hear are not named; that a vibrating arrow reaches them is a judgment made here.")
r.end()
