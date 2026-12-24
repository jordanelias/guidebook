"""New English for the survey rows of Tables 9 and 15 (wording the critic questioned) and row 705. Resumable: retr_ids.json."""
from lib import *
import rows, sqlite3
r = Run("retr_ids"); ids = json.load(open(W + "/row_ids.json"))
cur = dict(sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True).execute("select source_row_key, translation_id from translations where source_table='source_value_extractions' and source_column='claim_text' and superseded_by_translation_id is null and status in ('reviewed','translated')"))
def rec(k, e, en): r(k, "record-translation", "--source-table", "source_value_extractions", "--source-column", "claim_text", "--source-row-id", e, "--target-language", "EN", "--stage", "judgment", "--text", en, "--translator-kind", "model", "--translator-name", "claude-opus-5-6", "--supersedes", cur[str(e)])
for t in rows.X:
    e = (ids.get(t[0]) or {}).get("extraction_id")
    if e and 811 <= e <= 842: rec(t[0], e, t[13])
rec("head", 705, "Clear height at least 220 cm; lower areas, which cannot be walked through, can be detected by touch or hearing.")
r.end()
