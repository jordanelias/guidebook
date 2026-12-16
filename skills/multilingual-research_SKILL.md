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

**Axis 2 — Jurisdiction (46):** DE · BE · NO · FR · BR · JP · CA · CH · AU · UK · US · EU · ISO · SG · SE · DK · FI · CN · IE · NZ · KR · ES · NL · IT · IN · ZA · MX · CL · CR · ID · BD · NG · PH · EG · KE · TH · CO · AR · PE · GT · EC · UY · MA · GH · TZ · ET
*(22 added CO-0005 2026-04-05 — Tier A: IN/ZA/MX/CL/CR/ID/BD/NG/PH/EG; Tier B: KE/TH/CO/AR/PE/GT/EC/UY/MA/GH/TZ/ET)*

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

| US | AOTA — position statements, CPGs, home modification resources |

| UK | RCOT · RCOTSSH — Housing Adaptations Without Delay; GenHOME project |

| CA | CAOT — CPGs, housing OT resources |

| AU | OT Australia — practice standards, position papers |

| IE | AOTI |

| NZ | OTNZ-WNA |

| SG | SAOT |

| DE | DVE |

| CH | EVS (ErgotherapeutInnen-Verband Schweiz) |

| FR | ANFE |

| BE | VVBE / FMBE |

| NL | Ergotherapie Nederland |

| SE | FSA |

| NO | Ergoterapeutene |

| DK | Ergoterapeutforeningen |

| FI | Suomen Toimintaterapeuttiliitto |

| JP | 日本作業療法士協会 (JAOT) |

| KR | 대한작업치료사협회 (KAOT) |

| CN | 中国康复医学会作业治疗专业委员会 |

| BR | COFFITO |

| ES | APETO / COTOE |

| PT | ATOP |

| IT | AITO |

| EU/ISO | COTEC · WFOT |

Co-1 / Tier 2 targets by jurisdiction (minimum — add population-specific orgs from companion networks):

| Jurisdiction | Primary Co-1 / Tier 2 targets |

|---|---|

| US | DREDF · Disability Rights Advocates · ADAPT · IL movement publications · PVA (mobility) · AFB (vision) |

| UK | Scope · Disability Rights UK · RNID · RNIB · Leonard Cheshire · Muscular Dystrophy UK · DeafBlind UK |

| CA | CADS · ARCH Disability Law · DisAbled Women's Network · BCACL · CNIB · CHHA |

| AU | Physical Disability Australia · Deaf Australia · Vision Australia · Summer Foundation · Blind Citizens Australia |

| IE | Disability Federation of Ireland · DeafHear · NCBI · Independent Living Movement Ireland |

| NZ | Disabled Persons Assembly NZ · Blind Foundation NZ · Deaf Aotearoa |

| SG | SgEnable · SADeaf · SAVH · SPD |

| DE | BAG Selbsthilfe · BVKM · Deutscher Blinden- und Sehbehindertenverband · Bundesverband der Gehörlosen |

| CH | Pro Infirmis · SZB (Schweizerischer Zentralverein für das Blindenwesen) · SGB-FSS |

| FR | APF France Handicap · CFPSAA · FNSF · UNISDA |

| BE | GRIP · Fevlado · Ligue Braille |

| NL | Ieder(in) · Dovenschap · Bartiméus · Koninklijke Visio |

| SE | Förbundet Rörelsehindrade · HRF · SDR |

| NO | Funksjonshemmedes Fellesorganisasjon · Norges Blindeforbund · Norges Døveforbund |

| DK | DH (Danske Handicaporganisationer) · Danmarks Blindesamfund · Danmarks Døveforbund |

| FI | Vammaisfoorumi · Näkövammaisliitto · Kuuloliitto |

| JP | DPI Japan · 日本障害者協議会 · 日本視覚障害者団体連合 · 全日本ろうあ連盟 |

| KR | 한국장애인단체총연합회 · 한국시각장애인연합회 · 한국농아인협회 |

| CN | 中国残疾人联合会 (CDPF) · 中国盲人协会 · 中国聋人协会 |

| BR | FENASP · ABRADEF · Movimento de Vida Independente Brasil |

| ES | CERMI · ONCE · FIAPAS · Confederación FEDER |

| PT | INR · APCB · SNRIPD |

| IT | FISH · ENS · UICI · ANFFAS |

| EU/ISO | Disability Europe / EDF · European Disability Forum (as Tier 2 supranational) |

