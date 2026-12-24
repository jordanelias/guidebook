"""The problems the quality control met, one line each in issues.jsonl; run once."""
import json, subprocess, sys, os
W = os.path.dirname(os.path.abspath(__file__)); p = W + "/../issues.jsonl"; have = {json.loads(l)["issue_key"] for l in open(p)}
for k, t, m, c, h in (
 ("setting-takes-a-reformat-only", "scripts/db.py amend-extraction --field setting", "A setting already filled cannot be completed with a condition or exception that its clause states", "amend-extraction --field setting", "nothing: the settings were completed by hand"),
 ("loc-section-not-amendable", "scripts/db.py amend-extraction --field loc_section", "source_section can be corrected, but not the typed heading beside it (loc_section), so the two would disagree", "amend-extraction --field loc_section", "nothing: twelve cells corrected by hand"),
 ("mining-note-not-amendable", "scripts/db.py log-mining", "No verb corrects the notes of a mined reference list; log-mining only adds another entry", "log-mining", "nothing: one note corrected by hand"),
 ("quantity-kind-warrant-not-amendable", "scripts/db.py set-parameter-kind", "A parameter's kind is written once, so a right kind whose warrant (quote, clause, page) is wrong cannot be given the right one", "set-parameter-kind --parameter-id 103", "nothing: the warrants of parameters 103 and 107 corrected by hand")):
    if k not in have: subprocess.run([sys.executable, W + "/issue.py", k, t, m, c, h], check=True)
