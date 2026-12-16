---
name: multilingual-research
description: >
  Conduct accessibility research across every in-scope language-jurisdiction pair (lang_jur_map)
  using native-language conceptual vocabulary, Co-1/T2/Co-2 sources first (research-contract R1),
  and companion network retrieval. Records findings in English for each disability-lens. ALWAYS use when: researching
  accessibility topics, finding international evidence, conducting literature reviews, gathering
  evidence for guidebook sections. Trigger on: "research", "find evidence", "what does the
  literature say", "international standards", "review the evidence", "find studies on".
  CHECK before / LOG after every run.
---
> **SQLite integration (C2 overhaul 2026-05-05):** All slug lookups use `python3 scripts/db.py coverage --slug {slug}` instead of reading SQLite slugs table. Citation mining tracking uses `db.py is-mined` / `log-mining`. Gap register operations use SQLite gaps table. Evidence sources added to evidence_sources SQLite table.


<!-- Updated: CO-0006 2026-04-08 — metadata capture mandate at research time; disposition field in LOG -->

**Model:** Sonnet-class (search, extraction, Steps 1–4) · Opus-class or above (best_practice_synthesis, per rule #2 capability floor — DR-2026-06-10-A; "Opus" was the authoring-time ceiling, not a brand pin)
**Opus routing:** Sonnet completes search → checkpoints to GitHub → flags synthesis for Opus session. Sonnet NEVER writes best_practice_synthesis.  

**GitHub backend:** `jordanelias/guidebook` · `main` · Protocol → Project Instructions §GitHub API  

**Governing protocol:** Multilingual Research Protocol v4 (structural role: multilingual research protocol document in project files) — read it before executing any run.  

**Every source confirmed real before inclusion. Flag grey literature. Flag a thin basis (`governance/tier-system.md` §5). "I don't know" → gap list.**

---

## Coverage axes — both must be satisfied independently

> Superseded for exhaustion (owner answer OR-8, 2026-10-29): coverage is judged per parameter and bucket member, a jurisdiction with its associated language. See "Supersession record 2026-11-15" in `references/project-standards.md`.

This skill operates on two axes that are NOT equivalent and cannot substitute for each other:

**Axis 1 — Language (19):** SV · NO · DA · FI · FR · DE · ZH · JA · NL · ES · PT · KO · IT · EN · AR · HI · ID · SW · BN
*(AR/HI/ID/SW/BN added CO-0005 2026-04-05 — UNVERIFIED terms; flag all retrieval [UNVERIFIED-TERMS] until keyword compendium verification recorded)*  

**Axis 2 — Jurisdiction (46):** DEU · BEL · NOR · FRA · BRA · JPN · CAN · CHE · AUS · GBR · USA · EU · ISO · SGP · SWE · DNK · FIN · CHN · IRL · NZL · KOR · ESP · NLD · ITA · IND · ZAF · MEX · CHL · CRI · IDN · BGD · NGA · PHL · EGY · KEN · THA · COL · ARG · PER · GTM · ECU · URY · MAR · GHA · TZA · ETH
*(22 added CO-0005 2026-04-05 — Tier A: IND/ZAF/MEX/CHL/CRI/IDN/BGD/NGA/PHL/EGY; Tier B: KEN/THA/COL/ARG/PER/GTM/ECU/URY/MAR/GHA/TZA/ETH)*

A completed language pass does not satisfy jurisdiction coverage. EN covers USA, UK, Canada, Australia, Ireland, New Zealand, Singapore — each must be tracked separately. FR covers France, Belgium (FR), Switzerland (FR). DE covers Germany, Switzerland (DE). NL covers Netherlands, Belgium (NL). PT covers Brazil and Portugal. Each jurisdiction must have its own recorded status in the search-log.

---

## Pre-Run (mandatory — every run)

1\. **`python3 scripts/db.py coverage --slug <slug>`** — normalise slug; if COMPLETE <90 days: stop. If PARTIAL: identify unsearched languages AND unsearched jurisdictions; run both. If STALE/NOT FOUND: proceed.

2\. **Load native terms** — `view` the Keyword Compendium (multilingual keyword reference document in project files), Part 3, for the target slug's concept group. Extract terms for all 14 compendium-backed languages (AR/HI/ID/SW/BN have no validated compendium yet — flag their terms `[UNVERIFIED-TERMS]` per A.11). Do not generate translated terms from memory.

3\. **Load companion networks** — `view` the Multilingual Research Protocol v4, §COMPANION NETWORKS, for the slug's population code(s). Identify organisation and scholar nodes as direct retrieval targets.

4\. **Load concept boundary warnings** — from the slug's existing search-log entry or Keyword Compendium. Deviations are mandatory.

5\. **Build jurisdiction work list** — list every in-scope jurisdiction of `lang_jur_map`. For each, note: primary language, Co-1 organisations to target (Step 1), Tier 5 beyond-code sources to target (Step 2b), statutory standard to target (Step 2a). This list governs Steps 1–3 — not the language list alone.

> Steps 2–5 are `view` calls or internal planning within this skill. No separate skill call required.

---

## Search Sequence (every in-scope pair of `lang_jur_map`; priority cells searched genuinely, remainder marked PROVISIONAL-NOT-SEARCHED per D-4.3-G — not blocking)

**Step 1 — Co-1 / Tier 2 / Co-2 pass (first; no exceptions)**

For each jurisdiction: retrieve directly from publication pages using native-language terms — Co-1 (DPO/lived experience), Tier 2 (the ladder's T2, `governance/tier-system.md` §1), and Co-2 (OT professional body CPGs). Do not use general search. Record co1_attempted: true/false per jurisdiction.

Co-2 OT CPG targets by jurisdiction (minimum):

| Jurisdiction | Primary Co-2 targets |

|---|---|

| USA | AOTA — position statements, CPGs, home modification resources |

| GBR | RCOT · RCOTSSH — Housing Adaptations Without Delay; GenHOME project |

| CAN | CAOT — CPGs, housing OT resources |

| AUS | OT Australia — practice standards, position papers |

| IRL | AOTI |

| NZL | OTNZ-WNA |

| SGP | SAOT |

| DEU | DVE |

| CHE | EVS (ErgotherapeutInnen-Verband Schweiz) |

| FRA | ANFE |

| BEL | VVBE / FMBE |

| NLD | Ergotherapie Nederland |

| SWE | FSA |

| NOR | Ergoterapeutene |

| DNK | Ergoterapeutforeningen |

| FIN | Suomen Toimintaterapeuttiliitto |

| JPN | 日本作業療法士協会 (JAOT) |

| KOR | 대한작업치료사협회 (KAOT) |

| CHN | 中国康复医学会作业治疗专业委员会 |

| BRA | COFFITO |

| ESP | APETO / COTOE |

| PRT | ATOP |

| ITA | AITO |

| EU/ISO | COTEC · WFOT |

Co-1 / Tier 2 targets by jurisdiction (minimum — add population-specific orgs from companion networks):

| Jurisdiction | Primary Co-1 / Tier 2 targets |

|---|---|

| USA | DREDF · Disability Rights Advocates · ADAPT · IL movement publications · PVA (mobility) · AFB (vision) |

| GBR | Scope · Disability Rights UK · RNID · RNIB · Leonard Cheshire · Muscular Dystrophy UK · DeafBlind UK |

| CAN | CADS · ARCH Disability Law · DisAbled Women's Network · BCACL · CNIB · CHHA |

| AUS | Physical Disability Australia · Deaf Australia · Vision Australia · Summer Foundation · Blind Citizens Australia |

| IRL | Disability Federation of Ireland · DeafHear · NCBI · Independent Living Movement Ireland |

| NZL | Disabled Persons Assembly NZ · Blind Foundation NZ · Deaf Aotearoa |

| SGP | SgEnable · SADeaf · SAVH · SPD |

| DEU | BAG Selbsthilfe · BVKM · Deutscher Blinden- und Sehbehindertenverband · Bundesverband der Gehörlosen |

| CHE | Pro Infirmis · SZB (Schweizerischer Zentralverein für das Blindenwesen) · SGB-FSS |

| FRA | APF France Handicap · CFPSAA · FNSF · UNISDA |

| BEL | GRIP · Fevlado · Ligue Braille |

| NLD | Ieder(in) · Dovenschap · Bartiméus · Koninklijke Visio |

| SWE | Förbundet Rörelsehindrade · HRF · SDR |

| NOR | Funksjonshemmedes Fellesorganisasjon · Norges Blindeforbund · Norges Døveforbund |

| DNK | DH (Danske Handicaporganisationer) · Danmarks Blindesamfund · Danmarks Døveforbund |

| FIN | Vammaisfoorumi · Näkövammaisliitto · Kuuloliitto |

| JPN | DPI Japan · 日本障害者協議会 · 日本視覚障害者団体連合 · 全日本ろうあ連盟 |

| KOR | 한국장애인단체총연합회 · 한국시각장애인연합회 · 한국농아인협회 |

| CHN | 中国残疾人联合会 (CDPF) · 中国盲人协会 · 中国聋人协会 |

| BRA | FENASP · ABRADEF · Movimento de Vida Independente Brasil |

| ESP | CERMI · ONCE · FIAPAS · Confederación FEDER |

| PRT | INR · APCB · SNRIPD |

| ITA | FISH · ENS · UICI · ANFFAS |

| EU/ISO | Disability Europe / EDF · European Disability Forum (as Tier 2 supranational) |

If a jurisdiction's organisations publish nothing on this slug domain: flag THIN with reason. Do not skip — the attempt must be recorded.

**Step 2a — Statutory standards pass (Tier 6)**

For each jurisdiction, retrieve the primary statutory code. Record tier6_attempted: true per jurisdiction.

| Jurisdiction | Primary statutory standard |

|---|---|

| USA | ADA 2010 Standards; ICC A117.1-2017 (note: ICC is Tier 5, not Tier 6) |

| GBR | Building Regulations Part M (England); Technical Handbooks (Scotland); Technical Guidance (Wales); Part R (NI) |

| CAN | NBC 2020 Part 3.8; provincial building codes (OBC, BCBC); CAN/ASC B651/B652 |

| AUS | NCC 2022 Section D / Livable Housing; AS 1428.1:2021 |

| IRL | Building Regulations Part M:2010; BS 8300 (adopted by reference) |

| NZL | NZS 4121:2001 (Design for access and mobility); NZBC D1 |

| SGP | BCA Accessibility Code 2019 |

| DEU | DIN 18040-1/2/3; Landesbauordnungen |

| CHE | SIA 500:2009 (Hindernisfreies Bauen); Behindertengleichstellungsgesetz |

| FRA | Arrêté du 8 décembre 2014; Code de la Construction (CCH) |

| BEL | Toegankelijkheidsverordening (Flanders); Brussels COBAT Title IV; Walloon Code |

| NLD | NEN 9120:2025; Besluit bouwwerken leefomgeving (Bbl) |

| SWE | BBR / BFS 2024:12; ALM 2 |

| NOR | TEK17; NS 11001-1:2018; NS 11005 |

| DNK | BR18; DS 3028; SBi-anvisning 230 |

| FIN | Accessibility Decree 241/2017; ESKEH protocol |

| JPN | MLIT Barrier-Free Law; Housing Performance Indication System |

| KOR | 편의증진법 시행규칙 별표1; Welfare Facilities Standard |

| CHN | GB 50763-2012; GB/T 37239 |

| BRA | NBR 9050:2020; ABNT NBR 16537:2024 |

| ESP | CTE DB SUA; UNE 41500 series |

| PRT | DL 163/2006; INR acessibilidade guides |

| ITA | DM 236/89; Legge 13/1989; UNI EN 17210 |

| EU | EN 17210:2021; EAA (European Accessibility Act) transpositions |

| ISO | ISO 21542:2021; ISO 23599:2019 (tactile); ISO 9386 (lifts) |

**Step 2b — Beyond-code / Tier 5 pass**

For each jurisdiction, retrieve the primary beyond-code framework if one exists. Record tier5_attempted: true per jurisdiction.

| Jurisdiction | Primary Tier 5 source |

|---|---|

| USA | ICC A117.1-2017; IDeA Center / Wheeled Mobility Database; Kelsey Inclusive Design Standards; ADA Best Practices Tool Kit |

| GBR | BS 8300:2018; Lifetime Homes (Habinteg 2010/2024); Wheelchair Housing Design Guide 3rd ed.; RCOTSS-Housing Adaptations Without Delay 2019; Inclusive Housing Design Guide (Habinteg 2024) |

| CAN | RHFAC v4.2 (Rick Hansen Foundation); CMHC Universal Design Guide; CAN/ASC 2.8:2025 (DAR standard) |

| AUS | Livable Housing Design Guidelines 4th ed. (Silver/Gold); ABCB Voluntary Standard; UNSW Home Modification Clearinghouse |

| IRL | CEUD Building for Everyone series (NDA) |

| NZL | Universal Design guidelines (IHC/CCS Disability Action) |

| SGP | BCA Universal Design Mark; Dementia-Friendly Neighbourhood Design Guide (AIC/CLC) |

| DEU | VDI 6008; nullbarriere.de guidance; KDA publications |

| CHE | SIA 500 commentary; Procap design guides |

| FRA | CEREMA Accessibilité guides |

| BEL | Inter Handboek Toegankelijkheid (Flanders); CAWaB guide (Wallonia) |

| NLD | toegankelijkbouwen.nl (NEN 9120:2025 companion) |

| SWE | Boverket guidance; SPSM (Specialpedagogiska skolmyndigheten) for NDV |

| NOR | Husbanken veiledere; SINTEF accessibility research |

| DNK | SBi-anvisning 230; BUILD (formerly SBi) research |

| FIN | Invalidiliitto ESKEH; Asumisen rahoitus- ja kehittämiskeskus (ARA) |

| JPN | Housing Performance Indication System Elderly Care Grades 1-5; MLIT 建築設計標準 |

| KOR | Seoul Universal Design Guidelines 2022; Ministry of Welfare design guides |

| CHN | 住房城乡建设部 beyond-code guidance |

| BRA | NUTAU/USP APO research; IBDD guides |

| ESP | DALCO criteria; ONCE design guides |

| PRT | INR Acessibilidade e Mobilidade para Todos (280-page guide) |

| ITA | CNR-ICAR publications; CNAPPC guides |

| EU | EIDD Design for All principles; EDF built environment guides |

| ISO | ISO TC 173 (assistive products); ISO 21542:2021 commentary |

**Step 3 — Academic and specialist databases**

> **No database priority implies evidence priority.** Sources found in EN-indexed databases (PubMed, OTseeker) and non-EN databases (J-STAGE, CNKI, RISS, REHADAT, BDTD, OpenEdition) carry identical tier authority. The database list below reflects indexing language coverage, not evidence weight. A Tier 1 study in J-STAGE governs over a Tier 3 study in PubMed.

| Database | Languages | Priority |

|---|---|---|

| PubMed · OTseeker · Consensus · Scholar Gateway · CINAHL | EN | All runs |

| EMBASE · SCOPUS | EN / EU | European-language runs |

| REHADAT | DE | All DE runs; OFS/AT slugs all runs |

| J-STAGE · CiNii | JA | All JA runs |

| CNKI | ZH | All ZH runs |

| RISS | KO | All KO runs |

| BDTD | PT | All PT runs; POE slugs |

| OpenEdition | FR | All FR runs |

| BASE | multi | Multi-language synthesis |

**Step 4 — Citation mining (mandatory — invoke `citation-miner` skill)**  

For every confirmed Tier 1–2 source found in Steps 1–3: invoke `citation-miner`. Do not perform inline — the skill is built and must be used. Backward: mine reference list. Forward: Semantic Scholar Graph API "cited by" (preferred; Scholar Gateway is topical search, not a citation graph — see citation-miner §0/§2). Log backward/forward counts and sources added in BPC `citation_mining` block per citation-miner §4 output format. Complete Steps 1–3 for a slug first, then mine all confirmed Tier 1–2 sources as a batch before writing the LOG.

**Non-English sources found in Steps 1–3 are not DOI-gated for citation-mining purposes.** citation-miner §2's non-DOI sub-protocol (fetch the actual document — browsing the site if you land on an org homepage first — and read its own reference list) applies regardless of language; do not skip citation-mining a source just because it lacks a DOI or isn't in an international index. Conversely, do not expect citation-miner's CrossRef/Semantic-Scholar connector path to *discover* non-English sources on its own — that path is structurally English-dominant (see citation-miner §6a). This skill's native-language search (Step 1–3 above) remains the primary mechanism for genuine non-English discovery; citation-miner mines outward from what this skill already found.

**Step 5 — `db.py log-search` (each query, as it is run; the research-log-manager skill was retired 2026-12-05)**  

Mandatory. Skipping is an error. LOG is blocked until pre-LOG completeness check passes (see below).

Set `disposition` field in search-log entry:
- `INTEGRATED` — if sources were written into BPC Key sources table in this same session
- `PENDING` — if sources were found but BPC Key sources table has not yet been updated
- `DEFERRED` — if sources were found but deliberately held back (state reason)
- `DISCARDED` — if sources retrieved but excluded (state reason)

---

## Pre-LOG Completeness Check (mandatory — executes before every LOG write)

The log must verify all of the following before the batch is captured into a data migration. Any failure is a named BLOCKER — do not write; surface the specific failing condition; user must resolve or explicitly accept the gap.

1\. **Jurisdiction coverage complete** — all 46 jurisdictions present in `jurisdiction_coverage` block with a recorded status (SEARCHED · THIN · NO-DATA · NOT-RUN · PROVISIONAL-NOT-SEARCHED). A jurisdiction with no recorded status = BLOCKER; PROVISIONAL-NOT-SEARCHED is acceptable for non-priority cells (D-4.3-G).

2\. **Co-1 attempted** — `co1_attempted: true` for at least 23 of 46 jurisdictions. Fewer than 23 = BLOCKER. The 23 minimum is a floor; full coverage is the target.

3\. **Tier 5 attempted** — `tier5_attempted: true` for at least 31 of 46 jurisdictions. Fewer than 31 = BLOCKER.

4\. **`best_practice_synthesis` populated** — non-empty `best_practice_synthesis` field in BPC entry. Empty = BLOCKER.

5\. **`native_aliases` populated** — all 14 compendium-backed languages present; AR/HI/ID/SW/BN carry `[UNVERIFIED-TERMS]` pending A.11 compendiums (flagged, not a blocker). A missing compendium-backed language = BLOCKER.

6\. **`citation_mining` recorded** — backward and forward counts present. May be 0 if no Tier 1/2 sources found, but the field must be present with an explanation if 0.

7\. **`co1_pass_summary` populated** — at least one language listed as complete. All `not-run` = BLOCKER.

If all checks pass → write LOG entry with status determined by coverage:

\- All 46 priority jurisdiction cells SEARCHED + all blockers clear → COMPLETE. Any PROVISIONAL-NOT-SEARCHED cell present → PARTIAL (cells named), per D-4.3-G — provisional coverage never reads as COMPLETE.

\- Any jurisdiction NOT-RUN or any blocker accepted by user → PARTIAL (with specific gaps named)

\- Explicitly mark BPC as PROVISIONAL if any P1 gaps remain unresolved.

---

## PICO Framing

Begin with population need and functional outcome (optimal provision first) — not standard values. Standards appear at Step 2 as minimum baseline only. Never anchor on a standard value then seek confirming evidence.

---

## Mid-Session Checkpointing

After each completed step:

```

CHECKPOINT \[YYYY-MM-DD HH:MM] — slug: {slug} — step: {step} — languages complete: {N/14} — jurisdictions complete: {N/24} — sources found: {N}

```

---

## Synthesis

Group findings by concept cluster, not by language or jurisdiction. For each cluster:

**Best-practice judgment (mandatory — complete before LOG):**

\- Most inclusive provision: what most fully removes the barrier for this population?

\- Most targeted provision: what gives greatest dignity, specificity, functional accommodation?

\- Conflict resolution: what maximises inclusion for the most constrained user?

\- Record in BPC `best_practice_synthesis`.

**Concept boundary handling:** Where a warning applies, synthesis for that language opens with the boundary note before findings. Distinguish: (a) genuine empirical divergence; (b) boundary mismatch; (c) regulatory context difference.

**Untranslatable concepts:** Name in native language; explain; do not flatten to English.

**Output format:**

**Consensus findings:** `Finding | Languages confirming | Jurisdictions confirming | Tier`  

**Divergent findings:** `Topic | Lang/Jurisdiction A | Lang/Jurisdiction B | Cause`  

**NO-DATA / THIN:** `Jurisdiction | Language | Reason | Co-1 attempted? | Tier 5 attempted?`  

**Citation mining:** `Source | Direction | New sources added`  

**Source list:** `# | Authors | Year | Title | Journal | Lang | Jurisdiction | Tier | DOI`

**Metadata capture mandate (CO-0006 2026-04-08):** At research time — not at ISW time — record full bibliographic metadata for every confirmed source. Do not defer metadata to downstream stages. For each source in the source list above, the metadata you record IS the BPC Key sources table row. Copy directly into the BPC `### Key sources` table when writing the LOG. Fields required: Authors · Year · Title · Journal/Publisher · DOI/URL · Tier · Lang · Jurisdictions. Missing any field = named gap in LOG output, not a silent omission.

---

## Evidence Hierarchy

**Canonical tier source: `schemas/tier_derivation.py` (derives tier from evidence_type × scope; doctrine SHA `373255e`) + `governance/tier-system.md`.** The inline table below is illustrative and SUPERSEDED where it conflicts with canonical — it predates DR-2026-05-29 (Stage 1.1), which places **systematic reviews / meta-analyses at Tier 2** (the row below still shows Tier 3). Defer to the canonical source; do not re-embed tier definitions here.

| Tier | Type |

|---|---|

| 1 | OT clinical research — intervention-tested; person-environment-occupation |

| Co-1 | Lived experience and participatory design (CRPD Art. 4.3) — co-primary with Tier 1 |

| 2 | Disability-led NGO / DPO / advocacy guidelines |

| Co-2 | OT clinical practice guidelines |

| 3 | Systematic reviews and meta-analyses |

| 4 | International standards with evidence basis |

| 5 | National beyond-code frameworks |

| 6 | Statutory codes — reference baseline only |

Co-1 and Tier 1 are co-primary in authority. Search order: Co-1/Tier 2/Co-2 first (Step 1), then Tier 5 (Step 2b), then Tier 6 (Step 2a), then Tier 3/1 (Step 3). This order is non-negotiable.

---



---

## CO-0005 New Jurisdiction Targets (2026-04-05)

### Co-1 / Tier 2 targets — Tier A new jurisdictions

| Jurisdiction | Primary Co-1 / Tier 2 targets |
|---|---|
| IND | NCPEDP · Disability Rights India · Mobility India · NAB India (vision) · Deaf Way India · CRD India |
| ZAF | Disability SA · NAD South Africa · SANCB · Blind SA · DeafSA |
| MEX | COPARMEX Inclusión · Instituto de Accesibilidad y Diseño Universal Mexico · CONAPRED |
| CHL | SENADIS · Inclusión Chile · Red de Organizaciones de PcD · Teletón (with caution — medical model) |
| CRI | CONAPDIS · ASOPIECR (VIS) · Asociación de Personas con Discapacidad Auditiva de CR |
| IDN | Gerakan Difabel Indonesia · PERTUNI (visual) · GERKATIN (Deaf) · DPO Indonesia |
| BGD | CDD Bangladesh · NFOWD · BPHC |
| NGA | JONAPWD · NBTS · Nigeria Association of the Deaf |
| PHL | KAMPI · National Federation of Disability Organizations · NAD Philippines |
| EGY | Egyptian Society for Supporting People with Disabilities · EFOD |

### Co-1 / Tier 2 targets — Tier B new jurisdictions

| Jurisdiction | Primary Co-1 / Tier 2 targets |
|---|---|
| KEN | APDK · Kenya National Association of the Deaf · Deaf Plus Kenya · Kenya Union of the Blind |
| THA | Disabled Peoples' Organizations Thailand · NAD Thailand · Foundation for the Blind Thailand |
| COL | Consejo Nacional de Discapacidad · Fundación Saldarriaga Concha · Colombia Incluyente · FENASCOL (Deaf) |
| ARG | ANDIS Argentina · REDI · CILSA · Asociación Argentina de Sordos |
| PER | CONADIS Peru · SODIS · Alter Vida · FEVISH (vision) |
| GTM | CONADI Guatemala · Red Nacional de OPcD · AGSOR (Deaf) |
| ECU | CONADIS Ecuador · Federación Nacional de Ciegos del Ecuador · FENASEC (Deaf) |
| URY | Comisión Nacional Honoraria de la Discapacidad · Vida Independiente Uruguay |
| MAR | FNAPH Morocco · UNPH · Union Nationale des Aveugles du Maroc |
| GHA | Ghana Federation of Disability Organisations (GFD) · Ghana Association of the Deaf |
| TZA | CCBRT · Tanzania Association of the Deaf · Blindness Society Tanzania |
| ETH | ECDD · Ethiopian National Association of the Blind · Ethiopian National Association of the Deaf |

### Co-2 OT body targets — new jurisdictions

| Jurisdiction | Primary Co-2 targets |
|---|---|
| IND | All India Occupational Therapists' Association (AIOTA) |
| ZAF | Occupational Therapy Association of South Africa (OTASA) |
| MEX | Asociación Mexicana de Terapia Ocupacional (AMTO) |
| CHL | Colegio de Terapeutas Ocupacionales de Chile (COTOCH) |
| CRI | Asociación Costarricense de Terapia Ocupacional (ACTO-CR) |
| IDN | Ikatan Okupasi Terapis Indonesia (IOTI) |
| BGD | Bangladesh Occupational Therapy Association (BOTA) |
| NGA | Nigerian Institute of Occupational Therapy (NIOT) |
| PHL | Occupational Therapy Association of the Philippines (OTAP) |
| EGY | Egyptian Society of Occupational Therapy (ESOT) |
| KEN | Kenya Occupational Therapy Association |
| THA | Thai Occupational Therapy Association |
| COL | Asociación Colombiana de Terapia Ocupacional (ACTO) |
| ARG | Asociación Argentina de Terapeutas Ocupacionales (AATO) |
| PER | Colegio de Tecnólogos Médicos del Perú (OT division) |
| ECU | Federación Ecuatoriana de Terapeutas Ocupacionales |
| URY | Asociación de Terapeutas Ocupacionales del Uruguay (ATOU) |
| LAC/Global | WFOT LAC regional committee; WFOT Africa regional committee; WFOT Asia-Pacific regional committee |

### Tier 6 statutory standards — new jurisdictions

| Jurisdiction | Primary statutory standard |
|---|---|
| IND | Rights of Persons with Disabilities Act 2016; Harmonised Guidelines and Space Standards 2021 (MoHUA); NBC 2016 Part 12 |
| ZAF | SANS 10400-S:2011 (Facilities for persons with disabilities); National Building Regulations Part S |
| MEX | NMX-R-050-SCFI-2006; CONAVI accessibility guidelines; Reglamento de Construcciones CDMX |
| CHL | DS 50/2015 (Ordenanza General Urbanismo y Construcciones); Ley 20.422 |
| CRI | Ley 7600 (Igualdad de Oportunidades para las Personas con Discapacidad) + Reglamento; INTE C90 series |
| IDN | SNI 03-1746-2000; Peraturan Menteri PUPR No. 14/PRT/M/2017 |
| BGD | Bangladesh National Building Code 2020 (BNBC 2020) — Part 3 Chapter 1 accessibility provisions |
| NGA | National Building Code 2006 accessibility provisions; Federal Ministry of Works standards |
| PHL | Batas Pambansa Blg. 344 (BP 344) + Implementing Rules and Regulations; RA 7277 |
| EGY | Egyptian Code for Accessible Design (ECP 301) |
| KEN | Physical Planning Act + accessibility provisions; Public Health Act |
| THA | Building Control Act + Ministerial Regulation on Disabled Persons' Facilities |
| COL | NTC 4141 (ICONTEC); NTC 4142; NTC 4143; NTC 4279; NTC 4695; Ley 1618/2013 |
| ARG | IRAM 11600 series; Ley 22.431; Ley 24.314 |
| PER | Norma A.120 (Accesibilidad Universal en Edificaciones); Ley 29973 |
| GTM | Decreto 135-96 (Ley de Atención a las Personas con Discapacidad) + Reglamento |
| ECU | NTE INEN 2 239; NTE INEN 2 240; NTE INEN 2 241; NTE INEN 2 293; NTE INEN 2 854; Ley Orgánica de Discapacidades 2012 |
| URY | Ley 18.651 (Protección Integral de Personas con Discapacidad); UNIT 200 series |
| MAR | Code de la Construction (RGAB); Loi 10-03 relative aux personnes handicapées |
| GHA | Ghana Building Regulations 2022 (LI 2465) |
| TZA | Building (Standards) Regulations — accessibility provisions |
| ETH | Building Proclamation accessibility provisions; ECDD design guidelines |

### Tier 5 beyond-code sources — new jurisdictions

| Jurisdiction | Primary Tier 5 source |
|---|---|
| IND | GRIHA accessibility supplement; HUDCO accessible housing guides; NBC 2016 Part 12 commentary |
| ZAF | SABS accessibility design guidance; NDoH Norms and Standards (health facilities) |
| MEX | SEDUVI Mexico City accessible design manual; IMSS accessible facility design |
| CHL | SENADIS Guía de Accesibilidad Universal (2016); Ministerio de Vivienda accessible housing guides |
| CRI | INTECO INTE C90 series; CEPAD guides; UCR research publications |
| IDN | Kemen PUPR universal design companion guidance; DPO Indonesia design advocacy publications |
| BGD | CBR Network Bangladesh housing guidelines; BRAC accessible design resources |
| NGA | JONAPWD design guides; CBR Nigeria network publications |
| PHL | NCDA design standards; Universal Design Center Philippines; AITECH accessible design manuals |
| EGY | NCD Egypt accessible design manual; CAHR research publications |
| KEN | APDK accessible design guides; Kenya Institute of Planners disability inclusion resources |
| THA | Ministry of Social Development and Human Security design guides; Mahidol University rehabilitation research |
| COL | ICONTEC NTC series commentary; Fundación Saldarriaga Concha design publications |
| ARG | ANDIS ministerial guidance; IRAM standards commentary |
| PER | CONADIS Peru design guides; PUCP accessibility research |
| GTM | CONADI accessible design resources; CBR Guatemala publications |
| ECU | CONADIS Ecuador guides; FLACSO Ecuador disability research |
| URY | PRONADIS accessibility guidance; UDELAR Faculty of Architecture research |
| MAR | INH (Institut National d'Hygiène) accessible facility standards; FNAPH advocacy guides |
| GHA | GFD design advocacy publications; KNUST accessibility research |
| TZA | CCBRT housing accessibility programme publications; UDSM research |
| ETH | ECDD design and construction guides; AASTU (Addis Ababa Science & Technology University) research |

### Additional databases — new jurisdictions

| Database | Jurisdictions served | Priority slugs |
|---|---|---|
| African Journals Online (AJOL) | ZA · NG · KE · GH · TZ · ET · MA | All |
| IndMED / NLM India | IN | All |
| LILACS | CO · AR · PE · GT · EC · UY · MX · CL · CR · BR | All |
| EMRO Index Medicus (WHO) | EG · MA | All |
| WPRIM (WHO Western Pacific) | PH · ID | All |
| SciELO (full network) | CO · AR · PE · EC · CL · MX · CR · UY · ES · PT · ZA | All |


---

## Token Rules

\- Batch web searches by language family (Batch A: SV/NO/DA/FI · Batch B: FR/DE/NL · Batch C: ES/PT/IT · Batch D: ZH/JA/KO).

\- EN-jurisdiction pass (US/UK/CA/AU/IE/NZ/SG + ZA/NG/KE/GH/TZ/ET) runs as Batch E.
\- New-language pass (AR/HI/ID/SW/BN) runs as Batch F [UNVERIFIED-TERMS — flag all results].
\- Tier A new-jurisdiction pass (IN/MX/CL/CR/ID/BD/PH/EG) runs as Batch G (within language batches where applicable; explicit pass for Co-1 and Tier 5 targets).
\- Tier B new-jurisdiction pass (KE/TH/CO/AR/PE/GT/EC/UY/MA/GH/TZ/ET) runs as Batch H.

\- Return ≤16 sources total per slug; prioritise by tier then cross-jurisdiction diversity.

\- NO-DATA or THIN after one attempt is not the end of a jurisdiction: log the attempt (R8) and take the next unit `db.py worklist` offers. A unit is done only when the stopping rule in `scripts/db.py` derives it saturated ("stops finding anything new", OD-151), or it stops at the cap, which reads not exhausted.

\- Checkpoints: 1–2 lines, naming both language and jurisdiction counts.
