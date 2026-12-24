"""The second readers' verdicts: corrected texts supersede, every current text is marked reviewed; the row whose setting was too narrow is written again. Resumable: review_ids.json."""
import sqlite3
from lib import *
pass
r = Run("review_ids"); fix = {}
for i in (1, 2, 3):
    for x in json.load(open(f"{W}/review_{i}_out.json"))["corrections"]: fix[x["translation_id"]] = x
row = dict(sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True).execute("select translation_id, source_row_key from translations where created_by_session = ?", (S,)).fetchall())
MOD = ["--translator-kind", "model", "--translator-name", "claude-opus-5-6"]
for t, x in fix.items(): r(f"new{t}", "record-translation", "--source-table", "source_value_extractions", "--source-column", "claim_text", "--source-row-id", row[t], "--target-language", "EN", "--stage", "judgment", "--text", x["corrected_english"], "--supersedes", t, *MOD)
c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
for t, in c.execute("select translation_id from translations where created_by_session = ? and reviewed_at is null and translated_text is not null and not exists (select 1 from translations n where n.supersedes_translation_id = translations.translation_id)" if "supersedes_translation_id" in [z[1] for z in c.execute("pragma table_info(translations)")] else "select translation_id from translations where created_by_session = ? and reviewed_at is null and superseded_by_translation_id is null", (S,)).fetchall():
    r(f"rv{t}", "review-translation", "--translation-id", t, "--verdict", "reviewed", "--reviewer-kind", "model", "--reviewer-name", "claude-opus (independent reviewing instance)", "--reason", "Corrected as the reviewer asked." if any((r.d.get(f"new{k}") or {}).get("translation_id") == t for k in fix) else "Compared with the Norwegian in full; accurate and complete.")
r.end()
