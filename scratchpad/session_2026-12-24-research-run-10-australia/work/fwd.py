"""The one mining search: what cites REF-01179 (planned and fetched before; see commands.jsonl)."""
from lib import *
r = Run("search_ids"); A = f"retrieval-log/{S}/e410883d9063cff4.json"
o = r("fwd", "log-search", "--language", "EN", "--engine", "openalex", "--depth-method", "scoping", "--origin", "incidental", "--mining-direction", "forward", "--mined-ref-id", "REF-01179", "--query-text", "https://api.openalex.org/works?filter=cites:W4400838529&per-page=50", "--prior-expectation", "About twenty later papers cite the study; some may measure toilets for wheelchair users, most will cite it in passing.", "--results-found", 21, "--results-screened", 21, "--result-artefact", A, "--findings-note", "Twenty-one works; four taken as candidates by their titles.")
if o: o["art"] = A; json.dump(r.d, open(r.p, "w"), ensure_ascii=False, indent=0)
r.end()
