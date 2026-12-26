"""The second reader's corrections (read_A_out.json) and the two statements it found missing. Resumable: c5_ids.json."""
import sqlite3
from lib import *
r = Run("c5_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True); X = "source_value_extractions"
OUT = "Second reader (scratchpad/session_2026-12-26-value-session-3/work/read_A_out.json): "
def flag(k): return "--needs" if "-" in k else "--icf" if k[0].islower() else "--identity"
def link(e, k): return c.execute("select link_id,basis_text,basis_reason from v_live_lens_links where extraction_id=? and coalesce(identity_code,icf_code,needs_code)=?", (e, k)).fetchone()
def ctx(e, k, words, why, ref): r(f"n{e}{k}", "add-lens-link", "--extraction-id", e, flag(k), k, "--basis", "context", "--basis-text", words, "--basis-reason", why, "--connection-ref", ref)
l = link(947, "A-EFFORT")
if l: r("x947", "retire-lens-link", "--link-id", l[0], "--reason", OUT + "the passage is about safety, not effort")
ctx(947, "A-REACH", "Schieben sicherer als Ziehen", "A helper who pushes from below can hold a wheelchair that would otherwise run away on the slope", "REF-01161")
for k in ("BLIND", "b210", "A-NOSIGHT"): ctx(5396, k, "gentle gradient", "The handbook is on building for people who see little or nothing, and this is its advice on their way to a building", "REF-01139")
for k in ("BLIND", "b114", "A-NOSIGHT"):
    l = link(7389, k)
    if l and "x7389" + k not in r.d:
        r("x7389" + k, "retire-lens-link", "--link-id", l[0], "--reason", OUT + "the source named says nothing of a slope to the side; this source itself joins them")
        r("m7389" + k, "add-lens-link", "--extraction-id", 7389, flag(k), k, "--basis", "context", "--basis-text", l[1], "--basis-reason", l[2], "--connection-ref", "REF-01237")
def more(e, tail):
    s = c.execute(f"select setting from {X} where extraction_id=?", (e,)).fetchone()[0]
    if tail not in s: r(f"s{e}", "correct-cell", "--table", X, "--row", e, "--set", "setting=" + s + "; " + tail, "--reason", OUT + "the setting left this out")
for e in (2599, 2600): more(e, "not needed to reach the handle where the door has an automatic opener")
more(1872, "going through towards the side to which the door opens")
N = {k: v["extraction_id"] for k, v in json.load(open(W + "/c2_ids.json")).items() if k in ("speed", "slide", "room")}
more(N["room"], "closing the door after going through towards the side to which it opens")
for e, ks in ((N["slide"], ("d465",)), (N["room"], ("d465", "A-REACH"))):
    for k in ks: r(f"n{e}{k}", "add-lens-link", "--extraction-id", e, flag(k), k, "--basis", "named_in_text", "--basis-text", "rullator" if e == N["room"] else "bremsene") if e == N["room"] else r(f"n{e}{k}", "add-lens-link", "--extraction-id", e, flag(k), k, "--basis", "heading", "--basis-text", "rullator")
r("rspeed", "retire-extraction", "--extraction-id", N["speed"], "--reason", OUT + "the sentence is also about helpers who push a wheelchair; written again with both devices and both sentences")
T = c.execute("select source_section from source_value_extractions where extraction_id=1862").fetchone()[0].split("; 3.1.2")[0]
def row(k, p, val, txt, setting, sec, en, codes, words, dev):
    x = r(k, "add-extraction", "--ref-id", "REF-01161", "--parameter-id", p, "--claim-type", "qualitative", "--claimed-value", val, "--claim-text", txt, "--jurisdiction", "NOR", "--setting", setting, "--extraction-method", "full-read", "--figure-role", "finding", "--root-type", "measurement_primary", "--root-ref-id", "REF-01161", "--measurement-paradigm", "instrumented_physical_measurement", "--device-class", dev, "--source-section", T + "; " + sec, *sum(([flag(q), q] for q in codes), []), "--lens-basis", "named_in_text", "--lens-basis-text", words, "--relation", "none")
    if x: r(k + ".en", "record-translation", "--source-table", X, "--source-column", "claim_text", "--source-row-id", x["extraction_id"], "--target-language", "EN", "--stage", "judgment", "--text", en, "--translator-kind", "model", "--translator-name", "Claude, author instance of value session 3")
RAMP = "ramp 12 m long outdoors in Norway, set at five slopes from 1:20 to 1:8.57; mean speed after 60 metres, of those who finished only; the authors warn against reading much into the means, because those who did not finish are left out; "
S1 = "3.1.2 Testresultat, printed p. 24 (PDF p. 25)"
row("sp1", 3, "endringen i stigningsforholdet ingen stor betydning for kjørehastigheten", "Vi ser at for rullatorbrukerne og ledsagerne har \nendringen i stigningsforholdet ingen stor betydning for kjørehastigheten.", RAMP + "nine people with a rollator, elderly and with considerable impairments, and helpers pushing a wheelchair; people who push their own wheelchair went slower the steeper it was", S1, "We see that for the rollator users and the attendants the change in slope is of no great importance for the speed of travel.", ("MOB", "d450", "d465"), "rullator", "mixed")
row("sp2", 3, "synker \nkjørehastigheten med økende stigningsforhold", "For brukere av manuell aktiv- og allroundrullestoler, synker \nkjørehastigheten med økende stigningsforhold.", RAMP + "people who push their own wheelchair; with a rollator, or with a helper pushing, the slope made little difference", S1, "For users of manual active and all-round wheelchairs the speed of travel falls as the slope increases.", ("MOB", "d465", "A-EFFORT"), "rullestoler", "manual_self_propelled")
B = open(f"{R}/retrieval-log/session_2026-12-24-research-run-7-topics-no/a3da4a3d308e380c-full-text.txt", encoding="utf8").read()
i = B.index("Selv ved en avstand"); q = B[i:B.index("rygges", i + 220) + 7]; print(repr(q))
if r.d.get("back") is None: row("back", 30, "Dess bedre \nplass man har, jo mindre distanse må rygges", q, "a door without a closer in the middle of a straight corridor, 78 cm clear; people with a rollator or in a wheelchair, going through towards the side to which the door opens; even with 50 cm between door and wall they must back away to get it open, and the more room there is, the less they must back", "4 Diskusjon, printed p. 67 (PDF p. 68)", "Even with a distance of 50 cm between door and wall, both rollator users and wheelchair users have to back up to free room for the door, so that one can get it open when going against the way it opens. The more room one has, the shorter the distance one must back up.", ("MOB", "d450", "d465", "A-REACH"), "rullator", "mixed")
r.end()
