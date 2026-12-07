# Research batch 3 — visual aids and wayfinding, Nordic, Iberian and Co-1 search round

**Session:** `session_2026-12-07-visual-aids-wayfinding-3` (a continuation of the 2026-12-06 batch on the same branch; its adversarial pass is its own).
**Kind:** research session; rows only, no tooling.
**Priors:** `scratchpad/session_2026-12-07-visual-aids-wayfinding-3/priors.md`, written and its hash taken before any query ran (the earlier batch's critics found two priors written one second before their queries; here the file was complete before the first search call).

## What was done (derive each figure; none is quoted here)

- Nine planned searches (PT, DA, FI, EN-RNIB, SV, NO, NL, IT, KO; seven aimed at Co-1) and one incidental search that traced a figure quoted in a Norwegian booklet to its primary text.
- Two admissions: the Vejdirektoratet handbook *Færdselsarealer for alle* (December 2017, hosted by Aarhus kommune; national framework, T5) read in section 3.2 and the contrast passage; and TEK17 section 12-6 (Norwegian building regulation, T6) read in paragraph 12-6 only.
- Extractions: ribs 4 to 5 mm (parameter 18), knobs 4 to 5 mm (19), knob spacing 45 to 61 mm (17), colour contrast at least 30 points (8) from Denmark; luminance contrast at least 0.8 for signs and 0.4 for columns (8) from Norway. All `skim`, `preliminary`. Translations for each Danish and Norwegian claim and title; population matches for both.
- Ten locators staged: three RNIB reports (Co-1 candidates), the Italian LVE guidelines (UICI and Associazione Disabili Visivi) and an Umbria appendix by the Associazione Disabili Visivi, the Norwegian Blindeforbund's 2024 requirements document (title only), a Helsinki table, a Varberg handbook, a KS booklet and a ProRail brochure.

## What did not work, and what is wrong

1. **No Co-1 source was admitted.** Seven Co-1-targeted queries returned no admissible organisation document. The Italian blind-association documents were identified and could not be retrieved by any route tried (direct, two Wayback attempts, the www host). The Dansk Blindesamfund, SRF, NBF, Oogvereniging, Näkövammaisten liitto and Korean Federation documents were named in results, not retrieved.
2. **The Finnish query was malformed** (R14: query-shape failure): the terms opaskiekot and varoituskiekot are not the Finnish words for tactile paving. Finnish is effectively unsearched.
3. **Portuguese code text not obtained:** the Diário da República page fetched as a script shell and an Évora PDF returned an empty body; Decreto-Lei 163/2006 is unread. The results were mostly Brazilian (ABNT NBR 16537), which is outside scope.
4. **Readings are partial** (scan 88 for the Danish handbook, scan 89 for TEK17), and both extractions sets are `skim`.
5. **The Danish handbook's own caveat** is in the setting of extraction 302: it says it fixes no actual colour-contrast recommendation, refers to ISO 21542, and then recommends 30 points.
6. **Parameter 8 gains another scale:** the Norwegian figures are on a 0-to-1 scale whose formula the clause does not name. They are not LRV points, not stated Michelson, and the unit is the source's own word `luminanskontrast`.
7. **TEK17 population match is PROXY:** the clause names no disability group; the lens link rests on the luminance-contrast subject by `context`.
8. **RNIB harm statements** (replacing kerbs with tactile paving does not work; kerb upstand under 60 mm is unlikely to be detectable) are logged on search 260 and have no extraction because no kerb parameter exists.

## Next

Retrieve the Italian LVE guidelines and the RNIB reports for a Co-1 admission; re-run the Finnish query with correct terms; read DL 163/2006 from the Diário da República; mine the Zali references still unresolved; full-read the Danish handbook and the two codes of the earlier round.
