"""After the last look (qc_last_out.json): the order named for one row. Writes the readers' inputs verify.py compares with. Resumable: last_ids.json."""
from export import *
r = Run("last_ids")
json.dump(json.load(open(W + "/qc_rows.json")), open(W + "/qc_last.json", "w"), ensure_ascii=False, indent=0)
json.dump([one(5029), one(5057)], open(W + "/qc_read.json", "w"), ensure_ascii=False, indent=0)
r("e5053", "amend-extraction", "--extraction-id", 5053, "--field", "echo_of", "--value", "Arrêté du 15 janvier 2007", "--reason", "Last reader (qc_last_out.json): the order bans 'pas-d'âne' too (Art. 1, 5°), there slopes broken by successive ledges; the sheet names the order as its first reference but not this clause, so the link is inferred from the shared word.")
r.end()
