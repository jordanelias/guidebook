"""Vocabulary of this run through db.py: new terms (two of them quantities with a parameter), and phrases of the three sources that name a held term. Quotes come from the rows, by tag. Resumable: term_ids.json."""
from lib import *
from quotes import *
RS = {p + "." + x[0]: (ref, x[2], x[1], x[6]) for n, ref, p in (("rows_t", TP, "t"), ("rows_q", QW, "q"), ("rows_p", DD, "p"), ("rows_v", DD, "v")) for x in rows(n)}
URL = {TP: "https://assets.publishing.service.gov.uk/media/61df0c91e90e07037794fe90/guidance-on-the-use-of-tactile-paving-surfaces.pdf"}
D0 = "A provision, present or absent or described by how it is made; it is not one quantity."
NEW = [ # key, row tag, phrase, label, kind (V provision, L length, G gradient), definition, domain, why, distinct from
 ("plat", "t.offset", "back from the platform edge", "back from the platform edge", "L", "Distance between the edge of a railway, underground or tram platform and the tactile field that warns of it.", "circulation", "The distance of a tactile field from a door, a lift or the edge of a road (TERM-438) is before a thing one walks up to; here it is the room to stop in before a drop.", ["TERM-438", "TERM-209", "TERM-202"]),
 ("tapr", "t.taper", "gradient of the lateral taper", "gradient of the lateral taper", "G", "Slope, along the kerb, of the kerbs on either side of the flush part of a dropped kerb.", "circulation", "The slope of a ramp in the line of travel (TERM-001) and the cross slope of a way (TERM-117) are other slopes; this one lies beside the way across.", ["TERM-001", "TERM-117", "TERM-335"]),
 ("cons", "t.gpcons", "consult local groups", "consult local groups", "V", "Local groups of disabled people are asked before a crossing or tactile paving is laid, and say where it is wanted.", "general", "The trial by a representative group of users (TERM-521) tests a finished solution; the plan of a home made with its designer (TERM-322) concerns one household.", ["TERM-521", "TERM-322"]),
 ("main", "t.keep", "maintenance of tactile paving surfaces", "maintenance of tactile paving surfaces", "V", "Tactile paving is looked after when laid: worn studs and bars are replaced, and what is taken up for street works is put back.", "wayfinding", "The maintenance of a toilet room (TERM-431) is about cleaning and repair there; the tactile walking surface itself is TERM-010.", ["TERM-431", "TERM-010"]),
 ("wifi", "q.wifi", "steady WIFI connection", "steady WIFI connection", "V", "A public place has a wireless network good enough for the apps by which a deaf person reads what is said.", "communication", "No held term is about a network; captioning (TERM-025) is the text itself.", ["TERM-025"]),
 ("sign", "q.priv", "using sign language in public spaces", "using sign language in public spaces", "V", "Whether a person can sign at a counter or in a room without being overlooked by others who know the language.", "communication", "Visual access to speech (TERM-460) is that signing can be seen by the one it is meant for; this is that others do not see it.", ["TERM-460"]),
 ("kios", "q.kiosk", "kiosks", "kiosks", "V", "A free-standing screen in a public place that gives information, by whether disabled people can use it.", "communication", "A ticket machine (TERM-522) sells; a kiosk informs. A display (TERM-524) is only read.", ["TERM-522", "TERM-524"]),
 ("ceil", "p.ceil", "ceiling height", "ceiling height", "V", "How high the ceiling of a room or hallway is, and how it changes from one part of a building to another.", "sensory", "The headroom (TERM-061) is what a body needs to pass under; this is what the room does to a person in it.", ["TERM-061"]),
 ("both", "t.other", "crossing point on the other side of the street", "crossing point on the other side of the street", "V", "When the crossing point on one side of a street is made accessible, the one across from it is made so too.", "circulation", "The width of a dropped kerb (TERM-335) and the forms of a crossing (TERM-196, TERM-436) concern one crossing point; this is that both ends of the way across are done together.", ["TERM-335", "TERM-196", "TERM-436"]),
 ("ents", "v.ents", "multiple entrances and exits", "multiple entrances and exits", "V", "A building has several ways in and out, so that people need not crowd at one.", "acoustic", "The main entrance (TERM-462) is about which door a disabled person can use; this is about how many there are.", ["TERM-462"])]
