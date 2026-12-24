"""Run once, after the four second readers had read every row and every row changed for them (parts 1 to 4) and their corrections were taken word for word, except where a sentence crosses a page. Figures are marked verified, English as reviewed. It does not itself look at the readers' files. Statements about a provision stay preliminary: the tool cannot mark them. Resumable: verify_ids.json."""
import sqlite3
from lib import *
c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True); r = Run("verify_ids")
for x, in c.execute("select extraction_id from source_value_extractions where retired_at is null and parameter_id is not null and extraction_status='preliminary' and (created_by_session=? or ref_id='REF-00468')", (S,)).fetchall():
    r(f"v{x}", "amend-extraction", "--extraction-id", x, "--field", "extraction_status", "--value", "verified", "--reason", "Checked against the source text by a second instance that had not written it.")
for t, in c.execute("select translation_id from translations where reviewed_at is null and superseded_by_translation_id is null and source_table='source_value_extractions' and created_by_session=?", (S,)).fetchall():
    r(f"rv{t}", "review-translation", "--translation-id", t, "--verdict", "reviewed", "--reviewer-kind", "model", "--reviewer-name", "claude-opus-5-6 (second reading instance)", "--reason", "Compared with the German in full by an instance that had not written it; stands as that instance corrected it.")
r.end()
