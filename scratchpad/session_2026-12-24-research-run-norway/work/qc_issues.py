"""The problems the quality control met, one line each in issues.jsonl; run once."""
import json, subprocess, sys, os
W = os.path.dirname(os.path.abspath(__file__)); p = W + "/../issues.jsonl"; have = {json.loads(l)["issue_key"] for l in open(p)}
for k, t, m, c, h in (
 ("echo-of-not-amendable", "scripts/db.py amend-extraction --field echo_of", "echo_of is set only when a figure is written, so the document or author that a stored row repeats cannot be named afterwards", "amend-extraction --field echo_of", "nothing: set by hand in work/qc_apply.py"),
 ("root-ref-cannot-be-emptied", "scripts/db.py amend-extraction --field root_ref_id", "amend-extraction refuses an empty value, so a row whose root proves to be a document that is not held keeps the wrong root", "amend-extraction --field root_ref_id --value ''", "nothing: two cells emptied by hand"),
 ("edge-kind-not-amendable", "scripts/db.py relate-extraction", "No verb corrects the kind of the thing an edge points at", "relate-extraction (adds an edge, changes none)", "nothing: three edges corrected by hand"),
 ("edge-label-not-amendable", "scripts/db.py relate-extraction", "No verb corrects the label of an edge; --repoint only replaces it by a row", "relate-extraction --repoint", "nothing: nine labels corrected by hand"),
 ("alias-of-rejudged-observation", "scripts/db.py adjudicate-term", "When an observation is judged again, its form stays under the first term and no verb moves it", "adjudicate-term --observation-id 575", "nothing: one form moved by hand"),
 ("candidate-note-not-amendable", "scripts/db.py resolve-candidate", "No verb corrects a note or a locator status of a staged candidate: resolve-candidate appends a re-description for a candidate that has been read", "resolve-candidate (for candidates that were read)", "nothing: notes and one status corrected by hand"),
 ("lens-reason-not-amendable", "scripts/db.py add-lens-link", "No verb corrects the reason of a link; retiring and writing again would take two calls for each of the links", "retire-lens-link, add-lens-link", "nothing: the reasons corrected by hand"),
 ("scan-note-not-amendable", "scripts/db.py record-scan", "No verb amends the notes of a recorded reading", "record-scan (a second reading only)", "nothing: two notes corrected by hand")):
    if k not in have: subprocess.run([sys.executable, W + "/issue.py", k, t, m, c, h], check=True)
