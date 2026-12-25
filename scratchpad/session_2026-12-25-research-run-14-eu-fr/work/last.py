"""After the last look (qc_last_out.json): one row withdrawn and written anew under a term of its own, one setting completed. Resumable: last_ids.json."""
from lib import *
r = Run("last_ids"); g = json.load(open(W + "/row_ids.json"))
r("out", "retire-extraction", "--extraction-id", 4697, "--reason", f"Last reader: about coming close to a display, not about its height. Written anew as {g['e.prox']['extraction_id']}.")
r("s33", "correct-cell", "--table", "source_value_extractions", "--row", 33, "--set", "setting=home environment (domiciliary equipment prescription); 'this gradient' is the one recommended just before it: 1:8 for a rise under 190 mm, 1:14 above", "--reason", "Last reader: the row did not say which gradient is meant.")
r.end()
