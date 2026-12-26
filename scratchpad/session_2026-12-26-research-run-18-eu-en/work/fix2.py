"""The faults of the reading of corrected rows (again_1, again_2), applied row by row. Resumable: fix2_ids.json."""
from lib import *
r = Run("fix2_ids")
BW = "; for black-and-white presentations K ≥ 0.8 is to be aimed at"
for i, s in {5904: "toilet in which people move over from either side or with help; the space beside and before the bowl is then mirrored about the middle of the bowl, by the drawing",
 5812: "lettering and symbols that people need to find their way in a building open to the public and use it; they must also be freely accessible; contrast K by Michelson's formula, on a scale of 0 to 1; the lighter surface reflects at least 0.5" + BW,
 5927: "signs, pictograms, direction signs and signs of escape routes; contrast K by Michelson's formula, on a scale of 0 to 1; the lighter surface reflects at least 0.5" + BW}.items(): r(f"s{i}", "correct-cell", "--table", "source_value_extractions", "--row", i, "--set", "setting=" + s, "--reason", "Reading of corrected rows: the scope or an exception of the source was missing.")
def am(i, f, v, y): r(f"a{i}{f}", "amend-extraction", "--extraction-id", i, "--field", f, "--value", v, "--reason", y)
for i in (5888, 5908, 5911, 5919, 5923):
    am(i, "figure_role", "finding", "Reading of corrected rows: the sentence reports and asks for nothing."); am(i, "root_type", "untraced", "The passage reports; it names no source for it.")
    r(f"rr{i}", "amend-extraction", "--extraction-id", i, "--field", "root_ref_id", "--clear", "--reason", "The passage reports; it names no source for it.")
am(5846, "figure_role", "finding", "Reading of corrected rows: the item belongs to the list of research results.")
for i in (5924, 5925): am(i, "echo_of", "DIN 32975", "Reading of corrected rows: the section is headed as further requirements of the standard.")
for f, c in (("--identity", "BLIND"), ("--icf", "b210"), ("--needs", "A-NOSIGHT")): r(f"l5905{c}", "add-lens-link", "--extraction-id", 5905, f, c, "--basis", "context", "--basis-text", "clearly visible", "--basis-reason", "The passage goes on to partially sighted people, for whom visual information is difficult")
for i, a, b in ((405, 693, 694), (406, 695, 696)):
    for l in (a, b): r(f"rl{l}", "retire-lens-link", "--link-id", l, "--reason", "The passage itself names no group; the word stands elsewhere in the brochure.")
    for f, c in (("--identity", "BLIND"), ("--icf", "b210"), ("--needs", "A-NOSIGHT")): r(f"l{i}{c}", "add-lens-link", "--extraction-id", i, f, c, "--basis", "context", "--basis-text", "sehbehinderter Menschen", "--basis-reason", "The brochure is on contrast for people who see badly")
r.end()
