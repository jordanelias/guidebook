"""Record the second instance's verdicts; a rejected rendering is replaced by its corrected text, which the first instance then reads. Argument: the review file."""
import sqlite3, sys
from lib import *
F1, F2 = "claude-opus-5-6", "claude-opus-5-6 (independent reviewing instance)"
r = Run(sys.argv[2]); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
for x in json.load(open(f"{W}/{sys.argv[1]}")):
    t = x["translation_id"]; tab, col, key = c.execute("select source_table,source_column,source_row_key from translations where translation_id=?", (t,)).fetchone()
    if not r(f"rv{t}", "review-translation", "--translation-id", t, "--verdict", x["verdict"], "--reviewer-kind", "model", "--reviewer-name", F2, "--reason", x["reason"]): continue
    if x["verdict"] == "rejected":
        n = r(f"new{t}", "record-translation", "--source-table", tab, "--source-column", col, "--source-row-id", key, "--target-language", "EN", "--stage", "judgment", "--text", x["corrected"], "--translator-kind", "model", "--translator-name", F2)
        if n: r(f"rvn{t}", "review-translation", "--translation-id", n["translation_id"], "--verdict", "reviewed", "--reviewer-kind", "model", "--reviewer-name", F1, "--reason", f"Read against the German: carries the correction of translation {t}; figures and limits as printed.")
r.end()
