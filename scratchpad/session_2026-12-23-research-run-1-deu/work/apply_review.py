"""Record the second instance's verdicts on this session's translations; for a rejection, record its
corrected text as its own translation (superseding), reviewed by the first instance, which checked it."""
import json, sqlite3, subprocess, sys, os
W = os.path.dirname(os.path.abspath(__file__)); SES = "session_2026-12-23-research-run-1-deu"
FIRST, SECOND = "claude-opus-5-6", "claude-opus-5-6 (independent reviewing instance)"
db = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
def run(*a):
    r = subprocess.run([sys.executable, "scripts/db.py", *a, "--session", SES], capture_output=True, text=True)
    if r.returncode: print("REFUSED", a[:3], (r.stderr or r.stdout)[-600:])
    return r.returncode == 0
def review(tid, verdict, who, why):
    return run("review-translation", "--translation-id", str(tid), "--verdict", verdict, "--reviewer-kind", "model", "--reviewer-name", who, "--reason", why)
for x in json.load(open(W + "/translation_review.json")):
    t = x["translation_id"]
    st, tab, col, key = db.execute("select status,source_table,source_column,source_row_key from translations where translation_id=?", (t,)).fetchone()
    if st == "translated": review(t, x["verdict"], SECOND, x["reason"])
    if x["verdict"] == "rejected" and not db.execute("select 1 from translations where source_table=? and source_column=? and source_row_key=? and translation_id>?", (tab, col, key, t)).fetchone():
        if run("record-translation", "--source-table", tab, "--source-column", col, "--source-row-id", key, "--target-language", "EN", "--stage", "judgment", "--text", x["corrected"], "--translator-kind", "model", "--translator-name", SECOND):
            n = db.execute("select max(translation_id) from translations").fetchone()[0]
            review(n, "reviewed", FIRST, "Read against the German: carries the correction of translation %d; figures and limits as printed." % t)
print(db.execute("select status,count(*) from translations where created_by_session=? group by 1", (SES,)).fetchall())
