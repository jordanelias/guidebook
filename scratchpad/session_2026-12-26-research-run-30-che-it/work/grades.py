"""Who stands behind the two Swiss sources, by the groups their rows are linked to. Resumable: grade_ids.json."""
from lib import *
r = Run("grade_ids")
SP = "The 44 disabled people elected to the session of 2026, who decided on its content; the two authors of this petition are a woman with a physical disability and a deaf woman."
for g, m, n in (("DEAF", "EXACT", "One of the two authors is a deaf woman and other members are deaf or hard of hearing, by the organiser's list."),
 ("MOB", "EXACT", "One of the two authors stands under physical disabilities in the organiser's list, as do many members. Who of them uses a wheelchair is not told."),
 ("BLIND", "PARTIAL", "The organiser's list has members under visual disabilities; neither author is said to be blind, and what blind members said of this text is not told."),
 ("DEAFBLIND", "PARTIAL", "Asked for by name in the petition; whether a deafblind person was a member is not told on the pages read."),
 ("ID", "PARTIAL", "Asked for under cognitive disabilities; what members with an intellectual disability said of this text is not told."),
 ("MH", "PARTIAL", "Asked for under psychic disabilities; what members of this group said of this text is not told."),
 ("NDV", "PARTIAL", "Asked for under neurodivergence; what members of this group said of this text is not told.")):
    r("P" + g, "add-population-match", "--ref-id", "REF-01260", "--target-population", g, "--study-population", SP, "--match-grade", m, "--mismatch-note", n)
r("NMOB", "add-population-match", "--ref-id", "REF-01261", "--target-population", "MOB", "--study-population", "Nobody is said to have been asked or tested: a summary of the Swiss rules by an association for the rights of disabled people.", "--match-grade", "PROXY", "--mismatch-note", "The slides name people who use a wheelchair, walk with difficulty, see little, are blind, hard of hearing or deaf as those considered; the measures concern wheelchairs above all.")
r.end()
