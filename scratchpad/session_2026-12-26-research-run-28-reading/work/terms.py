"""The phrases of the guide; each alias type judged on its own line. Resumable: term2_ids.json."""
from lib import *
import sqlite3
CTX = json.load(open(W + "/ctx.json")); r = Run("term2_ids"); G = "REF-01254"
L = [("G", "b16", "draairuimte", "TERM-003", "SYNONYM", "The level free space, by its diameter, in which a wheelchair turns."),
 ("G", "b18", "transferruimte", "TERM-168", "NARROWER", "The free floor beside a toilet or seat for moving over from a wheelchair."),
 ("G", "b18", "toegangsruimte", "TERM-168", "NARROWER", "The strip of floor along furniture on which a wheelchair comes close."),
 ("G", "b13", "vrije doorgangshoogte", "TERM-061", "SYNONYM", "The free height under which people pass."),
 ("G", "b2", "geluidsbakens", "TERM-272", "NARROWER", "Devices that sound to show where a thing is; the term takes in other sounds."),
 ("G", "b26", "Rustzones", "TERM-052", "BROADER", "Places to rest, with seats or room for a wheelchair; the term is the seat."),
 ("G", "b14", "blindenstok", "TERM-246", "-", "The white cane itself; the term is the object that a cane finds."),
 ("G", "b32", "evacuatieroute", "TERM-074", "BROADER", "The way out in danger; the term also asks that it be easy to understand."),
 ("H", "c5", "voorbehouden parkeerplaats", "TERM-027", "SYNONYM", "A parking place kept for disabled people."),
 ("H", "d4", "vrije doorgangsbreedte", "TERM-002", "BROADER", "The free width of any way; the guide uses it for paths, ramps and doors too."),
 ("H", "d9", "deurblad", "TERM-563", "BROADER", "The leaf itself; the term is its width."),
 ("H", "d12", "uitsteekdiepte van de muur", "TERM-127", "SYNONYM", "How far the wall stands out in front of the closed door."),
 ("H", "d13", "Draaideur", "TERM-129", "SYNONYM", "A door that turns about its middle."),
 ("H", "d20", "schuifdeuren", "TERM-250", "SYNONYM", "Doors that slide."),
 ("H", "e4", "trapleuningen", "TERM-134", "NARROWER", "The rails of a stair."),
 ("H", "e5", "rustbordes", "TERM-562", "SYNONYM", "The level landing between two flights of a stair."),
 ("H", "e7", "waarschuwingsstroken", "TERM-010", "NARROWER", "Paving that warns; the term takes in paving that guides."),
 ("H", "e8", "optrede", "TERM-207", "SYNONYM", "The height of one step."),
 ("H", "e9", "aantrede", "TERM-206", "SYNONYM", "The depth of one step."),
 ("H", "e15", "stootbord", "TERM-135", "SYNONYM", "The board that closes the front of a step."),
 ("H", "e17", "roltrappen met dubbele richting", "TERM-418", "NARROWER", "Escalators that change direction, one kind of those the term names."),
 ("H", "e20", "hellingspercentage", "TERM-001", "SYNONYM", "The slope of a ramp as a percentage."),
 ("H", "e20", "toegangshelling", "TERM-089", "SYNONYM", "A sloping way built to bridge a difference of level."),
 ("H", "e20", "hellend vlak", "TERM-089", "SYNONYM", "The guide gives it as another name for the ramp."),
 ("H", "e29", "dwarshellingen", "TERM-117", "SYNONYM", "Slopes at right angles to the way."),
 ("H", "e31", "liftkooi", "TERM-356", "BROADER", "The car itself; the term is its size."),
 ("H", "e32", "contactgevoelige randen", "TERM-382", "NARROWER", "Edges that open a lift door again when touched, one kind of such device."),
 ("H", "h5", "aangepaste toiletten", "TERM-009", "NARROWER", "The toilet rooms for disabled people."),
 ("H", "h17", "hygiëneruimten", "TERM-058", "BROADER", "Rooms where adults can be changed lying down; the guide does not ask for a hoist in each."),
 ("H", "i1", "aangepast loket", "TERM-226", "NARROWER", "A counter made for disabled people."),
 ("H", "i13", "kleedruimte", "TERM-565", "NARROWER", "A changing room; the term takes in saunas and pools."),
 ("H", "j2", "vluchtzone", "TERM-554", "SYNONYM", "A safe place where people wait to be brought out."),
 ("H", "j1", "brandweerliften", "TERM-549", "SYNONYM", "Lifts that may be used to bring people out in a fire."),
 ("I", "k8", "aanwezigheidsdetector", "TERM-133", "SYNONYM", "The sensor that opens a door when a person comes near."),
 ("I", "k12", "deurraampjes", "TERM-149", "SYNONYM", "Small panes in a door to see through."),
 ("I", "k16", "tourniquets", "TERM-136", "SYNONYM", "Gates that let one person at a time push through."),
 ("I", "m1", "Deurkrukken", "TERM-004", "SYNONYM", "Handles that the hand presses down."),
 ("I", "m3", "Horizontale stang", "TERM-131", "NARROWER", "The level bar on a door by which it is pulled shut."),
 ("I", "m6", "vergrendelknoppen", "TERM-294", "-", "The knob of a lock; the term is the sign that a door is locked."),
 ("I", "n6", "aanraakschermen", "TERM-311", "NARROWER", "Displays that are worked by touch."),
 ("I", "o9", "strapontijnen", "TERM-493", "SYNONYM", "Seats that a spring folds up."),
 ("I", "q3", "Veiligheidsruiten", "TERM-497", "-", "The pane itself; the term is speaking through it."),
 ("I", "t1", "natuurlijke geleidelijnen", "TERM-217", "SYNONYM", "Edges that are there anyway and that a blind person can follow."),
 ("I", "t1", "kunstmatige geleidelijnen", "TERM-010", "NARROWER", "Strips laid for blind people to follow."),
 ("I", "t5", "noppen", "TERM-103", "BROADER", "The studs themselves; the term is their height."),
 ("I", "w2", "ringleiding", "TERM-006", "SYNONYM", "A wire that sends sound to hearing aids by magnetic field."),
 ("I", "w4", "bakens", "TERM-272", "NARROWER", "Devices that speak to tell where a thing is."),
 ("J", "a1", "hangtoilet", "TERM-307", "SYNONYM", "A toilet fixed to the wall that leaves the floor free."),
 ("J", "c1", "inloopdouche", "TERM-189", "SYNONYM", "A shower without a rim to step over."),
 ("J", "c3", "douchegordijn", "TERM-291", "SYNONYM", "The curtain of a shower."),
 ("J", "d1", "badkuip", "TERM-557", "SYNONYM", "A bath."),
 ("J", "e2", "Thermostaatmengkraan", "TERM-023", "SYNONYM", "A tap that keeps the water at the temperature set."),
 ("J", "f1", "wandbeugels", "TERM-008", "SYNONYM", "Rails to hold on to beside a toilet, shower seat or bath."),
 ("J", "i1", "omkleedtafel", "TERM-289", "SYNONYM", "The bench on which an adult is changed lying down."),
 ("J", "l3", "stopcontacten", "TERM-268", "BROADER", "Sockets at any height; the term is the raised one."),
 ("J", "m7", "verlichtingsschommelingen", "TERM-170", "SYNONYM", "Changes in the light from one place to the next."),
 ("J", "n1", "treksysteem", "TERM-417", "NARROWER", "An emergency call worked by pulling a cord."),
 ("J", "o1", "lichtflits", "TERM-013", "NARROWER", "The flash by which a fire alarm is seen.")]
