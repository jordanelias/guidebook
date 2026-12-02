# Priors for the R1 pass, parameters 12 and 13, written 2026-12-02 19:53 UTC BEFORE any query below was run (R8, OD-125 step 3, OD-131)
Each is logged verbatim with db.py log-search after its result is in hand; the prior is fixed here first and committed first.
Parameter 12 = run between landings (TERM-091, no term_aliases row exists); parameter 13 = rise of one flight (TERM-095, alias 'Maximum rise' en UK only). Query terms are the searcher's, unverified in-language (R11).

## P1 Co-1, EN, web (a fresh execution; exec 208 was an attempted pass whose 18 results were never stored)
Query: wheelchair users lived experience long ramps tiring need rest landing disabled people's organisation consultation
Expect: qualitative studies and advocacy pages naming fatigue on long ramps; no stated landing interval or per-flight rise in a Co-1 source. Low confidence (0.2) of a figure, moderate (0.6) of a qualitative statement that long ramps need a rest.

## P2 T2 systematic review, EN, pubmed
Query: (wheelchair[tiab]) AND (ramp*[tiab]) AND (gradient[tiab] OR slope[tiab] OR incline[tiab]) AND (systematic review[pt] OR meta-analysis[pt])
Expect: 0 to 3 results; reviews of wheelchair propulsion or ramp safety. No review states a landing interval. If 0, I expect query-shape failure (a 4-way AND-chain, R14) rather than genuine absence; will re-split.

## P3 Co-2 professional-body guidance, EN, web
Query: occupational therapy practice guideline home modification ramp wheelchair gradient maximum length landing
Expect: OT guidance (AOTA, CAOT, RCOT or a national equivalent) giving a gradient ratio and citing a building code for landings; rarely its own landing interval. Medium (0.5) confidence of a gradient figure, low (0.2) of a landing figure.

## P4 T2 named-organisation standard, EN, web
Query: disability organisation accessible design guidance ramp maximum run between landings wheelchair users best practice
Expect: access-guide pages repeating a code value (ADA, BS 8300, AS 1428.1) for landing spacing, with the code as the underlying source; a few DPO-authored guides. Medium (0.5) of at least one landing figure, all derivative of codes already held.

## P2b T2 systematic review, EN, pubmed, split of P2 (written 19:54 UTC, after P2 returned 0 and before this query ran)
Query: (wheelchair[tiab]) AND (ramp[tiab] OR ramps[tiab]) AND (systematic review[pt] OR meta-analysis[pt])
Expect: 0 to 4 results, general wheelchair or accessibility reviews; if any, none states a landing interval or a per-flight rise. P2's zero is expected to be query-shape failure (the gradient or slope clause), so a non-zero here would confirm that diagnosis.
Note on P2: the prior's PubMed query carried a truncation wildcard (ramp*) that the PubMed tool refuses; P2 was run as ramp OR ramps with the other terms unchanged, and that is the text logged.

# Round 2: language and jurisdiction searches, parameters 12 and 13 (priors written 2026-12-02 20:04 UTC, BEFORE any query below ran; OD-131; owner statement of 2026-11-28 (later) asks for more searches per run)
Each query is the searcher's own wording, unverified in-language (R11). No figure is placed in any query (the quarantine: no value from an item name or memory seeds a search). TERM-091 has no term_aliases row, so no --form-id. Each pair is a Co-1 query (R1: lived-experience and disabled-people's-organisation material first) then a code or standard query for a jurisdiction that holds no live current code on parameters 3, 12 or 13.

## DE/DE (and CH-German)
R2-DE-co1: Rollstuhlfahrer Erfahrungen lange Rampe Ruhepodest Zwischenpodest Selbsthilfeverband Menschen mit Behinderung Beteiligung
  Expect: a few Selbsthilfe or Behindertenverband pages and Beteiligungsberichte naming that long ramps tire, no figure. Low (0.2) of a figure, moderate (0.5) of a qualitative statement.
