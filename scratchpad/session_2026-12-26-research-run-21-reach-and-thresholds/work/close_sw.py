"""Closes the software rows this run opened for a refusal that was right. Resumable: close_ids.json."""
from lib import *
r = Run("close_ids")
for g, w in {"GAP-1099": "The source holds several files, and the tool rightly asks which; none was the full text.", "GAP-1100": "A search for the text of a source is no mining; it was logged under a topic, as incidental.", "GAP-1101": "The list was fetched for no source, so it cannot stand behind a mining search; it was logged under a topic.",
 "GAP-1102": "Two leads carried the DOI, so stopping was right. That the DOI of one is wrong is GAP-1120.", "GAP-1103": "The verb says plainly that a reason belongs to another state. That a retired lead can say no reason is GAP-1117.", "GAP-1104": "The gaps named were read; the new one is another matter and was filed with --distinct-from.", "GAP-1105": "The gaps named were read; the new one is another matter and was filed with --distinct-from.",
 "GAP-1106": "The work is held as REF-00986; there was nothing to stage.", "GAP-1119": "No fault: the author's command cut the output short with head, which closed the pipe."}.items():
    r(g, "close-gap", "--gap-id", g, "--status", "CLOSED-INVALID", "--resolution-kind", "reason", "--resolution-ref", w)
r.end()
