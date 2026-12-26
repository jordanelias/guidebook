"""The phrases of the three sources; each alias type judged on its own line. Resumable: term2_ids.json."""
from lib import *
import sqlite3
CTX = json.load(open(W + "/ctx.json")); r = Run("term2_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
P = dict(c.execute("select 'P'||parameter_id, term_id from base_parameters")); REF = dict(H="REF-01263", I="REF-01263", P="REF-01262", Z="REF-00522")
L = [("H", "a12", "accessible route", "TERM-048", "NARROWER", "A way, outdoors or in, that disabled people can use; the term is any way through a building."),
 ("H", "a10", "setting-down point", "TERM-578", "SYNONYM", "The place where a vehicle lets a person out."),
 ("H", "a17", "cross-fall", "P34", "SYNONYM", "Slope at right angles to the way."),
 ("H", "a18", "level rest points", "TERM-092", "BROADER", "A level place to stop on any sloping way, not only between two lengths of ramp."),
 ("H", "b7", "resting points with seating", "TERM-052", "SYNONYM", "Places to sit along a route."),
 ("H", "b10", "dropped kerb", "TERM-579", "BROADER", "The lowered kerb itself; the term takes in the ramp that leads to it."),
 ("H", "c3", "entrance platt", "P48", "NARROWER", "The level place before an entrance; the term is clear floor of any kind."),
 ("H", "c5", "clear opening width", "P9", "SYNONYM", "The width left when the door stands open."),
 ("H", "c9", "glazed vision panel", "TERM-149", "SYNONYM", "Glass in a door to see through."),
 ("H", "c8", "revolving door", "TERM-129", "SYNONYM", "The same thing in the same words."),
 ("H", "d1", "powered door", "TERM-130", "SYNONYM", "A door moved by a drive."),
 ("H", "d10", "accessible threshold", "TERM-022", "BROADER", "Level where it can be, else up to 15 mm; the term is the level one."),
 ("H", "e5", "passing spaces", "P48", "NARROWER", "Clear floor where two wheelchair users pass."),
 ("H", "f10", "opening force", "P6", "NARROWER", "The force to open a door; the term is the force on any fitting."),
 ("H", "f11", "free swing device", "TERM-132", "NARROWER", "A closer that acts only when an alarm goes off."),
 ("H", "g3", "powered lifting platform", "TERM-481", "SYNONYM", "A platform lift."),
 ("H", "g15", "dwell time", "P76", "SYNONYM", "The time the lift doors stand open."),
 ("H", "i5", "assistance alarm", "TERM-515", "NARROWER", "A call for help from a bedroom; the term is such a call anywhere."),
 ("H", "i6", "Fixed counter installations", "TERM-226", "BROADER", "Any fixed counter, in a bar too; the term is the one where visitors are received."),
 ("I", "j3", "tapered tread", "P70", "-", "A shape of step, no name of its depth."),
 ("I", "j13", "Open risers", "TERM-135", "-", "The opposite of the closed riser the term names."),
 ("I", "j14", "contrasting nosings", "TERM-381", "SYNONYM", "Step edges that stand out."),
 ("I", "j6", "effective width of a stair", "P72", "SYNONYM", "The clear width of the flight."),
 ("I", "j21", "‘corduroy’ tactile paving", "TERM-010", "NARROWER", "The kind of tactile paving that warns of steps."),
 ("I", "k18", "clear headroom", "P11", "SYNONYM", "The free height above a way or stair."),
 ("I", "l2", "protective barrier", "TERM-411", "SYNONYM", "What keeps people from falling where the ground drops."),
 ("I", "m1", "hearing enhancement system", "TERM-399", "SYNONYM", "Equipment that carries sound to a person who hears badly."),
 ("I", "m5", "audio frequency induction loop systems", "TERM-006", "SYNONYM", "The hearing loop by its full name."),
 ("I", "n8", "Manifestation", "TERM-253", "BROADER", "Any marking on glass that makes it seen; the term is the mark that contrasts."),
 ("I", "p2", "Spaces", "TERM-364", "-", "Too general a word by itself."),
 ("P", "a1", "catena della mobilità", "TERM-048", "BROADER", "The whole journey, vehicle and ticket included; the term is a way through a building."),
 ("P", "a4", "rampe estraibili", "TERM-089", "NARROWER", "Ramps that slide out of a vehicle."),
 ("P", "b2", "sottotitoli", "TERM-025", "SYNONYM", "Speech shown as text."),
 ("P", "b2", "Braille", "TERM-221", "BROADER", "Braille of any kind; the term is braille on signs and buttons."),
 ("P", "b3", "lingua facile", "TERM-086", "NARROWER", "Plain wording for people who read with difficulty; the term takes in signs and places."),
 ("Z", "a3", "grid layouts", "TERM-232", "NARROWER", "One kind of layout that is easy to foresee."),
 ("Z", "a5", "half-floors", "TERM-232", "-", "Something that makes a building hard to read, no name for a clear layout."),
 ("Z", "a7", "glazed facades", "TERM-296", "NARROWER", "Glass walls on the outside of a building."),
 ("Z", "a15", "landmarks", "TERM-028", "NARROWER", "Things a person goes by; the term is the whole of finding the way."),
 ("Z", "b3", "pictograms on signs", "TERM-019", "SYNONYM", "Simple pictures as signs."),
 ("Z", "b5", "Tactile maps", "TERM-222", "NARROWER", "Maps read by touch; the term takes in models."),
 ("Z", "c3", "strobe lighting", "TERM-013", "BROADER", "Flashing light for any purpose; the term is the fire alarm."),
 ("Z", "c6", "auditory cues", "TERM-272", "SYNONYM", "Sounds by which a person tells where they are."),
 ("Z", "c9", "tactile contrast", "TERM-553", "SYNONYM", "Surfaces told apart by touch.")]
for f, tag, ph, term, ty, why in L:
    k = tag if tag in CTX[f] else None
    if not k: print("no tag", tag); continue
    _, q, loc = CTX[f][k]; term = P.get(term, term)
    if ph not in q: print("NOT IN QUOTE", f, tag, ph); continue
    o = r(f"{f} {tag} {ph}.obs", "observe-term", "--ref-id", REF[f], "--surface-form", ph, "--language", "IT" if f == "P" else "EN", "--locator", loc, "--context-quote", q)
    if o and r(f"{f} {tag} {ph}.adj", "adjudicate-term", "--observation-id", o["observation_id"], "--outcome", "NAMES-EXISTING" if ty != "-" else "NOT-OURS", *(["--term-id", term] if ty != "-" else []), "--rationale", why) and ty != "-":
        r(f"{f} {tag} {ph}.al", "add-alias", "--term-id", term, "--observation-id", o["observation_id"], "--alias-type", ty, "--attestation", "other_source")
r.end()