R2-DE-code: DIN 18040-1 Rampe Zwischenpodest Länge Längsneigung Bewegungsfläche barrierefreies Bauen
  Expect: DIN 18040-1 is paywalled; secondary pages (Bauordnung commentary, Handbooks) restating the ramp clause; ~0.6 a secondary page states a landing or length figure, ~0.15 the primary text is retrievable (Beuth paywall; Wayback is the R10 fallback). The figure would be T5 (DIN 18040 is a national beyond-code framework) unless adopted by a Land building rule (T6).

## FR/FR (and CH-French, BE-French)
R2-FR-co1: usagers de fauteuil roulant rampe longue palier de repos fatigue personnes handicapées association retour d'expérience
  Expect: APF France handicap or similar association guides and testimony; a qualitative statement that long ramps need rest, no figure. Low (0.2) of a figure.
R2-FR-code: arrêté accessibilité rampe palier de repos longueur pente établissement recevant du public
  Expect: the Légifrance arrêté on accessibility of ERP and the habitation arrêté, and ministry guides; ~0.7 a rest-landing rule stated as a length or slope interval is on a primary Légifrance page; some PDFs blocked.

## IT/IT (and CH-Italian)
R2-IT-co1: persone in carrozzina rampe lunghe pianerottolo di riposo fatica associazione persone con disabilità esperienza
  Expect: association pages (FISH, ANMIC, regional) naming difficulty on long ramps, no figure. Low (0.15) of a figure.
R2-IT-code: DM 236/89 rampe pianerottolo intermedio lunghezza pendenza eliminazione barriere architettoniche
  Expect: the decree text on Normattiva or a regional site stating the ramp intermediate-landing rule; ~0.7 of a primary or faithful reproduction, since the rule is well known to exist; ~0.5 it states a rise or length as the interval.

## DA/DK
R2-DA-co1: kørestolsbrugere erfaringer lange ramper hvileplan træthed handicaporganisation
  Expect: Danske Handicaporganisationer or Center for Ligebehandling pages; a qualitative statement only. Low (0.15) of a figure.
R2-DA-code: Bygningsreglementet tilgængelighed rampe hvileplan hældning længde BR18
  Expect: BR18 section on ramps and the guidance (vejledning); ~0.6 a rest-landing rule stated as a rise or length, on bygningsreglementet.dk; page-by-page HTML is retrievable.

## ZH/CN
R2-ZH-co1: 轮椅使用者 长坡道 休息平台 疲劳 残疾人 体验 调查
  Expect: academic surveys or China Disabled Persons' Federation material; low (0.1) of a figure; moderate (0.4) of a qualitative statement.
R2-ZH-code: GB 55019-2021 无障碍通用规范 坡道 休息平台 水平长度
  Expect: the mandatory general code text on a government mirror (mohurd.gov.cn or std.samr.gov.cn); ~0.5 retrievable; exec 207 already hit HTTP 468 on one retrieval, so expect blocks and use R10 routes.

## EN/AU, ISO, EU
R2-AU-code: AS 1428.1 ramp landing length gradient Premises Standards Access Code accessible ramp requirements
  Expect: AS 1428.1 is paywalled (Standards Australia); the Premises Standards and NCC Volume One text restate ramp rules on abcb.gov.au; ~0.6 a landing rule is on a government page. The AU sources held are T5 guidance, not the code.
R2-ISO-std: ISO 21542 building construction accessibility usability ramp landing length gradient
  Expect: ISO 21542 is paywalled; ISO's online browsing platform may show the clause list only; ~0.15 text retrievable. T4 (international standard) if retrieved.
R2-EU-std: EN 17210 accessibility and usability of the built environment ramp landing requirements
  Expect: EN 17210 is paywalled (CEN, national bodies); ~0.1 text retrievable; some summaries; T4.