If a jurisdiction's organisations publish nothing on this slug domain: flag THIN with reason. Do not skip — the attempt must be recorded.

**Step 2a — Statutory standards pass (Tier 6)**

For each jurisdiction, retrieve the primary statutory code. Record tier6_attempted: true per jurisdiction.

| Jurisdiction | Primary statutory standard |

|---|---|

| US | ADA 2010 Standards; ICC A117.1-2017 (note: ICC is Tier 5, not Tier 6) |

| UK | Building Regulations Part M (England); Technical Handbooks (Scotland); Technical Guidance (Wales); Part R (NI) |

| CA | NBC 2020 Part 3.8; provincial building codes (OBC, BCBC); CAN/ASC B651/B652 |

| AU | NCC 2022 Section D / Livable Housing; AS 1428.1:2021 |

| IE | Building Regulations Part M:2010; BS 8300 (adopted by reference) |

| NZ | NZS 4121:2001 (Design for access and mobility); NZBC D1 |

| SG | BCA Accessibility Code 2019 |

| DE | DIN 18040-1/2/3; Landesbauordnungen |

| CH | SIA 500:2009 (Hindernisfreies Bauen); Behindertengleichstellungsgesetz |

| FR | Arrêté du 8 décembre 2014; Code de la Construction (CCH) |

| BE | Toegankelijkheidsverordening (Flanders); Brussels COBAT Title IV; Walloon Code |

| NL | NEN 9120:2025; Besluit bouwwerken leefomgeving (Bbl) |

| SE | BBR / BFS 2024:12; ALM 2 |

| NO | TEK17; NS 11001-1:2018; NS 11005 |

| DK | BR18; DS 3028; SBi-anvisning 230 |

| FI | Accessibility Decree 241/2017; ESKEH protocol |

| JP | MLIT Barrier-Free Law; Housing Performance Indication System |

| KR | 편의증진법 시행규칙 별표1; Welfare Facilities Standard |

| CN | GB 50763-2012; GB/T 37239 |

| BR | NBR 9050:2020; ABNT NBR 16537:2024 |

| ES | CTE DB SUA; UNE 41500 series |

| PT | DL 163/2006; INR acessibilidade guides |

| IT | DM 236/89; Legge 13/1989; UNI EN 17210 |

| EU | EN 17210:2021; EAA (European Accessibility Act) transpositions |

| ISO | ISO 21542:2021; ISO 23599:2019 (tactile); ISO 9386 (lifts) |

**Step 2b — Beyond-code / Tier 5 pass**

For each jurisdiction, retrieve the primary beyond-code framework if one exists. Record tier5_attempted: true per jurisdiction.

| Jurisdiction | Primary Tier 5 source |

|---|---|

| US | ICC A117.1-2017; IDeA Center / Wheeled Mobility Database; Kelsey Inclusive Design Standards; ADA Best Practices Tool Kit |

| UK | BS 8300:2018; Lifetime Homes (Habinteg 2010/2024); Wheelchair Housing Design Guide 3rd ed.; RCOTSS-Housing Adaptations Without Delay 2019; Inclusive Housing Design Guide (Habinteg 2024) |

| CA | RHFAC v4.2 (Rick Hansen Foundation); CMHC Universal Design Guide; CAN/ASC 2.8:2025 (DAR standard) |

| AU | Livable Housing Design Guidelines 4th ed. (Silver/Gold); ABCB Voluntary Standard; UNSW Home Modification Clearinghouse |

| IE | CEUD Building for Everyone series (NDA) |

| NZ | Universal Design guidelines (IHC/CCS Disability Action) |

| SG | BCA Universal Design Mark; Dementia-Friendly Neighbourhood Design Guide (AIC/CLC) |

| DE | VDI 6008; nullbarriere.de guidance; KDA publications |

| CH | SIA 500 commentary; Procap design guides |

| FR | CEREMA Accessibilité guides |

| BE | Inter Handboek Toegankelijkheid (Flanders); CAWaB guide (Wallonia) |

| NL | toegankelijkbouwen.nl (NEN 9120:2025 companion) |

| SE | Boverket guidance; SPSM (Specialpedagogiska skolmyndigheten) for NDV |

| NO | Husbanken veiledere; SINTEF accessibility research |

| DK | SBi-anvisning 230; BUILD (formerly SBi) research |

| FI | Invalidiliitto ESKEH; Asumisen rahoitus- ja kehittämiskeskus (ARA) |