S1, NW, BR = "SYNONYM", "NARROWER", "BROADER"
EX = [ # tag, phrase, term, type
 ("t.red", "blister surface", 10, NW), ("t.cord", "corduroy surface", 10, NW), ("t.lozset", "lozenge surface", 10, NW), ("t.gpwhy", "guidance path surface", 10, NW), ("t.refno", "refuges", 197, S1), ("t.up6", "dropped kerb", 335, BR), ("t.flush", "kerb upstand", 172, S1), ("t.xov", "upstand", 172, S1), ("t.push", "crossing point", 336, BR), ("t.away8", "crossings are provided away from junctions", 533, NW), ("t.dctl", "depth", 414, BR),
 ("t.tap", "tapping rails", 246, NW), ("t.sthr", "intermediate landings", 92, S1), ("t.stw", "steps", 198, S1), ("t.dels", "central delineator strip", 527, NW), ("t.st400", "nosing", 206, None), ("t.slip", "slip resistance", 263, S1), ("t.light", "street lighting", 213, None),
 ("q.buzz", "Entry systems", 360, S1), ("q.beds", "visual alarms", 13, S1), ("q.table", "Sightlines", 482, S1), ("q.rvis", "visual announcements", 128, NW), ("q.raud", "accessibility assessments", 94, S1),
 ("p.btn", "accessible buttons", 130, NW), ("p.liftc", "elevator doors", 465, None), ("p.brl", "braille", 221, S1), ("p.board", "glare", 195, None), ("p.dimr", "dimmer switches", 159, NW), ("p.led", "pelmet lighting", 280, NW), ("p.led", "fluorescent artificial lights", 228, S1), ("p.flick", "flickering", 162, S1), ("p.wsec", "wayfinding", 28, S1), ("p.map", "maps and directories", 463, BR), ("p.corn", "bevelled wall corners", 249, NW), ("p.rec", "reception desk", 226, S1), ("p.vent", "ventilation", 315, S1), ("p.fifty", "sound level", 96, BR), ("p.wcs", "signage on the walls beside the washroom entrances", 233, NW), ("p.sgn", "readable typefaces", 500, S1), ("p.urin", "urinals", 446, S1), ("p.hall", "place to sit and rest", 52, S1), ("p.glz", "triple-glazed windows", 145, None)]
if __name__ == "__main__":
    r = Run("term_ids")
    def obs(key, tag, ph):
        ref, qq, cl, op = RS[tag]; q, p = find(ref, qq, int(opts(op)["page"]) if opts(op).get("page") else None)
        assert ph in q, (tag, ph, q[:200])
        return ref, q, cl, p, r(key + ".obs", "observe-term", "--ref-id", ref, "--surface-form", ph, "--language", "EN", "--locator", f"{cl}, PDF p. {p}", "--context-quote", q)
    for key, tag, ph, name, kind, de, dom, why, dis in NEW:
        ref, q, cl, p, o = obs(key, tag, ph)
        if not o: continue
        t = r(key + ".term", "add-term", "--from-observation", o["observation_id"], "--canonical-en", name, "--rationale", why, "--definition", de, "--domain", dom, "--attestation", "other_source", *[y for d in dis for y in ("--distinct-from", d)])
        if t and kind == "V": r(key + ".decl", "decline-parameter", "--term-id", t["term_id"], "--reason", D0 if key != "ceil" else "The source gives no height, only that ceilings seem low or should not be high.")
        elif t: r(key + ".par", "add-parameter", "--term-id", t["term_id"], "--quantity-kind", {"L": "length", "G": "gradient"}[kind], "--quantity-kind-quote", q, "--quantity-kind-source-url", URL[ref], "--quantity-kind-source-page", p, "--quantity-kind-ref-id", ref)
    for tag, ph, tgt, ty in EX:
        if not ty: continue
        tgt = f"TERM-{tgt:03d}"; k = f"{tag} {ph}"; ref, q, cl, p, o = obs(k, tag, ph)
        if o and r(k + ".adj", "adjudicate-term", "--observation-id", o["observation_id"], "--outcome", "NAMES-EXISTING", "--term-id", tgt, "--rationale", f"The source uses the phrase for the concept held as {tgt}" + ("." if ty == S1 else f"; the phrase is {ty.lower()} in sense than the term.")):
            r(k + ".alias", "add-alias", "--term-id", tgt, "--observation-id", o["observation_id"], "--alias-type", ty, "--attestation", "other_source")
    r.end()
