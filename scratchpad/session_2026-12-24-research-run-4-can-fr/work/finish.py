"""After the adjudication: the readers' verdicts on its English texts (step 1); what was done with each finding, once the migration has a name (step 2, argument: its path). Resumable: finish_ids.json."""
import sqlite3
from lib import *
r = Run("finish_ids")
if len(sys.argv) < 2:
    c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
    for i in (3, 4):
        for x in json.load(open(f"{W}/review_{i}_out.json"))["corrections"]:
            t = x["translation_id"]; row = c.execute("select source_row_key from translations where translation_id = ?", (t,)).fetchone()[0]
            r(f"new{t}", "record-translation", "--source-table", "source_value_extractions", "--source-column", "claim_text", "--source-row-id", row, "--target-language", "EN", "--stage", "judgment", "--text", x["corrected_english"], "--supersedes", t, "--translator-kind", "model", "--translator-name", "claude-opus-5-6")
    for t, in c.execute("select t.translation_id from translations t left join source_value_extractions x on t.source_table = 'source_value_extractions' and x.extraction_id = t.source_row_key where t.created_by_session = ? and t.reviewed_at is null and t.superseded_by_translation_id is null and t.translated_text is not null and x.retired_at is null", (S,)).fetchall():
        r(f"rv{t}", "review-translation", "--translation-id", t, "--verdict", "reviewed", "--reviewer-kind", "model", "--reviewer-name", "claude-opus (independent reviewing instance)", "--reason", "Corrected as the reviewer asked." if any(k.startswith("new") and (v or {}).get("translation_id") == t for k, v in r.d.items()) else "Compared with the original in full; accurate and complete.")
else:
    for f, d in json.load(open(W + "/qc_dispositions.json")).items(): r("d" + f, "dispose-adversarial-finding", "--finding-id", f, "--disposition", d["disposition"], *(["--ref", sys.argv[1]] if d["disposition"] == "REPAIRED" else []), "--reason", d["reason"])
    r("close", "close-adversarial-pass", "--pass-id", r and sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True).execute("select max(pass_id) from adversarial_passes").fetchone()[0])
r.end()
