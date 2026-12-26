"""The readings that the rows rest on: catalogue readings, whole, with the clauses. Resumable: scan_ids.json."""
import hashlib
from lib import *
r = Run("scan_ids"); D = f"{R}/retrieval-log/{S}/"; sp = lambda s: re.sub(r"\s+", " ", re.sub("[\u200b\u2060]", "", s)).strip()
NOTE = {"REF-00990": ("a4390f9b6c346623", r"(?m)^第([一二三四五六七八九十]+)条()$", "Read whole on 2026-12-26 in the text that the Japanese law service served on 2026-11-20, amended up to the order in force from 1 June 2025. Binding for new, extended or converted buildings of the listed kinds from 2000 square metres; local rules may go lower. Not recorded: which kinds of building, station and park are covered, who decides, floor area bonuses, reports, and the rules on coming into force. What the minister lays down in notices (cubicles, wheelchair places, lifts) is named by the order and not held."),
 "REF-01248": ("7891640d331a0196", r"(?m)^(?:§ )?(R?\d+(?:\.\d+)+|R\d+)\.? ([A-Z].*)$", "Read whole on 2026-12-26 on the board's page; the figures are drawings and were not opened, the page itself calls them informational. A guideline: binding only where another federal body has adopted it as a standard, which was not checked; filed at tier 5 for that reason. Everything recorded holds for what is new or altered; altered places need to comply only as far as is possible. Not recorded: definitions beyond those used, waivers, and the measures named in the gap filed with this reading. The reasons in the Federal Register of 8 August 2023 were not read."),
 "REF-01249": ("f895053c75843247", None, "Read whole on 2026-12-26: a chapter of the handbook, without date, written before 2012. Not recorded: the advice to pedestrians on how to use the signals. The web page's menus are in the saved text and hold nothing. It speaks of recommended standards without naming them at each point.")}
HEADS = ["Accessible Pedestrian Signals (APS)", "New kinds of APS", "Pushbutton locator tones.", "Tactile arrows.", "Audible walk indications.", "Vibrotactile walk indications.", "Automatic volume adjustment.", "Audible Beaconing", "Location is Important!", "Using APS effectively", "Accessible Countdown Sidebar", "Bibliography:"]
for ref, (f, pat, note) in NOTE.items():
    b = open(D + f + "-full-text.txt", "rb").read(); raw = b.decode(); m = list(re.finditer(pat or r"(?m)^(" + "|".join(map(re.escape, HEADS)) + r")()$", raw)); cl = []
    for x, y in zip(m, m[1:] + [None]):
        t = sp(raw[x.start():y.start() if y else len(raw)]); loc = f"第{x[1]}条" if ref == "REF-00990" else x[1]
        if ref == "REF-01249" and x[1] == "Bibliography:": continue
        if ref == "REF-00990" and "附 則" in sp(raw[:x.start()]).replace("附　則", "附 則"): break
        if cl and cl[-1]["loc_section"] == loc: cl[-1]["clause_text"] = sp(cl[-1]["clause_text"] + " " + t); continue
        cl = [c for c in cl if c["loc_section"] != loc]
        cl.append(dict(locator_scheme="section", loc_section=loc, clause_text=t))
    json.dump(cl, open(f"{W}/clauses_{ref}.json", "w"), ensure_ascii=False, indent=0); print(ref, len(cl))
    r(ref, "record-scan", "--ref-id", ref, "--mode", "catalogue", "--text-scope", "full", "--file-sha256", hashlib.sha256(b).hexdigest(), "--method", "full-read", "--open-pass-done", "--clauses", f"{W}/clauses_{ref}.json", "--notes", note)
r.end()
