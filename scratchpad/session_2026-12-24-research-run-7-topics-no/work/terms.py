"""Vocabulary of this run through db.py: (key, ref, phrase, section, quote, outcome, target, extra). EX = names a held term (extra = alias type); V = new provision; NO = not ours. Resumable: term_ids.json."""
from lib import *
from quotes import where, page
A, G, T_ = "REF-01106", "REF-01161", "REF-01162"
def V(d, dom, why, *dis, dec="A provision, present or absent or described by how it is made; it is not one quantity."): return dict(definition=d, domain=dom, why=why, distinct=dis, decline=dec)
T = [
 ("grad", G, "stigningsforhold", "Sammendrag", "Stigningsforhold over 1:10 anbefales ikke.", "EX", "TERM-001", "SYNONYM"),
 ("rise", G, "høydeendring", "5 Konklusjon", "Stigningsforhold 1:12 og 1:10 kan anvendes innenfor 100 cm høydeendring.", "EX", "TERM-095", "SYNONYM"),
 ("rest", G, "hvileareal", "4 Diskusjon", "Ved brattere stigning er det behov for hvileareal med kortere avstand.", "EX", "TERM-092", "SYNONYM"),
 ("run", G, "kjørelengde", "4 Diskusjon", "Ulike analysemetoder peker mot at det ikke er forskjell på stigningsforholdet 1:20 og 1:15, opp til 24 meters kjørelengde uten hvile.", "EX", "TERM-091", "BROADER"),
 ("corr", G, "korridorbredde", "5 Konklusjon", "Hvis ledsagerstoler skal regnes inn, viser våre studier minimum korridorbredde på 160 cm", "EX", "TERM-002", "SYNONYM"),
 ("turnw", G, "snubredder", "5 Konklusjon", "Hvis ledsagerstoler kan holdes utenfor, viser våre studier at snubredder ned til 130 cm og snulengder minimum 180 cm kan anvendes i boliger.", "EX", "TERM-002", "NARROWER"),
 ("turnl", G, "snulengder", "5 Konklusjon", "Hvis ledsagerstoler kan holdes utenfor, viser våre studier at snubredder ned til 130 cm og snulengder minimum 180 cm kan anvendes i boliger.", "EX", "TERM-168", "NARROWER"),
 ("turna", G, "snuareal", "4 Diskusjon", "Nødvendig snuareal har en klar sammenheng med rullestolens diagonale lengde.", "EX", "TERM-168", "NARROWER"),
 ("circle", G, "snusirkel", "4 Diskusjon", "mens Finland har krav om 150 cm snusirkel i boliger med bad.", "EX", "TERM-003", "SYNONYM"),
 ("latch", G, "avstanden mellom dørblad og vegg", "5 Konklusjon", "Våre studier viser at avstanden mellom dørblad og vegg på begge sider av døren ved dørhåndtaksiden, kan være ned til 30 cm.", "EX", "TERM-113", "SYNONYM"),
 ("extra", G, "ekstra dørhåndtaket", "3.2.3 Drøfting", "Det er å bemerke at det ekstra dørhåndtaket på hengslesiden av døren var til stor hjelp, og for enkelte nødvendig.", "EX", "TERM-131", "NARROWER"),
 ("rope", G, "dra døren etter seg med tauet", "3.2.2 Testresultat", "Hensikten er å dra døren etter seg med tauet når man passerer døråpningen, og derved lett kunne lukke døren.", "EX", "TERM-252", "NARROWER"),
 ("auto", G, "automatiske døråpnere", "3.2.2 Testresultat", "da personen egentlig er avhengig av automatiske døråpnere for selv å betjene dører", "EX", "TERM-130", "SYNONYM"),
 ("clearw", G, "lysåpningen", "2.3 Testing av forsering av dør i korridor", "Dørkarmåpningen er 81 cm, og lysåpningen er 78 cm.", "EX", "TERM-021", "SYNONYM"),
 ("slip", G, "sklirisikoen", "Sammendrag", "Totalt sett er ikke sklirisikoen stor.", "NO", "It names the harm, a slip, and not a surface or a quantity of one; what the tests found of slipping is recorded under the slip-resistant surface and the gradient.", None),
 ("speed", G, "kjørehastighet", "4 Diskusjon", "For testing av utendørs stigningsforhold er våre måleparametere kjørehastighet, opplevd tyngde og – risiko.", "NO", "A measure of the person's effort in the test, not of the building.", None),
 ("rt", T_, "etterklangstiden", "7.2 Anbefalinger", "bør det blant annet vurderes å stille krav til etterklangstiden i boliger", "EX", "TERM-007", "SYNONYM"),
 ("bg", T_, "bakgrunnsstøy", "5.2 Lyd- og taleforståelse i egen bolig", "Rundt 50 % oppgir at de «alltid/ofte/av og til» bevisst velger rom uten bakgrunnsstøy når de skal prate med andre i boligen", "EX", "TERM-096", "SYNONYM"),
 ("open", T_, "Åpen kjøkkenløsning", "5.2 Lyd- og taleforståelse i egen bolig", "Åpen kjøkkenløsning kan være mer problematisk for personer med hørselsproblemer da bakgrunnsstøy fra vifter, oppvaskmaskin mm kan gi ytterligere problemer i forhold til taleforståelse.", "EX", "TERM-266", "SYNONYM"),
 ("plates", T_, "lydabsorberende plater", "7.1 Diskusjon", "Avhengig av omfanget på problemet kan dette være lydabsorberende plater på tak/vegger/gulv, eller mindre kostbare tiltak som tepper, økt bruk av myke møbler, bokhyller eller tykke gardiner.", "EX", "TERM-049", "NARROWER"),
 ("carpet", T_, "tepper", "7.3 Videre forskning", "Bruk av tepper er enkelt å gjennomføre og kan bidra til bedre lydkvalitet.", "EX", "TERM-137", "NARROWER"),
 ("glass", T_, "store vindusflater", "7.1 Diskusjon", "I tillegg til dette har mange nye boliger store vindusflater, parkettgulv og yttervegger/tak i mur.", "EX", "TERM-296", "NARROWER"),
 ("sdoor", T_, "Lydisolerende dører", "5.6 Iverksatte tiltak", "Lydisolerende dører", "EX", "TERM-145", "NARROWER"),
 ("alarm", T_, "Lys/vibrasjonsvarsel for brannalarm", "5.6 Iverksatte tiltak", "Lys/vibrasjonsvarsel for brannalarm (10 %)", "EX", "TERM-013", "BROADER"),
 ("bell", T_, "Lys/vibrasjonsvarsel for dørklokke", "5.6 Iverksatte tiltak", "Lys/vibrasjonsvarsel for dørklokke (10 %)", "EX", "TERM-169", "BROADER"),
 ("loop", T_, "Teleslynge", "5.6 Iverksatte tiltak", "Teleslynge (7 %)", "EX", "TERM-006", "SYNONYM"),
 ("info", T_, "informasjon om mulige løsninger", "7.1 Diskusjon", "Flere personer med hørselsproblemer etterlyste mer informasjon om mulige løsninger", "EX", "TERM-327", "NARROWER"),
 ("closed", T_, "rom med dører som kan lukkes", "6 Intervjuer", "Begge fremhever viktigheten av å ha rom med dører som kan lukkes.", "V", "room that can be closed off with a door", V("A room of a home that has a door to shut, so that a talk can be held apart from other sounds.", "acoustic", "The open-plan kitchen (TERM-266) is its opposite; the room placed away from noise (TERM-171) is about where a room lies; the withdrawal space (TERM-074) is for a person who needs to leave a busy place.", "TERM-266", "TERM-171", "TERM-074")),
 ("lobby", T_, "vindfang", "7.1 Diskusjon", "Krav til vindfang vil være med på å redusere støy, samt redusere kuldetapet i boligen.", "V", "entrance lobby inside a home", V("A small room or passage between the front door of a home and its living rooms, which keeps noise and cold out.", "acoustic", "The sheltered entrance (TERM-259) is a roof outside the door.", "TERM-259")),
 ("noisyapp", T_, "tekniske installasjoner som støyer minst mulig", "7.1 Diskusjon", "Det er derfor viktig å velge tekniske installasjoner som støyer minst mulig.", "V", "quiet appliances and technical installations", V("Fans, dishwashers, refrigerators and ventilation chosen because they make little noise.", "acoustic", "The indoor ambient noise level (TERM-096) is the quantity they add to; the sound level of a hand dryer (TERM-278) is that of one device.", "TERM-096", "TERM-278")),
 ("where", T_, "hvor i rommet eller fra hvilket rom bestemte lyder kommer fra", "5.4 Vurdering av lydkvaliteten i bolig", "Nesten 40 % oppgir at de «alltid» eller «ofte» opplever det som vanskelig å høre hvor i rommet eller fra hvilket rom bestemte lyder kommer fra", "NO", "It names a difficulty in telling where a sound comes from, not a provision; what was answered is recorded under the sound cue for orientation.", None),
 ("rich", A, "rich colors", "4.2.3 Decorative Elements", "rich colors and the contrasting lattice floor tiles in the room negatively affect the visual comfort of the visually impaired", "NO", "What the calm colour scheme (TERM-155) avoids; the statement is recorded under that term.", None),
 ("seq", A, "regular sequence", "Abstract, conclusion (2)", "the spatial cognition of the visually impaired can be promoted by a longer staying time and the more regular sequence of a physical environment", "EX", "TERM-232", "NARROWER"),
 ("edge", A, "width of boundary", "4.2.3 Decorative Elements", "A certain width of boundary is friendly to people with LV", "EX", "TERM-217", "NARROWER"),
 ("green", A, "landscape greenery", "3.4 Comparative Studies", "the landscape greenery in route E accounted for more than half of the route distance, which was much higher than that in route D", "V", "landscape greenery", V("Trees, beds and other plants beside a way that people walk, inside a site.", "sensory", "The view of nature (TERM-229) and the green space near a home (TERM-230) are about homes; biophilic design (TERM-082) is a whole approach.", "TERM-229", "TERM-230", "TERM-082")),
 ("sepveh", A, "pedestrian–vehicle segregation", "4.2.2 Separation of Pedestrian and Vehicle", "The importance of pedestrian–vehicle segregation in enabling visually impaired people to walk freely", "V", "pedestrian–vehicle segregation", V("A way for people on foot that cars do not enter or cross, for instance at the entrance of a hospital.", "circulation", "The edge allowance beside a vehicle route (TERM-126) is a width; the footway free of obstacles (TERM-237) is about things that stand in the way.", "TERM-126", "TERM-237")),
]
LANG = {A: "EN", G: "NO", T_: "NO"}
OLD = [("tiles", 223, "TERM-153", "Tiles in a contrasting lattice are a repeated figure on a floor, which is what surface pattern names; the paper says that they reduce visual comfort."), ("noise", 228, "TERM-096", "The mean A-weighted sound level along a route of the hospital is the noise present there; the waiting route is indoors.")]
if __name__ == "__main__":
    r = Run("term_ids"); g = lambda k: r.d[k + ".term"]["term_id"]
    r("snus", "correct-cell", "--table", "term_aliases", "--row", 728, "--set", "alias_type=SYNONYM", "--reason", "Legacy type TRANSLATION; the word is Norwegian for the circle in which a wheelchair turns, as REF-01161 uses it")
    r("isbn", "correct-cell", "--table", "evidence_sources", "--row", T_, "--set", "isbn=978-82-480-2031-8", "--reason", "Printed on the title page of the report; add-source has no field for it")
    for k, o, t, why in OLD: r(k + ".adj", "adjudicate-term", "--observation-id", o, "--outcome", "NAMES-EXISTING", "--term-id", t, "--rationale", why)
    for key, ref, ph, sec, q, out, tgt, ex in T:
        if key + ".obs" in r.d and (key + ".alias" in r.d or key + ".decl" in r.d or (out == "NO" and key + ".adj" in r.d)): continue
        w = where(ref, q); o = r(key + ".obs", "observe-term", "--ref-id", ref, "--surface-form", ph, "--language", LANG[ref], "--locator", sec + (", " + w if w else ""), "--context-quote", q)
        if not o: continue
        oid = o.get("observation_id") or o.get("id")
        if out == "NO": r(key + ".adj", "adjudicate-term", "--observation-id", oid, "--outcome", "NOT-OURS", "--rationale", tgt); continue
        if out == "EX":
            if r(key + ".adj", "adjudicate-term", "--observation-id", oid, "--outcome", "NAMES-EXISTING", "--term-id", tgt, "--rationale", f"The source uses the phrase for the concept held as {tgt}" + ("." if ex == "SYNONYM" else f"; the phrase is {ex.lower()} in sense than the term.")):
                r(key + ".alias", "add-alias", "--term-id", tgt, "--observation-id", oid, "--alias-type", ex, "--attestation", "other_source")
            continue
        t = r(key + ".term", "add-term", "--from-observation", oid, "--canonical-en", tgt, "--rationale", ex["why"], "--definition", ex["definition"], "--domain", ex["domain"], "--attestation", "other_source", *[y for d in ex["distinct"] for y in ("--distinct-from", d)])
        if t: r(key + ".decl", "decline-parameter", "--term-id", t["term_id"], "--reason", ex["decline"])
    r.end()
