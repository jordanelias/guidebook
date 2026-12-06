# Research batch — visual aids and wayfinding, first pass

**Session:** `session_2026-12-06-visual-aids-wayfinding`
**Kind:** research session (rows only; no tooling written).
**Scope as run:** visual aids and wayfinding as signs, tactile and contrast provisions, searched in EN (US, SG, ISO, UK, NZ, IE), KO, JA, ZH (CN, TW) and DE. Not the whole topic: nothing was searched in FR, ES, IT, NL, PT, SV, NO, DA, FI; the in-scope pairs those languages hold are unsearched (`db.py coverage --slug ...` lists them).
**Priors:** `scratchpad/session_2026-12-06-visual-aids-wayfinding/priors.md`, written before each set of queries (the file's timestamps are the witness; `log-search` records the prior with the result).

## What was done (derive every figure; none is quoted here)

- Admitted two sources: Zali et al. 2025 scoping review (T2, open access, PMC text) and Manandhar et al. 2022 (T3, abstract only, full text paywalled). Manandhar was found by mining Zali backward; its DOI sat on two mis-keyed pre-reset leads, one of which (REF-00393, an NDIS record) was retired and the other's id (REF-00530) was taken.
- Read, against new parameters, three held codes: 2010 ADA Standards (section 703 and 705), Singapore Code 2025 (Chapter 8, 1.3.5, 9.7) and the Korean Enforcement Rule Annex 1 (braille sign height). Every one of these readings is recorded `partial`, not `full`.
- Minted four parameters from the sources' own phrases (TERM-096 to TERM-099 → parameters 14 to 17): visual character height, character height (tactile), height above finish floor or ground (tactile characters), dome spacing. No direction set; no determination computed.
- Extractions on parameters 8 and 14 to 17 from ADA, SG, KR and Manandhar, all `preliminary`. Manandhar carries an R7 harm finding (30% Michelson contrast leaves elements poorly visible to people with severe vision impairment) with an `insufficient` edge.
- Staged leads: six code leads (DIN 32984, GB 50763, CNS 15933/16106, AS/NZS 1428.4.1; ISO 23599 and JIS T 9251 were already held) and five source locators (Wang 2021, two Korean TWSI-comparison papers, Bentzen TWSI review; Marquardt 2011 is already REF-00128).

## What did not happen, and what is wrong

1. **R1 is met on paper only.** The Co-1 query returned no disability-led publication. Flemmer and McIntosh 2025 (REF-00829 lead) is the nearest candidate and is not read. Co-1 coverage of wayfinding is absent from this batch.
2. **No full catalogue reading of any source.** ADA (279 pages derived), SG (116 pages) and KR were read where keyword hits led; the scans say `partial`. Other parameters on these sources are not examined.
3. **Zali was read by keyword and by the results and discussion passages around the hits, not paragraph by paragraph.** A second PMC fetch returned a reCAPTCHA page, and its derived text (`ccc1bb81e703ccc7-full-text.txt`) is registered under REF-00522 though it holds none of the article; the real text is `d819eebdb5637c99-full-text.txt`.
4. **Errors made and repaired in the batch:** a DOI for Flemmer 2025 was typed from memory (rule 1) into a lead, REF-01045, and retired when Crossref returned a different DOI; a Korean extraction was filed with the wrong item number and retired (extraction 271) for a corrected row (272); the SG extraction 268 (dome spacing) names a lens basis text from clause 8.5, not 9.7, and was not repaired.
5. **Translation 233 (Korean claim → English) is unreviewed** and must not be shown to a reader until an Opus-class instance other than its translator reviews it (`review-translation`).
6. **Not found, and why:** TWSI dimensions in JIS T 9251, GB 50763, DIN 32984, CNS, ISO 23599 and AS/NZS 1428.4.1 (paywalled or not hosted); NZ D1/AS1 itself (the query did not name it, so possibly a query-shape failure); the Bentzen review and koreascience PDFs (fetch returned empty bodies).
7. **Quantities that disagree in kind:** Manandhar's 65% is a Michelson-type luminance contrast; the UK and SG codes state a difference in LRV points. They are on one parameter (8) only by quantity kind; the units differ (`%` and `points`), and no cell may merge them.

## Next, in order

Mine the unresolved Zali references (Müller 2022, Afshary 2019, Zhao 2018, Korček and Rollova 2014, Han 2004, Rousek and Hallbeck 2011); retry the koreascience PDFs through Wayback; search the nine untouched languages; read Flemmer 2025 for Co-1 provenance; full-read ADA chapter 7, SG chapters 8 and 9, then record `full` scans.
