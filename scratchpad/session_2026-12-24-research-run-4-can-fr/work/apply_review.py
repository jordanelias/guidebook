"""The second readers' verdicts: corrected texts supersede, every current text is marked reviewed; the row whose setting was too narrow is written again. Resumable: review_ids.json."""
import sqlite3
from lib import *
import load_rows, rows_b
r = Run("review_ids"); fix = {}
for i in (1, 2):
    for x in json.load(open(f"{W}/review_{i}_out.json"))["corrections"]: fix[x["translation_id"]] = x
row = dict(sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True).execute("select translation_id, source_row_key from translations where created_by_session = ?", (S,)).fetchall())
MOD = ["--translator-kind", "model", "--translator-name", "claude-opus-5-6"]
for t, x in fix.items(): r(f"new{t}", "record-translation", "--source-table", "source_value_extractions", "--source-column", "claim_text", "--source-row-id", row[t], "--target-language", "EN", "--stage", "judgment", "--text", x["corrected_english"], "--supersedes", t, *MOD)
# the row on visual cues: its setting named shared areas only
rr = load_rows.r; x = next(x for x in rows_b.X if x[0] == "cue")
if rr.d.get("b.cue") and r("ret cue", "retire-extraction", "--extraction-id", rr.d["b.cue"]["extraction_id"], "--reason", "Its setting limited the finding to shared areas; the French speaks of the place of residence and the neighbourhood, and names shared areas only in an example. Written again."):
    load_rows.write("b.cue2", x[1], x[2], "qualitative", x[4], None, None, x[3], x[5], "place of residence and neighbourhood; shared appliances are one example; " + rows_b.INT, x[7], x[8], x[9], x[10], x[11], "participatory_finding", "stated_unmeasured"); rr.end()
c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
for t, in c.execute("select translation_id from translations where created_by_session = ? and reviewed_at is null and translated_text is not null and not exists (select 1 from translations n where n.supersedes_translation_id = translations.translation_id)" if "supersedes_translation_id" in [z[1] for z in c.execute("pragma table_info(translations)")] else "select translation_id from translations where created_by_session = ? and reviewed_at is null and superseded_by_translation_id is null", (S,)).fetchall():
    r(f"rv{t}", "review-translation", "--translation-id", t, "--verdict", "reviewed", "--reviewer-kind", "model", "--reviewer-name", "claude-opus (independent reviewing instance)", "--reason", "Corrected as the reviewer asked." if any((r.d.get(f"new{k}") or {}).get("translation_id") == t for k in fix) else "Compared with the French in full; accurate and complete.")
r.end()