| JP | Housing Performance Indication System Elderly Care Grades 1-5; MLIT 建築設計標準 |

| KR | Seoul Universal Design Guidelines 2022; Ministry of Welfare design guides |

| CN | 住房城乡建设部 beyond-code guidance |

| BR | NUTAU/USP APO research; IBDD guides |

| ES | DALCO criteria; ONCE design guides |

| PT | INR Acessibilidade e Mobilidade para Todos (280-page guide) |

| IT | CNR-ICAR publications; CNAPPC guides |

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
| IN | NCPEDP · Disability Rights India · Mobility India · NAB India (vision) · Deaf Way India · CRD India |
| ZA | Disability SA · NAD South Africa · SANCB · Blind SA · DeafSA |
| MX | COPARMEX Inclusión · Instituto de Accesibilidad y Diseño Universal Mexico · CONAPRED |
| CL | SENADIS · Inclusión Chile · Red de Organizaciones de PcD · Teletón (with caution — medical model) |
| CR | CONAPDIS · ASOPIECR (VIS) · Asociación de Personas con Discapacidad Auditiva de CR |
| ID | Gerakan Difabel Indonesia · PERTUNI (visual) · GERKATIN (Deaf) · DPO Indonesia |
| BD | CDD Bangladesh · NFOWD · BPHC |
| NG | JONAPWD · NBTS · Nigeria Association of the Deaf |
| PH | KAMPI · National Federation of Disability Organizations · NAD Philippines |
| EG | Egyptian Society for Supporting People with Disabilities · EFOD |

### Co-1 / Tier 2 targets — Tier B new jurisdictions

| Jurisdiction | Primary Co-1 / Tier 2 targets |
|---|---|
| KE | APDK · Kenya National Association of the Deaf · Deaf Plus Kenya · Kenya Union of the Blind |
| TH | Disabled Peoples' Organizations Thailand · NAD Thailand · Foundation for the Blind Thailand |
| CO | Consejo Nacional de Discapacidad · Fundación Saldarriaga Concha · Colombia Incluyente · FENASCOL (Deaf) |
| AR | ANDIS Argentina · REDI · CILSA · Asociación Argentina de Sordos |
| PE | CONADIS Peru · SODIS · Alter Vida · FEVISH (vision) |
| GT | CONADI Guatemala · Red Nacional de OPcD · AGSOR (Deaf) |
| EC | CONADIS Ecuador · Federación Nacional de Ciegos del Ecuador · FENASEC (Deaf) |
| UY | Comisión Nacional Honoraria de la Discapacidad · Vida Independiente Uruguay |
| MA | FNAPH Morocco · UNPH · Union Nationale des Aveugles du Maroc |
| GH | Ghana Federation of Disability Organisations (GFD) · Ghana Association of the Deaf |
| TZ | CCBRT · Tanzania Association of the Deaf · Blindness Society Tanzania |
| ET | ECDD · Ethiopian National Association of the Blind · Ethiopian National Association of the Deaf |

### Co-2 OT body targets — new jurisdictions

| Jurisdiction | Primary Co-2 targets |
|---|---|
| IN | All India Occupational Therapists' Association (AIOTA) |
| ZA | Occupational Therapy Association of South Africa (OTASA) |
| MX | Asociación Mexicana de Terapia Ocupacional (AMTO) |
| CL | Colegio de Terapeutas Ocupacionales de Chile (COTOCH) |
| CR | Asociación Costarricense de Terapia Ocupacional (ACTO-CR) |
| ID | Ikatan Okupasi Terapis Indonesia (IOTI) |
| BD | Bangladesh Occupational Therapy Association (BOTA) |
| NG | Nigerian Institute of Occupational Therapy (NIOT) |
| PH | Occupational Therapy Association of the Philippines (OTAP) |
| EG | Egyptian Society of Occupational Therapy (ESOT) |
| KE | Kenya Occupational Therapy Association |
| TH | Thai Occupational Therapy Association |
| CO | Asociación Colombiana de Terapia Ocupacional (ACTO) |
| AR | Asociación Argentina de Terapeutas Ocupacionales (AATO) |
| PE | Colegio de Tecnólogos Médicos del Perú (OT division) |
| EC | Federación Ecuatoriana de Terapeutas Ocupacionales |
| UY | Asociación de Terapeutas Ocupacionales del Uruguay (ATOU) |
| LAC/Global | WFOT LAC regional committee; WFOT Africa regional committee; WFOT Asia-Pacific regional committee |

### Tier 6 statutory standards — new jurisdictions

