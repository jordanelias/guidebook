"""Visual contrast (parameter 8) and ramp slope (parameter 3): the rows an answer rests on, mended by reading. Resumable: d3_ids.json."""
from lib import *
from shas import sha
r = Run("d3_ids")
def cell(k, i, reason, **kv): r(k, "correct-cell", "--table", "source_value_extractions", "--row", i, *[y for c, v in kv.items() for y in ("--set", f"{c}={v}")], "--reason", reason)
def am(k, i, f, v, why): r(k, "amend-extraction", "--extraction-id", i, "--field", f, "--value", v, "--reason", why)
# contrast: the handbook's own table (PDF p. 60) calls these the REQUIRED differences, writes each with 'at least', and speaks of a 'minimum' value
for i in (5431, 5433): am(f"cmp{i}", i, "comparator", ">=", "The handbook's own table of required differences (PDF p. 60) writes each as 'at least' and speaks of a minimum value; this one, asked for in a sentence, is such a requirement and was recorded as an exact figure")
# the French sheet reports the standard NF P 98-351: 'Critères généraux définis par la norme'
am("rt401", 401, "root_type", "committee_assertion", "The sheet lists it among the general criteria 'définis par la norme NFP 98-351': the figure is the standard's")
am("ec401", 401, "echo_of", "NF P 98-351", "The sheet lists it among the general criteria 'définis par la norme NFP 98-351'")
r("ro401", "amend-extraction", "--extraction-id", 401, "--field", "root_ref_id", "--clear", "--reason", "The figure is the standard's, which is not held here")
am("fr401", 401, "figure_role", "finding", "The sheet reports what the standard lays down and asks for nothing of its own here")
# ramp slope
r("s25", "record-scan", "--ref-id", "REF-01025", "--mode", "targeted", "--target-parameter-id", 3, "--text-scope", "full", "--file-sha256", sha("REF-01025", "488584f70967745f-text"), "--method", "pre-screen", "--notes", "All seven pages were searched for ramp and lutning, and each passage found was read.")
r("s29", "record-scan", "--ref-id", "REF-01029", "--mode", "targeted", "--target-parameter-id", 3, "--text-scope", "full", "--file-sha256", sha("REF-01029", "76d6a5953998c402-full-text"), "--method", "pre-screen", "--notes", "The whole text was searched for rampa and pendiente, and each passage found was read.")
am("u94", 94, "claimed_unit", "rise:run ratio", "The unit cell held a condition beside the unit; the condition stands in the setting")
cell("c94", 94, "The condition moved from the unit cell, and what the demand is", setting="ramp in or at a building under the Swedish building rules, as a disabled people's federation asked in its answer to a proposal of 2007; where 1:20 cannot be had it asks for a lifting device")
am("v101", 101, "claimed_value", "8", "The sign stood in the value cell and in the unit cell")
am("u101", 101, "claimed_unit", "%", "The unit cell held two conditions beside the unit; they stand in the setting and in a second row")
cell("c101", 101, "The conditions moved from the unit cell", setting="ramp of 3 to 10 m on a public street or square in Madrid; the method takes the figure from the Spanish order of 2010 on public spaces, since replaced")
am("t101", 101, "root_type", "committee_assertion", "The figure is that of the order it reproduces, a rule, which is not held here")
r("ro101", "amend-extraction", "--extraction-id", 101, "--field", "root_ref_id", "--clear", "--reason", "The figure is the order's, which is not held here")
r("n101b", "add-extraction", "--ref-id", "REF-01029", "--parameter-id", 3, "--claim-type", "numerical", "--claimed-value", 10, "--claimed-unit", "%", "--comparator", "<=", "--claim-text", "Rampas de menos de 3 m. pendiente máxima 10%.", "--setting", "ramp shorter than 3 m on a public street or square in Madrid; the method takes the figure from the Spanish order of 2010 on public spaces, since replaced", "--extraction-method", "full-read", "--figure-role", "claim", "--root-type", "committee_assertion", "--echo-of", "Orden VIV/561/2010, art. 14.1 b)", "--measurement-paradigm", "stated_unmeasured", "--device-class", "not_device_scoped", "--source-section", "Metodología p. 24, Pendientes longitudinales máximas", "--relation", "none", "--identity", "MOB", "--icf", "d465", "--needs", "A-REACH", "--lens-basis", "context", "--lens-basis-text", "Rampas", "--lens-basis-reason", "typically concerns wheelchair users, who take the ramp where others take steps", "--lens-connection-ref", "REF-01161")
if "n101b" in r.d: r("n101b.en", "record-translation", "--source-table", "source_value_extractions", "--source-column", "claim_text", "--source-row-id", r.d["n101b"]["extraction_id"], "--target-language", "EN", "--stage", "judgment", "--text", "Ramps of less than 3 m: maximum slope 10%.", "--translator-kind", "model", "--translator-name", "claude-opus-5-6")
r("h447", "relate-extraction", "--from", 447, "--relation", "insufficient", "--to-label", "En ramplutning på 1:12", "--to-kind", "unnamed", "--stated", "unnamed", "--quote", "En ramplutning på 1:12 är en säkerhetsrisk.")
cell("hh447", 447, "The passage calls the slope a safety risk; the relation to the slope it faults was added in the same step", harm_finding=1, setting="ramp of 1:12 in or at a building under the Swedish building rules of the time, in a manual wheelchair, as a disabled people's federation wrote in 2007")
for i, t in ((94, "rullstolen"), (447, "rullstolen")):
    for f, v in (("--identity", "MOB"), ("--icf", "d465"), ("--needs", "A-EFFORT")):
        if i == 447 and v == "MOB": continue
        r(f"k{i}{v}", "add-lens-link", "--extraction-id", i, f, v, "--basis", "named_in_text", "--basis-text", t)
for f, v in (("--identity", "MOB"), ("--icf", "d465"), ("--needs", "A-REACH")): r(f"k101{v}", "add-lens-link", "--extraction-id", 101, f, v, "--basis", "context", "--basis-text", "Rampas", "--basis-reason", "typically concerns wheelchair users, who take the ramp where others take steps", "--connection-ref", "REF-01161")
r.end()
