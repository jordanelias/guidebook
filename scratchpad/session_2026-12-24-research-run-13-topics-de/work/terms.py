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
 ("open", "Informationstresen", "TERM-226", S1), ("loopg", "Induktionsschleife", "TERM-006", S1), ("lip", "Sichtbarkeit des Mundbildes", "TERM-460", S1), ("call", "Nummern-Anzeige", "TERM-169", NW), ("wall", "Schallschutz", "TERM-145", BR), ("absr", "Schallabsorptionsmaterialien", "TERM-049", BR), ("felt", "Filzgleiter", "TERM-300", S1), ("carp", "Teppichboden", "TERM-137", NW), ("als", "Übertragungsanlagen", "TERM-399", S1), ("writ", "leichter, allgemein verständlicher Sprache", "TERM-086", BR), ("fire", "optischen Signalfunktion", "TERM-013", BR), ("two", "Zwei-Sinne-Prinzip", "TERM-128", S1), ("btn", "Notrufknöpfe", "TERM-419", BR), ("win", "schalldämmende Fenster und Türen", "TERM-145", BR), ("nois", "Geräusche", "TERM-096", BR),
]
if __name__ == "__main__":
    r = Run("term_ids")
    for n in (102, 88): r(f"cc{n}", "correct-cell", "--table", "term_aliases", "--row", n, "--set", "alias_type=SYNONYM", "--reason", "The German word now stands attested in a German source (REF-01194, REF-01195); the old type said it was a translation.")
    for tag, ph, tgt, ty in EX:
        if not tgt: continue
        k = f"{tag} {ph}"; ref, qq, cl = RS[tag]; q, p = find(ref, qq)
        o = r(k + ".obs", "observe-term", "--ref-id", ref, "--surface-form", ph, "--language", LG[ref], "--locator", f"{cl}, PDF p. {p}", "--context-quote", q)
        if o and r(k + ".adj", "adjudicate-term", "--observation-id", o["observation_id"], "--outcome", "NAMES-EXISTING", "--term-id", tgt, "--rationale", f"The source uses the phrase for the concept held as {tgt}" + ("." if ty == S1 else f"; the phrase is {ty.lower()} in sense than the term.")):
            r(k + ".alias", "add-alias", "--term-id", tgt, "--observation-id", o["observation_id"], "--alias-type", ty, "--attestation", "other_source")
    r.end()
