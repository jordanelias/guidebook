"""The Danish figures that had only been skimmed, checked against the full text. Resumable: old_ids.json."""
from lib import *
r = Run("old_ids"); WHY = "Checked against the whole text of the file on 2026-12-26 (REF-01041, paragraphs 49 and 56)"
SET = {243: "ramp steeper than 1:25 on the way on the site from the road to entrances, places to stay and parking; Denmark; buildings other than summer houses and detached one-family homes; length of ramp between landings",
       244: "ramp in a shared way in or outside a building that leads to two or more homes, offices or other units, where it bridges more than 0.60 m; Denmark; buildings other than summer houses and detached one-family homes"}
for i in SET:
    r(f"m{i}", "amend-extraction", "--extraction-id", i, "--field", "extraction_method", "--value", "full-read", "--reason", WHY)
    r(f"s{i}", "amend-extraction", "--extraction-id", i, "--field", "setting", "--value", SET[i], "--reason", WHY)
r.end()
for i, q in ((243, "Ramper med en hældning på mere end 1:25"), (244, "Ramper, der udligner højdeforskelle")):
    for f, v in (("--icf", "d465"), ("--needs", "A-EFFORT")): r(f"l{i}{v}", "add-lens-link", "--extraction-id", i, f, v, "--basis", "context", "--basis-text", q, "--basis-reason", "A long or high ramp without a place to rest tires a person who uses a wheelchair")
r.end()
WHY2 = "Checked against the whole text of the file on 2026-12-26 (REF-01041, paragraphs 48, 49 and 56)"
S2 = {335: "ramp on the way on the site from the road to entrances, places to stay and parking; Denmark; buildings other than summer houses and detached one-family homes",
      336: "ramp in a shared way in or outside a building that leads to two or more homes, offices or other units; Denmark; buildings other than summer houses and detached one-family homes"}
E2 = {335: "Ramps may have a gradient of at most 1:20 (5 cm per m).", 336: "Ramps may not be made with a gradient greater than 1:20 (5 cm per m)."}
for i in S2:
    r(f"s{i}", "correct-cell", "--table", "source_value_extractions", "--row", i, "--set", "setting=" + S2[i], "--reason", WHY2)
    for f, v in (("root_type", "committee_assertion"), ("root_ref_id", "REF-01041"), ("measurement_paradigm", "stated_unmeasured"), ("device_class", "not_device_scoped")): r(f"{f}{i}", "amend-extraction", "--extraction-id", i, "--field", f, "--value", v, "--reason", WHY2)
    r(f"t{i}", "record-translation", "--source-table", "source_value_extractions", "--source-column", "claim_text", "--source-row-id", i, "--target-language", "EN", "--stage", "judgment", "--text", E2[i], "--translator-kind", "model", "--translator-name", "Claude, author instance of run 30")
r.end()
