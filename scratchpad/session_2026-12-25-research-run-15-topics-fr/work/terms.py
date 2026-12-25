"""Vocabulary of this run through db.py: new terms (four of them quantities with a parameter), and phrases of the three sources that name a held term. Quotes come from the rows, by tag. Resumable: term_ids.json."""
from lib import *
from quotes import *
RS = {p + "." + x[0]: (ref, x[2], x[1]) for n, ref, p in (("rows_a", DA, "a"), ("rows_v", VO, "v"), ("rows_e", ES, "e")) for x in rows(n)}
LG = {DA: "DA", VO: "FR", ES: "FR"}
URL = {DA: "https://aarhus.dk:443/media/h4aacb1d/haandbog-i-tilgaengelighed2017_dh.pdf"}
D0 = "A provision, present or absent or described by how it is made; it is not one quantity."
NEW = [ # key, row tag, phrase, label, kind (V provision, L length), definition, domain, why, distinct from
 ("evenw", "a.band", "sammenhængende jævnt belægningsbånd", "width of unbroken even paving", "L", "Width of the band of a way that is paved evenly and without a break, on which wheels run, whatever the free width of the way.", "circulation", "The clear width of a route (TERM-002) counts uneven paving too; the firm and even surface (TERM-194) is about its make, not its width.", ["TERM-002", "TERM-194"]),
 ("freeg", "a.glc", "friholdt for genstande", "free space beside a tactile guide strip", "L", "Distance on one side of a tactile guide strip within which no furniture, sign or other object stands.", "wayfinding", "The width of the strip itself (TERM-413) is another measure, and so is the distance of a tactile field from a door or lift (TERM-438).", ["TERM-413", "TERM-438"]),
 ("tedge", "a.raie", "taktil kant", "width of a tactile dividing strip", "L", "Width of the strip to be felt that divides a way for people on foot from a cycle track or road where there is no raised kerb.", "wayfinding", "A guide strip (TERM-413) is followed with the cane; the depth of a tactile field (TERM-414) is measured along the way to a road or lift. This strip bounds the way at its side.", ["TERM-413", "TERM-414"]),
 ("pdist", "a.pkd", "så tæt på rejsemålet som muligt", "distance of a parking bay from its destination", "L", "Distance between a parking bay for disabled people and the entrance or place it serves.", "circulation", "The size of the bay (TERM-358) and the zone beside it (TERM-359) are other measures; accessible parking (TERM-027) is the provision as a whole.", ["TERM-358", "TERM-359", "TERM-027"]),
 ("ovk", "a.ovk", "Overkørsler", "footway carried on across a side road", "V", "At a junction the footway runs on at its own level across the side road, and vehicles from there give way.", "circulation", "The crossing with a level part and a raised kerb (TERM-196) goes down to the road; the refuge island (TERM-197) lies in it.", ["TERM-196", "TERM-197"]),
 ("trike", "a.trk", "pladser reserveret til trehjulede cykler", "parking place for three-wheeled cycles and scooters", "V", "A place without racks, wide enough, kept for three-wheeled cycles or for the electric scooters of disabled people.", "circulation", "Accessible parking (TERM-027) is for cars.", ["TERM-027"]),
 ("cri", "v.cri", "indice de rendu des couleurs", "colour rendering of light", "V", "How truly a lamp shows the colours of things, against sunlight.", "lighting", "The colour temperature (TERM-024) is the warmth of the light and not how truly it shows colours; the light level (TERM-213) is its amount.", ["TERM-024", "TERM-213"])]
