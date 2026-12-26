"""Close: r4.py gap | r4.py dispose MIGRATION. Resumable: r4_ids.json."""
import sqlite3
from lib import *
r = Run("r4_ids")
if sys.argv[1] == "gap":
    r("gT", "add-gap", "--category", "EG", "--priority", "P2", "--parameter", 30, "--description", "Whether more than 500 mm beside a door serves people in wheelchairs better is not tested. The figure shown, 1000 mm, is a Swedish agency's preference. The Norwegian test went up to 500 mm; two of its people in powered wheelchairs had somewhat more trouble at 450 or 500 mm than at some smaller distances, and one of them could not open the door with 300 mm or less. Owed: a test above 500 mm.", "--distinct-from", "GAP-1150")
else:
    M = sys.argv[2]
    for f in (1220, 1221, 1222, 1223, 1224, 1225, 1226, 1227, 1229): r(f"d{f}", "dispose-adversarial-finding", "--finding-id", f, "--disposition", "REPAIRED", "--ref", M)
    for f, w in ((1228, "Accepted, not disputed: the sentence is the engine's and is registered as a fault of the software; the question beside the answer says first that the agency prefers the figure, and now why its mark is weaker"), (1230, "Disputed in part: the rule asks for a recorded source that connects the group to the measure, not for a separate one; a review of wheelchair users connects them to what it measured. The two links that name each other's source rest on different sentences of each")):
        r(f"d{f}", "dispose-adversarial-finding", "--finding-id", f, "--disposition", "PROVISIONAL-DISPUTED", "--reason", w)
    r("close", "close-adversarial-pass", "--pass-id", 60)
r.end()
