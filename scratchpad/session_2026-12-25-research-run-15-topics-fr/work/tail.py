"""The adjudicator's own search, logged after the fact, and two small measures named in a gap. Resumable: tail_ids.json."""
from lib import *
r = Run("tail_ids"); q = art = None
for l in open(f"{R}/scratchpad/{S}/commands.jsonl", encoding="utf8"):
    d = json.loads(l)
    if d.get("tool") == "WebSearch" and "débord par rapport" in (d.get("query") or ""): q, art = d["query"], d.get("result_artefact")
n = len(json.load(open(f"{R}/{art}"))["results"]); print(n, art)
r("sq", "log-search", "--language", "FR", "--jurisdiction", "FRA", "--engine", "WebSearch", "--depth-method", "scoping", "--slug", "stair-ramp-threshold-biomechanics-accessibility", "--query-text", q, "--prior-expectation", "Written after the search, so not a true expectation: the adjudicator looked for the text of the order of 15 January 2007 to see whether it asks for nosings that are non-slip and do not stand out.", "--results-found", n, "--results-screened", n, "--result-artefact", art, "--backfill", 1, "--origin", "incidental", "--findings-note", "Run by the adjudicator of run 15 to decide point 1 of the critic. A copy of the order as printed in 2007 and the ministry's summary of the amended order were opened; what they say of stairs is in GAP-1000. Nothing was admitted; the order is a lead (REF-01213).")
r("g992", "amend-gap", "--gap-id", "GAP-992", "--append-note", "Also in no row: the end of a bus shelter towards the coming bus is to be of glass down to the ground (3.4.1), so that people waiting see it; and a light rail stop has a direction field at both the front and the rear door (3.4.3).")
r("n992", "amend-gap", "--gap-id", "GAP-992", "--append-note", "The words 'so that people waiting see it' in the note above are the writer's own; the handbook gives no reason for the glass.")
for l in open(f"{R}/scratchpad/{S}/commands.jsonl", encoding="utf8"):
    d = json.loads(l)
    if d.get("tool") == "WebSearch" and "largeur minimale d'un escalier" in (d.get("query") or ""): q, art = d["query"], d.get("result_artefact")
n = len(json.load(open(f"{R}/{art}"))["results"]); print(n, art)
r("sq2", "log-search", "--language", "FR", "--jurisdiction", "FRA", "--engine", "WebSearch", "--depth-method", "scoping", "--slug", "stair-ramp-threshold-biomechanics-accessibility", "--query-text", q, "--prior-expectation", "Written after the search, so not a true expectation: the adjudicator looked a second time for a copy of the text of the order of 15 January 2007.", "--results-found", n, "--results-screened", n, "--result-artefact", art, "--backfill", 1, "--origin", "incidental", "--findings-note", "Second search of the adjudicator of run 15 for the text of the order; what the order says of stairs is in GAP-1000. Nothing was admitted.", *(["--absence-class", "query_shape_failure"] if not n else []))
r.end()
