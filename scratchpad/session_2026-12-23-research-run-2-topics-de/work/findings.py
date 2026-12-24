"""What was done with each sustained finding of pass 23. Resumable: finding_ids.json."""
from lib import *
r = Run("finding_ids"); M = "scripts/migrations/data_20261224003914_2026-12-23-research-run-2-topics-de.sql"
PART = {
 482: "; three parts not taken up: ramp width stays under corridor width, as earlier sessions filed it (REF-01040's ramp widths stand there too); 'DB' is spelled out in the report's list of abbreviations (page 152) as passage width; the row on the entrance's brightness stands, since the term covers sufficient light as well as glare",
 490: "; two parts not taken up: lead 116 already quotes the name as the guide prints it, and extraction 627 says in its setting that it speaks of colour in texts and boards, not of building surfaces"}
for f in [*range(465, 483), 488, 489, 490]:
    if f == 468: continue
    r(str(f), "dispose-adversarial-finding", "--finding-id", f, "--disposition", "REPAIRED", "--ref", M, *(["--reason", "Repaired" + PART[f]] if f in PART else []))
r.end()