| Jurisdiction | Primary statutory standard |
|---|---|
| IN | Rights of Persons with Disabilities Act 2016; Harmonised Guidelines and Space Standards 2021 (MoHUA); NBC 2016 Part 12 |
| ZA | SANS 10400-S:2011 (Facilities for persons with disabilities); National Building Regulations Part S |
| MX | NMX-R-050-SCFI-2006; CONAVI accessibility guidelines; Reglamento de Construcciones CDMX |
| CL | DS 50/2015 (Ordenanza General Urbanismo y Construcciones); Ley 20.422 |
| CR | Ley 7600 (Igualdad de Oportunidades para las Personas con Discapacidad) + Reglamento; INTE C90 series |
| ID | SNI 03-1746-2000; Peraturan Menteri PUPR No. 14/PRT/M/2017 |
| BD | Bangladesh National Building Code 2020 (BNBC 2020) — Part 3 Chapter 1 accessibility provisions |
| NG | National Building Code 2006 accessibility provisions; Federal Ministry of Works standards |
| PH | Batas Pambansa Blg. 344 (BP 344) + Implementing Rules and Regulations; RA 7277 |
| EG | Egyptian Code for Accessible Design (ECP 301) |
| KE | Physical Planning Act + accessibility provisions; Public Health Act |
| TH | Building Control Act + Ministerial Regulation on Disabled Persons' Facilities |
| CO | NTC 4141 (ICONTEC); NTC 4142; NTC 4143; NTC 4279; NTC 4695; Ley 1618/2013 |
| AR | IRAM 11600 series; Ley 22.431; Ley 24.314 |
| PE | Norma A.120 (Accesibilidad Universal en Edificaciones); Ley 29973 |
| GT | Decreto 135-96 (Ley de Atención a las Personas con Discapacidad) + Reglamento |
| EC | NTE INEN 2 239; NTE INEN 2 240; NTE INEN 2 241; NTE INEN 2 293; NTE INEN 2 854; Ley Orgánica de Discapacidades 2012 |
| UY | Ley 18.651 (Protección Integral de Personas con Discapacidad); UNIT 200 series |
| MA | Code de la Construction (RGAB); Loi 10-03 relative aux personnes handicapées |
| GH | Ghana Building Regulations 2022 (LI 2465) |
| TZ | Building (Standards) Regulations — accessibility provisions |
| ET | Building Proclamation accessibility provisions; ECDD design guidelines |

### Tier 5 beyond-code sources — new jurisdictions

| Jurisdiction | Primary Tier 5 source |
|---|---|
| IN | GRIHA accessibility supplement; HUDCO accessible housing guides; NBC 2016 Part 12 commentary |
| ZA | SABS accessibility design guidance; NDoH Norms and Standards (health facilities) |
| MX | SEDUVI Mexico City accessible design manual; IMSS accessible facility design |
| CL | SENADIS Guía de Accesibilidad Universal (2016); Ministerio de Vivienda accessible housing guides |
| CR | INTECO INTE C90 series; CEPAD guides; UCR research publications |
| ID | Kemen PUPR universal design companion guidance; DPO Indonesia design advocacy publications |
| BD | CBR Network Bangladesh housing guidelines; BRAC accessible design resources |
| NG | JONAPWD design guides; CBR Nigeria network publications |
| PH | NCDA design standards; Universal Design Center Philippines; AITECH accessible design manuals |
| EG | NCD Egypt accessible design manual; CAHR research publications |
| KE | APDK accessible design guides; Kenya Institute of Planners disability inclusion resources |
| TH | Ministry of Social Development and Human Security design guides; Mahidol University rehabilitation research |
| CO | ICONTEC NTC series commentary; Fundación Saldarriaga Concha design publications |
| AR | ANDIS ministerial guidance; IRAM standards commentary |
| PE | CONADIS Peru design guides; PUCP accessibility research |
| GT | CONADI accessible design resources; CBR Guatemala publications |
| EC | CONADIS Ecuador guides; FLACSO Ecuador disability research |
| UY | PRONADIS accessibility guidance; UDELAR Faculty of Architecture research |
| MA | INH (Institut National d'Hygiène) accessible facility standards; FNAPH advocacy guides |
| GH | GFD design advocacy publications; KNUST accessibility research |
| TZ | CCBRT housing accessibility programme publications; UDSM research |
| ET | ECDD design and construction guides; AASTU (Addis Ababa Science & Technology University) research |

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
