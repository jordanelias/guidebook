"""Marks what the last reader checked (part 8) and the English that reader supplied. Statements about a provision stay preliminary: the tool cannot mark them. Resumable: verify2_ids.json."""
import sqlite3
from lib import *
c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True); r = Run("verify2_ids")
read = {x["id"] for x in json.load(open(W + "/review_part_8_out.json"))["rows"]}
for x, in c.execute("select extraction_id from source_value_extractions where retired_at is null and parameter_id is not null and extraction_status='preliminary' and (created_by_session=? or ref_id in ('REF-00139','REF-01192','REF-01193'))", (S,)).fetchall():
    if x not in read: print("not read, left preliminary:", x); continue
    r(f"v{x}", "amend-extraction", "--extraction-id", x, "--field", "extraction_status", "--value", "verified", "--reason", "Checked against the source text by a second instance that had not written it.")
for t, tab in c.execute("select translation_id, source_table from translations where reviewed_at is null and superseded_by_translation_id is null and translation_id<>2820 and created_by_session=?", (S,)).fetchall():
    r(f"rv{t}", "review-translation", "--translation-id", t, "--verdict", "reviewed", "--reviewer-kind", "model", "--reviewer-name", "claude-opus-5-6 (second reading instance)", "--reason", "Compared with the original in full by an instance that had not written it; stands as that instance corrected it.")
r.end()
