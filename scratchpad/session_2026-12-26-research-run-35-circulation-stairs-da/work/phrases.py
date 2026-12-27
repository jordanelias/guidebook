"""Phrases of the two sources; each alias type judged on its own line. Resumable: term2_ids.json."""
from lib import *
import sqlite3
CTX = json.load(open(W + "/ctx.json")); r = Run("term2_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
P = dict(c.execute("select 'P'||parameter_id, term_id from base_parameters")); REF = dict(A="REF-01270", B="REF-01270", C="REF-01270", D="REF-01271", E="REF-01271")
L = [("A", "a5", "niveaufri adgang", "TERM-140", "BROADER", "Access without a change of level of any kind; the term is a way beside stairs."),
 ("A", "b3", "Alle mødesituationer", "P4", "-", "People meeting, by which the width is chosen; not the width."),
 ("A", "b6", "gangbane", "P4", "BROADER", "The walking zone itself; the term is its width."),
 ("A", "b7", "mødepladser", "P65", "BROADER", "The passing places themselves; the term is how far apart they lie."),
 ("A", "b9", "jævnt belægningsbånd", "P145", "BROADER", "The even band itself; the term is its width."),
 ("A", "b10", "længdehældning", "P66", "SYNONYM", "The slope of a way along its length."),
 ("A", "b11", "tværfald", "P34", "SYNONYM", "The slope of a way across it."),
 ("A", "b14", "skridhæmmende", "TERM-263", "SYNONYM", "Of a surface that does not become slippery."),
 ("A", "b20", "Kantstensopspring", "P49", "SYNONYM", "How far a kerb stands up."),
 ("A", "b26", "naturlig ledelinje", "TERM-217", "SYNONYM", "An edge or change of paving, not laid for the purpose, that a blind person follows."),
 ("A", "b27", "Fællesstier", "TERM-332", "-", "A path that people on foot and cyclists share; the opposite of the term."),
 ("A", "b30", "shared space", "TERM-604", "SYNONYM", "A street shared without borders, by its English name."),
 ("A", "b30", "safe space", "TERM-332", "NARROWER", "The part of a shared street that vehicles keep out of."),
 ("A", "b35", "frihøjde", "P11", "SYNONYM", "The free height over a way."),
 ("A", "b37", "Vandrender", "TERM-138", "-", "The channels for water; the grating lies over them."),
 ("B", "c1", "Særlige ledelinjer", "TERM-010", "NARROWER", "Guide lines laid for blind people; the term also covers warning fields."),
 ("B", "c3", "opmærksomhedsfelt", "TERM-010", "NARROWER", "A field of studs that warns."),
 ("B", "d7", "Retningsfelt", "TERM-010", "NARROWER", "A broad field of bars that shows which way to walk."),
 ("B", "c39", "midterhelle", "TERM-197", "SYNONYM", "An island in the middle of the road."),
 ("B", "d1", "Lydgiver", "TERM-336", "-", "The device that sounds, a part of the signal."),
 ("B", "d2", "Retningspil", "TERM-337", "SYNONYM", "The arrow to be felt that shows the direction of a crossing."),
 ("B", "d3", "pilottone", "TERM-576", "SYNONYM", "The sound that leads to the push button."),
 ("B", "d8", "rampe", "TERM-579", "BROADER", "Any ramp; here one up a kerb."),
 ("B", "d23", "0-kant", "P90", "BROADER", "The part of a kerb level with the road; the term is its width."),
 ("B", "d33", "hævet flader", "TERM-532", "SYNONYM", "The part of a road raised to the footway."),
 ("B", "d35", "Overkørsler", "TERM-529", "SYNONYM", "Footways carried on across a side road."),
 ("C", "e10", "læskærm", "TERM-464", "NARROWER", "A shelter at a bus stop."),
 ("C", "f4", "Fribredde", "P4", "BROADER", "Any free width, here of a ramp."),
 ("C", "f7", "Repos", "TERM-092", "BROADER", "Any landing, here before and after a ramp."),
 ("C", "f8", "Hvilerepos", "TERM-092", "SYNONYM", "A landing on the way up or down, to rest on."),
 ("C", "f15", "Trinhøjde", "P71", "SYNONYM", "The height of a step."),
 ("C", "f16", "Grund", "P70", "SYNONYM", "The depth of a tread from edge to edge."),
 ("C", "f20", "trinforkanter", "TERM-381", "BROADER", "The edges of steps; the term is their contrast."),
 ("C", "f23", "Værn", "TERM-411", "BROADER", "Any guard, here one that keeps people from under a stair."),
 ("C", "f34", "Hjulværnets", "P36", "BROADER", "The edge that stops wheels; the term is its height."),
 ("C", "g7", "ladestander", "TERM-612", "SYNONYM", "A charging post for electric cars."),
 ("C", "h1", "siddemuligheder", "TERM-052", "BROADER", "Places to sit of any kind."),
 ("C", "h2", "Sædedybde", "P115", "NARROWER", "The depth of a seat."),
 ("C", "h10", "Stibomme", "TERM-534", "SYNONYM", "Barriers across a path."),
 ("D", "s20", "lydfyr", "TERM-336", "SYNONYM", "A sound at a crossing with signals that tells where and when to cross."),
 ("D", "s31", "afskærmning af trappers underside", "TERM-547", "NARROWER", "The screen that keeps people from walking under a stair."),
 ("D", "s32", "stokkeværn", "TERM-246", "NARROWER", "A low bar that a white cane meets."),
 ("D", "s30", "gangarealer", "TERM-048", "SYNONYM", "The areas on which people walk."),
 ("E", "u4", "førerhund", "TERM-590", "-", "The dog itself; the term is a place for it."),
 ("E", "v10", "Vedligeholdelse af ledelinjer og opmærksomhedsfelter", "TERM-540", "SYNONYM", "Upkeep of tactile paving."),
 ("E", "v16", "lige trappeforløb", "TERM-198", "NARROWER", "A stair that runs straight.")]
for f, tag, ph, term, ty, why in L:
    if tag not in CTX[f]: print("NO TAG", f, tag); continue
    _, q, loc = CTX[f][tag]; term = P.get(term, term)
    if ph not in q: print("NOT IN QUOTE", f, tag, ph); continue
    o = r(f"{f} {tag} {ph}.obs", "observe-term", "--ref-id", REF[f], "--surface-form", ph, "--language", "DA", "--locator", loc, "--context-quote", q)
    if o and r(f"{f} {tag} {ph}.adj", "adjudicate-term", "--observation-id", o["observation_id"], "--outcome", "NAMES-EXISTING" if ty != "-" else "NOT-OURS", *(["--term-id", term] if ty != "-" else []), "--rationale", why) and ty != "-":
        r(f"{f} {tag} {ph}.al", "add-alias", "--term-id", term, "--observation-id", o["observation_id"], "--alias-type", ty, "--attestation", "other_source")
r.end()
