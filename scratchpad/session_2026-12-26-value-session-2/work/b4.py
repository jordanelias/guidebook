"""Right refusals closed in the register; the critic's findings disposed; the pass closed. b4.py close | b4.py dispose MIGRATION. Resumable: b4_ids.json."""
from lib import *
r = Run("b4_ids")
if sys.argv[1] == "close":
    for g, w in ((1240, "the output of a trial run on a throwaway copy was cut short"), (1241, "a trial on a throwaway copy; the marks of its sources differ and the owner's rule is built only for sources that are all verified"), (1242, "the source was not read to the end, so the row stays read once (GAP-1239)"), (1243, "the source was not read to the end, so the row stays read once (GAP-1239)"), (1244, "the label is not the source's own word; the call was corrected and succeeded")):
        r(f"c{g}", "close-gap", "--gap-id", f"GAP-{g}", "--status", "CLOSED-INVALID", "--resolution-kind", "reason", "--resolution-ref", "The refusal was right: " + w)
else:
    for f in (1110, 1111, 1112, 1113, 1114, 1115, 1116, 1119): r(f"d{f}", "dispose-adversarial-finding", "--finding-id", f, "--disposition", "REPAIRED", "--ref", sys.argv[2])
    for f, w in ((1117, "The outcome stands, the reason does not: the handbook's own most value is 1:20, the same as the answer, and the 1:25 is named in the question beside it. The reason stood in a brief and in no row"), (1118, "The answers and their questions are rightly keyed; the page script left the question out, and shows it now"), (1120, "The condition was read and found right; it stays read once because its source was not read to the end, which GAP-1239 holds as owed")):
        r(f"d{f}", "dispose-adversarial-finding", "--finding-id", f, "--disposition", "PROVISIONAL-DISPUTED", "--reason", "Accepted, not disputed; no cell was changed. " + w)
    r("close", "close-adversarial-pass", "--pass-id", 54)
r.end()
