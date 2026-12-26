"""The six prior expectations as the harness's ledger holds them from before the searches, put into the rows by hand (no verb writes them)."""
import shlex
from lib import *
from hand import hand
import sqlite3
c = sqlite3.connect(os.environ["GUIDEBOOK_DB_PATH"]); P = {}
for l in open(f"{R}/scratchpad/{S}/commands.jsonl", encoding="utf8"):
    d = json.loads(l); x = d.get("command") or ""
    if "env.sh; P co" in x or "env.sh; P national_fw" in x:
        a = shlex.split(x.split("env.sh; ", 1)[1]); P[a[a.index("--query-text") + 1]] = (a[a.index("--prior-expectation") + 1], d["ts"])
for i, q in c.execute("select exec_id,query_text from search_executions where exec_id between 616 and 621").fetchall():
    hand("search-prior-no-verb", "search_executions", "exec_id", i, "prior_expectation", P[q][0], f"The prior as written before the search, at {P[q][1]} in this session's commands.jsonl; the logging script had stored the word None. For a tool: log-search is to refuse that word.")
