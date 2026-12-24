"""The English of the 1m40 rows keeps the source's way of writing (1 m 40), so that it states the numbers of the original as every reader of them counts. Written through record-translation, nothing adapted. Resumable: metres_ids.json."""
import sqlite3
from lib import *
r = Run("metres_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True); out = []
for t in range(1580, 1592):
    k, e = c.execute("select source_row_key, translated_text from translations where translation_id=?", (t,)).fetchone()
    n = r(f"new{t}", "record-translation", "--source-table", "source_value_extractions", "--source-column", "claim_text", "--source-row-id", k, "--target-language", "EN", "--stage", "judgment", "--text", re.sub(r"(\d)\.(\d\d) m\b", r"\1 m \2", e), "--supersedes", t, "--translator-kind", "model", "--translator-name", "claude-opus-5-6")
    if n: out.append(dict(translation_id=n["translation_id"], french=c.execute("select claim_text from source_value_extractions where extraction_id=?", (k,)).fetchone()[0], english=re.sub(r"(\d)\.(\d\d) m\b", r"\1 m \2", e)))
json.dump(out, open(W + "/review_part_4.json", "w"), ensure_ascii=False, indent=0); r.end()
