"""Log one WebSearch that ran: l.py KEY SLUG STRATUM QUERY NOTE [extra log-search flags]. The prior is read from the ledger line that planned it, the result list from the harness's own saved file."""
import sys
sys.argv, A = sys.argv[:1], sys.argv[1:]
from lib import *
LANG, J = os.environ.get("LG", "EN"), os.environ.get("JU", "CAN")
os.chdir(R); r = Run("search_ids"); key, slug, st, q, note, *extra = A; prior = art = None
for line in open(f"scratchpad/{S}/commands.jsonl", encoding="utf8"):
    d = json.loads(line); c = d.get("command") or ""
    if "--dry-run" in c:
        m = re.search(r"--query-text '" + re.escape(q) + r"' --prior-expectation '([^']*)'", c)
        if m and not prior: prior = m.group(1)
    if d.get("tool") == "WebSearch" and d.get("query") == q: art = d.get("result_artefact") or art
n = len(json.load(open(art))["results"])
o = r(key, "log-search", "--language", LANG, "--jurisdiction", J, "--engine", "WebSearch", "--depth-method", "scoping", "--slug", slug, "--target-evidence-type", st, "--query-text", q, "--prior-expectation", prior, "--results-found", n, "--results-screened", n, "--result-artefact", art, "--findings-note", note, *extra)
if o: o["art"] = art; json.dump(r.d, open(r.p, "w"), ensure_ascii=False, indent=0)
print(key, n, art, o and o.get("exec_id")); r.end()
