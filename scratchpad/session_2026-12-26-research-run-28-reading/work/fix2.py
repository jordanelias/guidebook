"""What working the answers out on a trial copy showed: the guide's contrast is no points of light reflectance, and three figures lacked their proper warrant. Resumable: fix2_ids.json."""
import sqlite3
from lib import *
r = Run("fix2_ids"); I = json.load(open(W + "/row_ids_I.json")); H = json.load(open(W + "/row_ids_H.json"))
c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
for t in ("v4", "v14"): r("gone" + t, "retire-extraction", "--extraction-id", I[t]["extraction_id"], "--reason", "The guide's 70 percent is read off its own table of colours and is no difference in points of light reflectance; as a number it was set against such points. Written again in words, as the other scales of contrast are held")
def swap(i, codes, basis, text, reason=None, ref=None):
    for l, a, b, n in c.execute("select link_id, identity_code, icf_code, needs_code from v_live_lens_links where extraction_id=? and basis='context'", (i,)).fetchall():
        v = a or b or n
        if v not in codes: continue
        r(f"rl{l}", "retire-lens-link", "--link-id", l, "--reason", "The passage or a study already held gives a better warrant; the link is written again with it")
        r(f"nl{l}", "add-lens-link", "--extraction-id", i, "--identity" if a else "--icf" if b else "--needs", v, "--basis", basis, "--basis-text", text, *(["--basis-reason", reason, "--connection-ref", ref] if reason else []))
swap(H["e20.1"]["extraction_id"], {"A-REACH"}, "named_in_text", "rolstoelgebruiker met een manuele rolstoel")
swap(H["d14"]["extraction_id"], {"MOB", "d465", "A-REACH"}, "named_in_text", "personen die een looprek gebruiken")
swap(H["e21"]["extraction_id"], {"MOB", "d465", "A-EFFORT"}, "context", "personen met een handicap", "A steeper slope costs more strength and tires", "REF-01161")
P = json.load(open(W + "/row_ids_P.json")) if os.path.exists(W + "/row_ids_P.json") else {}
for t in P:
    if "." not in t: swap(P[t]["extraction_id"], {"BLIND", "b210"}, "context", "slechtziende", "A person who sees little reads it only if it stands out", "REF-00530")
r.end()