S1, NW, BR = "SYNONYM", "NARROWER", "BROADER"
EX = [ # tag, phrase, term, type
 ("a.wd", "gangbane", 2, BR), ("a.nd.step", "niveauspring", 90, S1), ("a.nd.slope", "længdefald", 199, S1), ("a.slo", "længdehældning", 199, S1), ("a.xsl", "tværfald", 117, S1), ("a.wd13", "mødepladser", 188, BR), ("a.edge", "taktil og farvekontrast", 450, NW), ("a.kerb6", "Kantstensopspring", 172, S1), ("a.gl.when", "naturlige ledelinjer", 217, S1), ("a.gl.when", "særlige ledelinjer", 10, NW),
 ("a.wfbr", "opmærksomhedsfelt", 10, NW), ("a.dstf", "retningsfeltet", 10, NW), ("a.shuk", "nedsænket kantsten", 335, BR), ("a.isl", "0-kantsten", 335, NW), ("a.islw", "midterheller", 197, S1), ("a.snd", "Lydsignaler", 336, NW), ("a.arr", "retningspile", 337, S1), ("a.rma", "rampe", 89, S1), ("a.rma", "trapper", 198, S1), ("a.rml", "håndlister", 134, S1), ("a.rmg", "Værn", 411, S1), ("a.rml", "repos’er", 92, BR), ("a.stw", "trinhøjde", 207, S1), ("a.stt", "grund", 206, S1),
 ("a.whg", "Hjulværn", 119, NW), ("a.pkc", "Pladser til almindelig bil", 27, NW), ("a.pkh", "frihøjde", 61, S1), ("a.bnh", "Siddehøjde", 407, NW), ("a.bnh", "Ryglæn", 383, S1), ("a.bni", "siddemuligheder", 52, S1), ("a.gut", "rist", 138, S1), ("a.loop", "teleslynge", 6, S1), ("a.wch", "reliefkort", 222, S1), ("a.lgg", "blændende", 195, BR), ("a.aud", "tilgængelighedsrevision", 94, S1), ("a.inf", "punktskrift", 221, S1), ("a.frn2", "friholdes for forhindringer", 237, S1),
 ("v.cor", "lumière du jour", 161, S1), ("v.vrt", "éclairement", 213, S1), ("v.shd", "store en tissu clair", 163, NW), ("v.dim", "variateurs", 159, NW), ("v.tsk", "éclairage d’appoint", 160, S1), ("v.ind", "éclairage indirect", 280, S1), ("v.nos", "nez de marche des escaliers sont contrastés", 381, S1), ("v.bio", "éclairage", 18, BR), ("v.c6", "VRL", 244, S1), ("v.wri", "écriture en relief", 499, NW), ("v.rel", "écriture braille", 221, S1), ("v.pic", "pictogrammes", 19, S1), ("v.let", "taille des caractères", 98, S1), ("v.det", "détecteurs de présence", 269, NW), ("v.fnt", "polices simples, sans empattement", 225, S1),
 ("e.nzo", "nez de marche", 381, BR), ("e.trd", "giron des marches", 206, S1), ("e.ris", "Hauteur maximale de marche", 207, NW), ("e.crm", "contremarches", 207, BR), ("e.hrc", "crosses en bout de mains courantes", 173, NW), ("e.bev", "bande d'éveil de vigilance", 10, NW), ("e.opn", "claire-voie", 135, BR)]
if __name__ == "__main__":
    r = Run("term_ids"); cz = {}
    def obs(key, tag, ph):
        ref, qq, cl = RS[tag]; q, p = find(ref, qq)
        assert ph in q, (tag, ph, q[:200])
        return ref, q, cl, p, r(key + ".obs", "observe-term", "--ref-id", ref, "--surface-form", ph, "--language", LG[ref], "--locator", f"{cl}, PDF p. {p}", "--context-quote", q)
    for key, tag, ph, name, kind, de, dom, why, dis in NEW:
        ref, q, cl, p, o = obs(key, tag, ph)
        if not o: continue
        t = r(key + ".term", "add-term", "--from-observation", o["observation_id"], "--canonical-en", name, "--rationale", why, "--definition", de, "--domain", dom, "--attestation", "other_source", *[y for d in dis for y in ("--distinct-from", d)])
        if t and kind == "V": r(key + ".decl", "decline-parameter", "--term-id", t["term_id"], "--reason", D0 if key != "cri" else "The source gives no value it asks for, only 'as close as possible' to sunlight, whose index is 100; and no unit of colour rendering is held.")
        elif t: r(key + ".par", "add-parameter", "--term-id", t["term_id"], "--quantity-kind", "length", "--quantity-kind-quote", q, "--quantity-kind-source-url", URL[ref], "--quantity-kind-source-page", p, "--quantity-kind-ref-id", ref)
    r("ali530", "correct-cell", "--table", "term_aliases", "--row", 530, "--set", "alias_type=SYNONYM", "--reason", "The Danish handbook uses the word itself for a hearing loop; the old type is written by no route now.")
    for tag, ph, tgt, ty in EX:
        if not tgt: continue
        tgt = f"TERM-{tgt:03d}"; k = f"{tag} {ph}"; ref, q, cl, p, o = obs(k, tag, ph)
        if o and r(k + ".adj", "adjudicate-term", "--observation-id", o["observation_id"], "--outcome", "NAMES-EXISTING", "--term-id", tgt, "--rationale", f"The source uses the phrase for the concept held as {tgt}" + ("." if ty == S1 else f"; the phrase is {ty.lower()} in sense than the term.")):
            r(k + ".alias", "add-alias", "--term-id", tgt, "--observation-id", o["observation_id"], "--alias-type", ty, "--attestation", "other_source")
    r.end()
