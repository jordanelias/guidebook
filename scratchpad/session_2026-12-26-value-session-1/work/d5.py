"""Contrast and ramp slope: the second reader's faults (read_D3_out.json). Resumable: d5_ids.json."""
from lib import *
r = Run("d5_ids"); why = f"Second reading: scratchpad/{S}/work/read_D3_out.json"
r("w401", "amend-extraction", "--extraction-id", 401, "--field", "source_section", "--value", "II.1 Critères généraux définis par la norme NFP 98-351, PDF p. 3", "--reason", why)
for i in (94, 447): r(f"w{i}", "amend-extraction", "--extraction-id", i, "--field", "source_section", "--value", "Yttrande, punkt 3:1222 (PDF p. 2)", "--reason", why)
r("c401", "correct-cell", "--table", "source_value_extractions", "--row", 401, "--set", "setting=Visual contrast of a tactile warning band (bande d'éveil de vigilance) against the surface it is laid on, defined as the difference in reflected light, in new condition per the fiche's II; summarising NF P 98-351; the metric is not named, so the percentage cannot be read as a difference in LRV points", "--reason", why)
r.end()
