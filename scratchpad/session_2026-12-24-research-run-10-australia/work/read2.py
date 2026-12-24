"""The adjudicator's English texts and figure rows, read by a further instance (second_reader_report.json: no error): marked so. Resumable: read2_ids.json."""
from lib import *
import sqlite3
r = Run("read2_ids")
for t in range(2374, 2395): r(f"rv{t}", "review-translation", "--translation-id", t, "--verdict", "reviewed", "--reviewer-kind", "model", "--reviewer-name", "claude-opus-5-6 (second reading instance)", "--reason", "Compared with the Spanish in full by an instance that had not written it; exact and complete.")
for x, in sqlite3.connect(os.environ["GUIDEBOOK_DB_PATH"]).execute("select extraction_id from source_value_extractions where extraction_id >= 3039 and parameter_id is not null and retired_at is null and extraction_status<>'verified'").fetchall():
    r(f"v{x}", "amend-extraction", "--extraction-id", x, "--field", "extraction_status", "--value", "verified", "--reason", "Read against the source text by a second instance that had not written it; no error.")
r.end()
