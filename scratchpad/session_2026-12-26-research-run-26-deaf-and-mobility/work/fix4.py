"""The reader's last fault (which lift article 7 paragraph 1 means) put right in every row that has it. Resumable: fix4_ids.json."""
from lib import *
import sqlite3
r = Run("fix4_ids"); T = "source_value_extractions"
NEW = "the lift that serves the storeys with rooms used by many people, with toilets, parking and other places for wheelchair users, and with an exit straight to the ground"
for i, s in sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True).execute("select extraction_id, setting from source_value_extractions where ref_id='REF-00991' and retired_at is null and setting like '%the lift that serves the storeys with%'").fetchall():
    n = re.sub(r"the lift that serves the storeys with (toilets, parking and other )?places for wheelchair users", NEW, s)
    if "article 8" not in n: n = n.replace("; the higher standard in Japan", "; not the lifts of special construction or use in article 8; the higher standard in Japan", 1)
    if n != s: r(f"s{i}", "correct-cell", "--table", T, "--row", i, "--set", "setting=" + n, "--reason", "last_2_out.json, the second reader: the paragraph names three kinds of storey and leaves out the lifts of article 8; the same words stood in this row")
r.end(); print(sorted(int(k[1:]) for k in r.d))
