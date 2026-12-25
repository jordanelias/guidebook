"""Phrases of the three sources that name a held term, and one new measure. Quotes come from the rows, by tag. Resumable: term_ids.json."""
from lib import *
from quotes import *
from rows import AMR, DAR, DCR
RS = {x[0]: (ref, x[2], x[1]) for ref, X in ((AM, AMR), (DA, DAR), (DC, DCR)) for x in X}
RS["blind"] = (DC, "Das oberste Prinzip in Sachen Sicherheit ist das Zwei-Sinne-Prinzip.", "Notrufe und Alarmierungen für alle")
RS["std18"] = (DC, "Zur Raumakustik von Besprechungsräumen|zu beachten.", "Weiterführende Hinweise")
LG = {AM: "EN", DA: "DE", DC: "DE"}
S1, NW, BR = "SYNONYM", "NARROWER", "BROADER"
EX = [ # tag, phrase, term, type
 ("cfh", "clear floor space", "TERM-168", BR), ("t360m", "360-degree turn", "TERM-003", BR), ("kh", "Knee clearance height", "TERM-111", NW), ("th", "Toe clearance height", "TERM-111", NW), ("kd", "Knee clearance depth", "TERM-166", NW), ("td", "Toe clearance depth", "TERM-166", NW),
 ("rsl", "side reach", "TERM-108", BR), ("fpow", "operating force", "TERM-005", S1), ("dw", "clear opening", "TERM-021", S1), ("dlath", "latch side clearance", "TERM-113", S1), ("daut", "automated door", "TERM-130", S1), ("adj", "adjustable and adaptable counters", "TERM-265", NW), ("cla", None, None, None), ("trc", None, None, None),
 ("d5", "Nachhallzeit", "TERM-007", S1), ("dh", "Sprachverstehen", "TERM-050", S1), ("snr", "dB SNR", "TERM-374", BR), ("dist", "Entfernung", "TERM-396", BR),
 ("open", "Informationstresen", "TERM-226", S1), ("loopg", "Induktionsschleife", "TERM-006", S1), ("lip", "Sichtbarkeit des Mundbildes", "TERM-460", S1), ("call", "Nummern-Anzeige", "TERM-169", NW), ("wall", "Schallschutz", "TERM-145", BR), ("absr", "Schallabsorptionsmaterialien", "TERM-049", BR), ("felt", "Filzgleiter", "TERM-300", S1), ("carp", "Teppichboden", "TERM-137", NW), ("als", "Übertragungsanlagen", "TERM-399", S1), ("writ", "leichter, allgemein verständlicher Sprache", "TERM-086", BR), ("fire", "optischen Signalfunktion", "TERM-013", BR), ("two", "Zwei-Sinne-Prinzip", "TERM-128", S1), ("win", "schalldämmende Fenster und Türen", "TERM-145", BR), ("nois", "Geräusche", "TERM-096", BR),
]
NEW = [("ecall", "btn", "Notrufknöpfe", "emergency call button", "A button with which a person calls for help in a building, in a lift or elsewhere, and what tells them that the call was heard.", "communication", "The alarm in a lift (TERM-419) and the help call in a toilet room (TERM-417) are each of one place; the bell to call staff (TERM-441) is not for emergencies.", ["TERM-419", "TERM-417", "TERM-441"]),
 ("mark", "alsr", "besonders hörgerecht", "counter or room marked as good to hear in", "A counter or room set aside as especially suited to people who hear badly, and clearly marked as such.", "sensory", "Assistive listening systems (TERM-399) are equipment; the reception counter (TERM-226) is any counter.", ["TERM-399", "TERM-226"])]
if __name__ == "__main__":
    r = Run("term_ids")
    for n in (102, 88): r(f"cc{n}", "correct-cell", "--table", "term_aliases", "--row", n, "--set", "alias_type=SYNONYM", "--reason", "The German word now stands attested in a German source (REF-01194, REF-01195); the old type said it was a translation.")
    r("d300", "amend-term", "--term-id", "TERM-300", "--field", "definition", "--replacement", "Rubber caps, felt glides or tennis balls on the legs of chairs, so that they make less noise when moved.", "--reason", "Felt glides (REF-01195) do the same work, on any floor.")
    for key, tag, ph, name, de, dom, why, dis in NEW:
        ref, qq, cl = RS[tag]; q, p = find(ref, qq)
        o = r(key + ".obs", "observe-term", "--ref-id", ref, "--surface-form", ph, "--language", LG[ref], "--locator", f"{cl}, PDF p. {p}", "--context-quote", q)
        t = o and r(key + ".term", "add-term", "--from-observation", o["observation_id"], "--canonical-en", name, "--rationale", why, "--definition", de, "--domain", dom, "--attestation", "other_source", *[y for d in dis for y in ("--distinct-from", d)])
        if t: r(key + ".decl", "decline-parameter", "--term-id", t["term_id"], "--reason", "A provision, present or absent or described by how it is made; it is not one quantity.")
    for tag, ph, tgt, ty in EX:
        if not tgt: continue
        k = f"{tag} {ph}"; ref, qq, cl = RS[tag]; q, p = find(ref, qq)
        o = r(k + ".obs", "observe-term", "--ref-id", ref, "--surface-form", ph, "--language", LG[ref], "--locator", f"{cl}, PDF p. {p}", "--context-quote", q)
        if o and r(k + ".adj", "adjudicate-term", "--observation-id", o["observation_id"], "--outcome", "NAMES-EXISTING", "--term-id", tgt, "--rationale", f"The source uses the phrase for the concept held as {tgt}" + ("." if ty == S1 else f"; the phrase is {ty.lower()} in sense than the term.")):
            r(k + ".alias", "add-alias", "--term-id", tgt, "--observation-id", o["observation_id"], "--alias-type", ty, "--attestation", "other_source")
    r.end()
