"""The one fault of the second round. Resumable: fix2_ids.json."""
import sqlite3
from lib import *
r = Run("fix2_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
t = c.execute("select translation_id from translations where source_table='source_value_extractions' and source_column='claim_text' and source_row_key='11845' and superseded_by_translation_id is null").fetchone()[0]
r("t", "record-translation", "--source-table", "source_value_extractions", "--source-column", "claim_text", "--source-row-id", 11845, "--target-language", "EN", "--stage", "judgment", "--supersedes", t, "--text", "Very shiny ceilings, floors, walls and furniture in general cause reflections and produce glare. Matt surfaces are preferable to highly polished ones.", "--translator-kind", "model", "--translator-name", "Claude, second reader q1 of run 37")
r.end()
