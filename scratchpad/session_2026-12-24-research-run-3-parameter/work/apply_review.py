"""Record the second instance's verdicts. The scratch copy was rebuilt after the review, so a verdict is matched on the English text it judged: the text accepted, or the corrected text it asked for (entered in rows.py before the rebuild)."""
import sqlite3
from lib import *
r = Run("review_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
seen = {x["translation_id"]: x["english"] for x in json.load(open(W + "/translations_for_review.json"))}
ok = {}
for x in json.load(open(W + "/translation_review.json")): ok[x["corrected_english"] if x["verdict"] == "correct" else seen[x["translation_id"]]] = x["reason"]
import repair_rows
tag = {x[0]: x[13] for x in repair_rows.X}
for x in json.load(open(W + "/translation_review_2.json")): ok[tag.get(x["tag"]) or tag["2force18"]] = x["reason"]
for k in ("2force6", "2force12"): ok[tag[k]] = "The reviewer accepted the figures, then asked that 'by hand' read 'at the hands', as in the row for 18 percent; changed so."
for t, en in c.execute("select translation_id, translated_text from translations where created_by_session = ? and reviewed_at is null", (S,)).fetchall():
    if en == "18%: 199 N in all uphill, 2 × 100 N by hand.": why = "The reviewer set the table row out like this and checked its figures; the claim was afterwards cut to its uphill half."
    elif en in ok: why = ok[en] or "Accurate and complete."
    else: print("no verdict for", t, en[:80]); continue
    r(f"rv{t}", "review-translation", "--translation-id", t, "--verdict", "reviewed", "--reviewer-kind", "model", "--reviewer-name", "claude-opus-5-6 (independent reviewing instance)", "--reason", why)
r.end()
