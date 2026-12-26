"""Closes the software rows this run opened for a refusal that was right. Resumable: close_ids.json."""
from lib import *
r = Run("close_ids"); lock = "The guard is right: an answer must not change unseen. That it also locks figures the answer sets aside is GAP-1163."
for g, w in {"GAP-1151": "The author's rows file held a section sign inside a value and was cut wrongly by the author's script.", "GAP-1152": lock, "GAP-1153": lock, "GAP-1154": "A test of the verb with words no source holds; it rightly refused.", "GAP-1155": "A slip in a test: t2 is a tier and not a kind of evidence.", "GAP-1156": "A test that the word None is refused; it is.",
 "GAP-1157": "The source holds the same file twice; the tool rightly asks which.", "GAP-1158": "The gap named was read; the new one is another matter and was filed with --distinct-from.", "GAP-1159": "The gap named was read; the new one is another matter and was filed with --distinct-from.", "GAP-1160": "The gap named was read; the new one is another matter and was filed with --distinct-from.",
 "GAP-1161": "A condition needs a row to point to; the row was written.", "GAP-1162": "Dated lines must stay; the note was written again with them."}.items():
    r(g, "close-gap", "--gap-id", g, "--status", "CLOSED-INVALID", "--resolution-kind", "reason", "--resolution-ref", w)
r.end()
