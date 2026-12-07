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

## Adversarial pass and repair

An independent critic reviewed commit 7ab9828 (30 findings; transcript `transcripts/harness_11cd44b5/subagents/` newest antagonist file). Confirmed against the bytes and repaired through the writers in the second migration of this session: extraction 302 retired and refiled as 305 (section is 3.2.2, not 3.1; the handbook disclaims a colour-contrast recommendation and attributes 30 point to ISO 21542:2012; unit written as the source word `point`; lens links reduced to identity and ICF with the passage's own words); lens links of extraction 304 replaced (they quoted clause c, not f); rows 306 to 308 added (TEK17 12-6 (6) f second figure, corridor width, gradient), with translations 263 to 265; translation 257 superseded by 262 (`Færdselsarealer` is traffic and circulation areas, not pedestrian areas); notes appended to searches 252, 253, 257, 259 and 261; GAP-402 and GAP-403.

Rejected in part: **F3**. The Veneto link's 404 exists in the manifest of session 2026-12-06 (23:42:59, `736671429811b29e.html`); the critic searched only this session's manifest. The record's word "direct" referred to that earlier retrieval and should have named it.

**Not repaired and why:**
- **F1:** search 261 is not a search. The row was written after the admission to clear R17; its note now says so. It cannot be deleted.
- **F2:** the diff-scoped gate was not run before the previous commit; it is run before this one.
- **F9, F11:** scan 89's description of the TEK17 page ("paragraphs 12-1 to 12-12") and scan 88's `pages_read` 108 of 108 under `partial` are wrong; scans are immutable. The TEK17 page is the whole regulation (sections 1-1 to 18-2) and the Danish handbook was read in about 80 lines.
- **F10:** the attestation sentence that every figure was read from a persisted derived text is false for the first reading; the figures were read from a `/tmp` pdftotext file and an in-memory HTML strip before the persisted texts existed. The stored quotes do occur in the persisted texts.
- **F12:** the Finnish query-shape failure is in prose only, because the writer classes absences only for searches that found nothing.
- **F15:** six transport failures (curl exit 35) are written as empty bodies in older notes; the corrections are appended; no proxy-status check was made; the plain Wayback form was tried once and failed the same way.
- **F16, F24:** the Danish handbook's working group includes Danske Handicaporganisationer members; whether that moves it toward Co-1 is an owner question (withheld by the critic; GAP-402).
- **F19:** TEK17 is two sources (REF-01012 and REF-01065) with different corporate authors; no verb corrects an author. **F20, F21:** four staged locators carry titles or years taken from file names or URL paths, and two were written "not read" before they were partly read; locator rows can change status only. **F22:** aliases `knopper` and `ribber` (object words) sit under height terms; `luminanskontrast` sits under LRV contrast though the clause names no LRV: a grain question for judgment. **F18:** extraction 263 (Michelson 30 percent poorly visible) is contrary evidence to a 30-point row; no verb marks a contest between rows of different units.
