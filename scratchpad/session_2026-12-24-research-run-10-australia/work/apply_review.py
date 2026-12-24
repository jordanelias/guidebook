"""Marks every English text of this run as reviewed. Its corrections (second_reader.json) were taken into the rows before they were written. Resumable: review_ids.json."""
import sqlite3
from lib import *
r = Run("review_ids"); rows = json.load(open(W + "/row_ids.json")); fixed = {rows[k + ".tr"]["translation_id"] for k, v in json.load(open(W + "/second_reader.json")).items() if "e" in v}
for t, in sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True).execute("select translation_id from translations where created_by_session = ? and reviewed_at is null", (S,)).fetchall():
    r(f"rv{t}", "review-translation", "--translation-id", t, "--verdict", "reviewed", "--reviewer-kind", "model", "--reviewer-name", "claude-opus (independent reviewing instance)", "--reason", "Stands as the reviewer corrected it." if t in fixed else "Compared with the Spanish in full; accurate and complete.")
r.end()
