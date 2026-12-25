"""Marks what the second readers found right as it stands, and nothing else: a figure is verified on the last report that read it, and only where that report says ok; its English is marked reviewed with it. Where a last reader still finds fault the row stays preliminary. Arguments: the parts, later ones win. Resumable: verify_ids.json."""
import sqlite3
from lib import *
from export import one
r = Run("verify_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
last = {}
for f in sys.argv[1:]:
    for x in json.load(open(f"{W}/{f}_out.json"))["rows"]: last[x["id"]] = (x["ok"], f)
for i, (ok, f) in sorted(last.items()):
    if ok is not True: continue
    row = c.execute("select parameter_id, extraction_status, retired_at from source_value_extractions where extraction_id=?", (i,)).fetchone()
    if row[2]: continue
    seen = {y["id"]: y for y in json.load(open(f"{W}/{f}.json"))}[i]
    if one(i) != seen: print("CHANGED SINCE READ", i, f); continue
    why = f"Read against the source by an instance that had not written it (scratchpad/{S}/work/{f}_out.json)."
    if row[0] and row[1] == "preliminary": r(f"v{i}", "amend-extraction", "--extraction-id", i, "--field", "extraction_status", "--value", "verified", "--reason", why)
    for t, in c.execute("select translation_id from translations where reviewed_at is null and superseded_by_translation_id is null and source_table='source_value_extractions' and source_column='claim_text' and source_row_key=?", (str(i),)).fetchall():
        r(f"rv{t}", "review-translation", "--translation-id", t, "--verdict", "reviewed", "--reviewer-kind", "model", "--reviewer-name", "claude-opus-5-6 (second reading instance)", "--reason", why)
print("faulty or unread", [i for i, (ok, f) in last.items() if ok is not True]); r.end()