con = lambda: sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
pk = [x[1] for x in con().execute("pragma table_info(term_aliases)") if x[5]][0]
for f, tag, ph, term, ty, why in L:
    _, q, loc = CTX[f][tag]
    if ph not in q: print("NOT IN QUOTE", tag, ph); continue
    if ty != "-":
        for i, in con().execute(f"select {pk} from term_aliases where term_id=? and lower(language)='nl' and lower(alias)=lower(?) and alias_type='TRANSLATION'", (term, ph)).fetchall():
            r(f"tr{i}", "correct-cell", "--table", "term_aliases", "--row", i, "--set", f"alias_type={ty}", "--reason", f"Held as a translation; the guide of REF-01254 uses the word itself. {why}")
    o = r(f"{f} {tag} {ph}.obs", "observe-term", "--ref-id", G, "--surface-form", ph, "--language", "NL", "--locator", loc, "--context-quote", q)
    if o and r(f"{f} {tag} {ph}.adj", "adjudicate-term", "--observation-id", o["observation_id"], "--outcome", "NAMES-EXISTING" if ty != "-" else "NOT-OURS", *(["--term-id", term] if ty != "-" else []), "--rationale", why) and ty != "-":
        r(f"{f} {tag} {ph}.al", "add-alias", "--term-id", term, "--observation-id", o["observation_id"], "--alias-type", ty, "--attestation", "other_source")
r.end()
