"""The problems the quality control met, one line each in issues.jsonl; run once."""
import json, subprocess, sys, os
W = os.path.dirname(os.path.abspath(__file__)); p = W + "/../issues.jsonl"; have = {json.loads(l)["issue_key"] for l in open(p)} if os.path.exists(p) else set()
for k, t, m, c, h in (
 ("source-section-not-amendable", "scripts/db.py amend-extraction", "No verb corrects the place (section, page) that an extraction names, short of retiring the row and writing it again", "amend-extraction --field source_section", "nothing: 17 cells corrected by hand"),
 ("term-locator-not-amendable", "scripts/db.py observe-term", "No verb corrects the place at which a phrase was observed", "observe-term (a new sighting only)", "nothing: one cell corrected by hand"),
 ("root-basis-not-amendable", "scripts/db.py amend-extraction", "root_classification_basis is set only when a figure is written, so the ground of a judgement on roots cannot be added to a stored row", "amend-extraction --field root_classification_basis", "nothing: three cells written by hand"),
 ("echo-of-not-amendable", "scripts/db.py amend-extraction --field echo_of", "echo_of is set only when a figure is written, so the work that a stored row repeats cannot be named or cleared afterwards", "amend-extraction --field echo_of", "nothing: four cells corrected by hand"),
 ("root-ref-cannot-be-emptied", "scripts/db.py amend-extraction --field root_ref_id", "amend-extraction refuses an empty value, so a row whose root proves to be a rule that has rows of its own keeps the wrong root", "amend-extraction --field root_ref_id --value ''", "nothing: one cell emptied by hand"),
 ("setting-takes-a-reformat-only", "scripts/db.py amend-extraction --field setting", "A setting already filled cannot be corrected or completed", "amend-extraction --field setting", "nothing: eight settings corrected by hand"),
 ("scan-note-not-amendable", "scripts/db.py record-scan", "No verb amends the notes of a recorded reading", "record-scan (a second reading only)", "nothing: two notes corrected by hand (three changes)"),
 ("candidate-note-not-amendable", "scripts/db.py resolve-candidate", "No verb corrects the note of a staged candidate that has not been read", "resolve-candidate (for candidates that were read)", "nothing: ten notes corrected by hand (eleven changes)"),
 ("alias-of-rejudged-observation", "scripts/db.py adjudicate-term", "When an observation is judged again, its form stays under the first term and no verb moves it", "adjudicate-term --observation-id 682", "nothing: one form moved by hand")):
    if k not in have: subprocess.run([sys.executable, W + "/issue.py", k, t, m, c, h], check=True)
