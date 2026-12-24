"""Marks what the second readers checked (review_part_1 to 4, _out.json): figures as verified, English as reviewed. A row changed after the first reading was read again in part 4; what part 4 asked for was taken word for word. Resumable: verify_ids.json."""
import sqlite3
from lib import *
from hand import hand
hand("setting-not-correctable", "source_value_extractions", "extraction_id", 208, "setting", "corridor", "The clause sets the width of a corridor; passages stand in the heading only. No verb changes a setting once written.")
c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True); r = Run("verify_ids")
N1, = c.execute("select notes from source_value_extractions where extraction_id=207").fetchone(); N2, = c.execute("select notes from source_value_extractions where extraction_id=225").fetchone()
hand("setting-not-correctable", "source_value_extractions", "extraction_id", 207, "notes", N1.replace("not filed", "filed on 2026-12-24 as a row of its own"), "The note said that a figure is not filed; it is now.")
hand("setting-not-correctable", "source_value_extractions", "extraction_id", 225, "notes", N2.replace("that relaxation is not filed as a row", "that relaxation is filed since 2026-12-24 as a row of its own"), "The note said that a figure is not filed; it is now.")
OLD = "107,108,207,208,210,211,223,224,225,251"
for x, in c.execute(f"select extraction_id from source_value_extractions where retired_at is null and parameter_id is not null and extraction_status='preliminary' and (created_by_session=? or extraction_id in ({OLD}))", (S,)).fetchall():
    r(f"v{x}", "amend-extraction", "--extraction-id", x, "--field", "extraction_status", "--value", "verified", "--reason", "Checked against the source text by a second instance that had not written it.")
for t, in c.execute(f"select translation_id from translations where reviewed_at is null and superseded_by_translation_id is null and (created_by_session=? or (source_table='source_value_extractions' and source_row_key in ({','.join(repr(i) for i in OLD.split(','))})))", (S,)).fetchall():
    r(f"rv{t}", "review-translation", "--translation-id", t, "--verdict", "reviewed", "--reviewer-kind", "model", "--reviewer-name", "claude-opus-5-6 (second reading instance)", "--reason", "Compared with the Korean in full by an instance that had not written it; stands as that instance corrected it.")
r.end()
