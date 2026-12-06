# Research batch — visual aids and wayfinding, first pass

**Session:** `session_2026-12-06-visual-aids-wayfinding`
**Kind:** research session (rows only; no tooling written).
**Scope as run:** visual aids and wayfinding as signs, tactile and contrast provisions, searched in EN (US, SG, ISO, NZ), KO, JA, ZH (CN, TW) and DE. UK and IE were NOT searched (adversarial F4): priors for them were written and not run; the held UK and IE codes were not read for these parameters. Not the whole topic: nothing was searched in FR, ES, IT, NL, PT, SV, NO, DA, FI; the in-scope pairs those languages hold are unsearched (`db.py coverage --slug ...` lists them).
**Priors:** `scratchpad/session_2026-12-06-visual-aids-wayfinding/priors.md`, written before each set of queries (the file's timestamps are the witness; `log-search` records the prior with the result).

## What was done (derive every figure; none is quoted here)

- Admitted two sources: Zali et al. 2025 scoping review (first filed T2 sr_meta, corrected to T3 clinical by the repair migration: scoping reviews are T3, tier-system lines 37 and 112; open access, PMC text) and Manandhar et al. 2022 (T3, abstract only, full text paywalled). Manandhar was found by mining Zali backward; its DOI was filed on two leads, REF-00393 and REF-00530; both were Manandhar 2022 before the reset (the locators' titles are misaligned, their DOIs right). REF-00393 was retired as the duplicate and the admission took REF-00530's id. The first account here, a mis-keyed NDIS record, was false (adversarial F3). source_locators REF-00530 still shows a wrong title and authors.
- Read, against new parameters, three held codes: 2010 ADA Standards (section 703 and 705), Singapore Code 2025 (Chapter 8, 1.3.5, 9.7) and the Korean Enforcement Rule Annex 1 (braille sign height). Every one of these readings is recorded `partial`, not `full`.
- Minted four parameters from the sources' own phrases (TERM-096 to TERM-099 → parameters 14 to 17): 14 visual character height, 15 height above finish floor or ground (tactile characters), 16 character height (tactile), 17 dome spacing. No direction set; no determination computed.
- Extractions on parameters 8 and 14 to 17 from ADA, SG, KR and Manandhar, all `preliminary`. Manandhar carries an R7 harm finding (30% Michelson contrast leaves elements poorly visible to people with severe vision impairment) with an `insufficient` edge.
- Staged leads: four code leads (DIN 32984, GB 50763, CNS 15933/16106, AS/NZS 1428.4.1; ISO 23599 and JIS T 9251 were already held) and locators for Wang 2021, two Korean TWSI-comparison papers and the Bentzen TWSI review (Marquardt 2011 is already REF-00128; Flemmer 2025 is REF-00829).

## What did not happen, and what is wrong

1. **R1 is met on paper only.** The Co-1 query returned no disability-led publication. Flemmer and McIntosh 2025 (REF-00829 lead) is the nearest candidate and is not read. Co-1 coverage of wayfinding is absent from this batch.
2. **No full catalogue reading of any source.** ADA (279 pages derived), SG (116 pages) and KR were read where keyword hits led; the scans say `partial`. Other parameters on these sources are not examined.
3. **Zali was read by keyword and by the results and discussion passages around the hits, not paragraph by paragraph.** A second PMC fetch returned a reCAPTCHA page, and its derived text (`ccc1bb81e703ccc7-full-text.txt`) is registered under REF-00522 though it holds none of the article; the real text is `d819eebdb5637c99-full-text.txt`.
4. **Errors made and repaired in the batch:** a DOI for Flemmer 2025 was typed from memory (rule 1) into a lead, REF-01045, and retired when Crossref returned a different DOI; a Korean extraction was filed with the wrong item number and retired (extraction 271) for a corrected row (272); the SG extraction 268 (dome spacing) names a lens basis text from clause 8.5, not 9.7, and was not repaired.
5. **Translation 233 (Korean claim → English) is unreviewed** and must not be shown to a reader until an Opus-class instance other than its translator reviews it (`review-translation`).
6. **Not found, and why:** TWSI dimensions in JIS T 9251, GB 50763, DIN 32984, CNS, ISO 23599 and AS/NZS 1428.4.1 (paywalled or not hosted); NZ D1/AS1 itself (the query did not name it, so possibly a query-shape failure); the Bentzen review and koreascience PDFs (fetch returned empty bodies).
7. **Quantities that disagree in kind:** Manandhar's 65% is a Michelson-type luminance contrast; the UK code states a difference in LRV points; the SG code states no reflectance figure (adversarial F11). They are on one parameter (8) only by quantity kind; the units differ (`%` and `points`), and no cell may merge them.

## Next, in order

Mine the unresolved Zali references (Müller 2022, Afshary 2019, Zhao 2018, Korček and Rollova 2014, Han 2004, Rousek and Hallbeck 2011); retry the koreascience PDFs through Wayback; search the nine untouched languages; read Flemmer 2025 for Co-1 provenance; full-read ADA chapter 7, SG chapters 8 and 9, then record `full` scans.

## Adversarial pass and repair (second migration)

An independent critic (antagonist agent) reviewed commit b884402 and returned 21 findings. Repaired through the writers in the second data migration: F1 tier of REF-00522 to T3; F2, F3, F5, F15, F18 corrections appended to searches 235, 242, 229, 233, 234, 238, 239, 240; F6 finding extraction 273 with an `insufficient` edge to 257; F7 extraction 262 retired and refiled as 274; F10 added 275 to 277 (SG 5.8.11.1(d) sign height, ADA 703.2.5 exception); F12 lens links of 266 to 268 replaced; F13 translation 233 superseded by 234; F16 and F17 notes appended to the population matches; gaps GAP-395 to GAP-399 filed. Not repaired and why: F4 and F14 (the order of writes and the unrun searches cannot be undone, only stated); F9 (the open-access PDF was not retrievable, GAP filed); F10's Korean items 13, 16, 17, 19 and the per-foot increments of Table 703.5.5 (no parameter or a unit the writers refuse, GAP filed); F8 (no row can record the contest; in GAP-398); F19 to F21 (provenance of a locator row, the HTML entity in a journal name and the other small errors above are recorded here, not rewritten; correct-source copies the entity from the payload).
