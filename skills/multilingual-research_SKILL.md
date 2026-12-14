---
name: multilingual-research
description: >
  The research stage's search method: search a topic across the language and jurisdiction pairs the
  scope owes, in each language's own attested vocabulary, Co-1 / Tier 2 / Co-2 first; or bottom-up by
  function (an ICF activity, a functional constraint, a setting); or in to an open gap. Every query is
  logged as a row. ALWAYS use when researching an accessibility topic, finding international evidence,
  searching a jurisdiction's organisations, codes or frameworks, filling unsearched pairs, searching
  the occupational-therapy literature by task, or searching to close an evidence gap. Trigger on:
  "research", "find evidence", "what does the literature say", "international standards", "find
  studies on", "search in <language>", "bottom-up search", "functional deficit", "search by function",
  "ICF search", "close evidence gap", "sweep gaps", "gap-driven mining". It searches and logs; it
  admits nothing (the evidence stage does) and writes no synthesis.
---
**What this is.** Stage 2 of `run-pipeline` (research), as a method: where to look, in what order, in whose words,
and what row each act leaves. The law is `governance/research-contract.yaml` (rules `R1` to `R17`, injected at
session start); `run-pipeline` section 2 says which verb writes what; `python3 scripts/db.py <verb> --help` is the one
home of a verb's flags and vocabularies. This file names no count: derive every figure from the database.

**What it does not do.** It admits no source (evidence stage: `R9`, `R10`, `add-source`, `run-pipeline` section 3),
judges no lens (judgment stage) and writes no synthesis. Judged synthesis text is authored only by a model at the
Opus-class-or-above floor (`CLAUDE.md` section 6; the contract criterion `opus-routing`), and a determination is
computed by `scripts/assess/assess_cell.py`, never written. A search session below that floor searches, logs and stops.

**Never from memory.** No author, title, year, edition or figure is written from recall: fetch, persist with
`scripts/research/retrieval_log.py`, then write from the payload. No search term is generated or back-translated
(`R11`). The original stays in its cell beside any translation (`request-translation`, `record-translation`;
`run-pipeline` section 3). Every author of a co-produced work is kept: Co-1 is co-primary with T1
(`governance/tier-system.md`), and its co-producers are the evidence.

## Before searching

1. **What is owed.** Scope is a set of pairs, a jurisdiction with its language, never a list in this file:
   `v_research_scope` holds every pair not recorded scoped-out in `lang_jur_map.scope_status`. For a topic,
   `python3 scripts/db.py coverage --slug <slug>` prints the pairs searched and the pairs still unsearched; per
   parameter, read `v_coverage_parameter_via_admission`; `v_coverage_priority` orders what is unsearched. A language
   and a jurisdiction are separate facts: English reaches several jurisdictions and each is searched and logged as
   its own pair, and one jurisdiction may owe more than one language. A language pass does not discharge a
   jurisdiction.
2. **What can be logged.** `log-search --jurisdiction` takes a code `base_jurisdictions` holds (`add-jurisdiction`
   admits one) and `--language` a language `lang_jur_map` holds (a new one is a doctrine change:
   `add-lang-jur-pair --approval-ref`). A pair outside the scope is still logged and is counted apart.
3. **In whose words (`R11`).** The search terms of a language are the forms `term_aliases` holds for it, read with
   their `form_id` and `attestation`:

   ```
   python3 -I -c "import sqlite3,sys; c=sqlite3.connect('file:data/guidebook.db?mode=ro',uri=True); [print(r) for r in c.execute('select a.form_id, t.term_id, t.canonical_en, a.alias, a.jurisdiction, a.attestation from term_aliases a join terms t using(term_id) where lower(a.language)=lower(?) order by t.term_id', (sys.argv[1],))]" DE
   ```

   A form whose `attestation` is `model_seed`, `owner_supplied` or `unrecorded` is a search aid and never vocabulary; a
   form is attested only by the source that uses it (`v_attested_term_forms`). Name the forms a query fired with
   `log-search --form-id` (repeatable). A phrase met in a source is harvested as the source wrote it (`observe-term`,
   with its persisted quote) and adjudicated at judgment; a concept another language cuts differently keeps its
   native word and is never flattened to the nearest English term. Where a language has no form for the concept, say
   so in the search's findings note and search with the source-language words you can attest, not with a translation
   of your own.
4. **Frame on need and function, not on a code value.** Start from who is served and what they do (the lenses:
   identity, access need, ICF; codes and names, `R4`), and name the lens a search covered with `log-search
   --identity`, `--needs` or `--icf`. A statutory figure is a baseline read at Step 3; it never frames the query, and
   a search that begins from a code value and looks for agreement is anchoring. Current editions only.

## The search, in order

**Step 1 — Co-1 / Tier 2 / Co-2 pass (first; no exceptions).** This is `R1`, and it is the only order the contract
rules. For each pair, go to the publication pages of the organisations themselves, in the language of the pair, before
any index:
- **Co-1:** disability-led and lived-experience work, and participatory research; co-primary with T1 under CRPD
  Article 4.3.
- **Tier 2:** in this pass, a named organisation's evidence-based standard or guideline (stream (b) of
  `governance/tier-system.md` section 1; systematic reviews, the other stream, are found at Step 2). A disability
  organisation's publication that restates a norm's values is filed here, not as Co-1 (owner, 2026-12-07).
- **Co-2:** an occupational-therapy professional body's practice guideline.
Log each query with `--target-evidence-type` set to what it sought (the column's own CHECK holds the values). An
organisation that publishes nothing on the topic is a result: log the search with zero found and its
`--absence-class`. Where no Co-1 or Co-2 search applies to the batch at all, `R1` accepts a search whose findings note
carries the text CO1-NOT-APPLICABLE: followed by the reason; nothing else waives it. The lead tables at the end of
this file say where to start looking.

**Step 2 — academic and specialist indexes.** Primary research and reviews, in the indexes of the pair's language as
well as the English ones (table below). **An index is not a tier**: a peer-reviewed study in a national index carries
the same authority as one in PubMed, and non-English peer-reviewed work is academic, never grey (`R5`). An index that
chains every term with AND returns nothing for a long query: split it before concluding absence (`R14`).

**Step 3 — frameworks and codes.** The national beyond-code framework and the statutory code of the pair, current
edition, read as baselines. A code or standard worth returning to is a lead, filed with `add-code-lead` (`R12`); its
figures are extracted only from the retrieved text, at judgment.

**Step 4 — citation mining.** Every confirmed anchor is mined backward and forward by `citation-miner` (`R2`); do not
do it inline here. A source with no DOI, in any language, is mined from its own reference list.

## What each act leaves

- **A query:** one `log-search` row, written before screening, with `--prior-expectation` written before the query is
  run (`R8`), its language and jurisdiction, and `--result-artefact` for a persisted result payload. A search run
  through a connector (PubMed, Consensus, Scholar Gateway) leaves no line on the harness ledger and still owes its row.
- **Nothing found:** the row is kept, with `--absence-class` (`R14`: query shape, wrong index, or genuine absence).
  A zero-yield search is a completed unit of work.
- **Not searched:** `--deferred-reason`, for a search put off on purpose or a request that returned no result list.
  It never carries a finding (`R6`); what a search found goes in `--findings-note`.
- **Something found, not admitted:** `add-candidate` with where it surfaced (`R7`), re-described from the source when
  it is resolved (`R15`); a lead to fetch later, `add-locator`. Failure, harm and inadequacy are findings in their own
  right (`--harm-finding`).
- **Something to admit:** the evidence stage, after the DOI pre-check and re-retrieval (`R9`, `R10`), with the search
  behind it linked (`R17`: `log-search --admitted-ref-id`, or `link-admission`).
- **Tier is derived, not typed:** from `evidence_type` and `scope` by `schemas/tier_derivation.py`.

Search intensity: the owner asked on 2026-11-28 for many more logged searches per run. No cap on searches or sources
is set here.

## Indexes by language

The index named is where the language's literature is listed, not a ranking.

| Index | Reach |
|---|---|
| PubMed · OTseeker · Consensus · Scholar Gateway · CINAHL | English-indexed; every run |
| EMBASE · SCOPUS | European-language work |
| REHADAT | German; assistive technology |
| J-STAGE · CiNii | Japanese |
| CNKI | Chinese |
| RISS | Korean |
| BDTD · SciELO · LILACS | Portuguese and Spanish; Latin America |
| OpenEdition | French |
| African Journals Online | African jurisdictions |
| IndMED | India |
| EMRO Index Medicus · WPRIM | WHO regional indexes |
| BASE | multilingual repositories |

## Searching by function (bottom-up)

Occupational-therapy literature is indexed by task and functional limitation, a finer grain than a population, so a
search framed on a group misses intervention studies framed on a task. This route runs the other way and is logged
the same way, with the ICF lens it covered (`log-search --icf`).

- **The unit is a scenario:** an ICF activity code, a functional constraint and a setting (transferring oneself, with
  hemiplegia, in a bathroom). Take the code and its name from `base_icf` (`python3 scripts/db.py icf-glossary`),
  never from a list typed here; the activities and participation codes (`d`) are the ones a designer can specify
  something for.
- **Filter:** keep a study only if it states something a designer could build: a dimension, a clearance, a fixture, a
  layout, a modification. For a device, the finding is the space it needs (clear floor area, reinforcement, power,
  storage), not the device.
- **Where:** the intervention indexes (OTseeker, PubMed, CINAHL), the practice guidelines and home-modification
  resources of the professional bodies (the Co-2 leads below), and the assistive-technology databases. Then check, in
  the languages where the practice tradition is strong for the task, whether the same specification appears.
- **Compound and whole-task scenarios.** Where two constraints co-occur, search each alone and then the pair: the
  interaction is not the sum. Where a task is a sequence (a morning routine), search the task by name as well as its
  constituent codes: adjacency and sequence appear only at that level. Where nothing addresses the combination,
  record the absence (`--absence-class`); the project's own reasoning about an interaction is not Co-2 and not
  evidence, and a relationship with no source is a gap (`add-gap`).
- **No group is assigned at collection.** What the source says is harvested as written (`observe-term`); which
  identities, needs and ICF codes a figure serves is judged at judgment (`run-pipeline` section 4), and an
  interaction between parameters or groups is a synthesis row (`connection-discovery`,
  `cross-population-conflict-mapper`).
- **Stop** a setting after several consecutive scenarios return nothing new, and log each of them.

## Searching in to a gap

A gap is a row of `gaps` that says what is missing; this route starts from the gap instead of from a topic or a
source. `citation-miner` mines out from a confirmed source; this searches in to a shortfall that has no anchor. They
are not substitutes.

1. **Queue.** `python3 scripts/db.py unmined-gaps [--priority P1]` lists open gaps with their addressability and their
   latest recorded pass. Whether a gap can be closed by searching at all is `gaps.mining_addressability`
   (`update-gap-addressability`; the column's CHECK holds the values): a gap about tooling or a decision is not.
2. **Subject.** Read what the gap is about from its typed columns through `v_gap_subject` (parameter, lens,
   jurisdiction, language), never by parsing its description. A gap with no typed subject gets one when it is filed
   (`add-gap` and its subject flags).
3. **Search** as above, in the pair and lens the gap names, Step 1 first, and name the gap on every search:
   `log-search --gap-id`. Lived-experience and design literature is not in the biomedical indexes: a Co-1 gap is
   searched at the organisations and in Scholar Gateway, and PubMed is no substitute. Where a needed index or
   connector is unavailable, the search was not run: log it with `--deferred-reason`, never as nothing found.
4. **Depth 1.** What is found is staged (`add-candidate`) or admitted through the evidence stage; its own citation
   network is handed to `citation-miner`, not mined in this pass (`R2`).
5. **Record the pass:** `add-gap-mining`, once per gap attempted (`--help` prints the outcomes and methods, each the
   column's CHECK). An unverified candidate stays a candidate; it is never admitted because a search returned it.
6. **Close** only when admitted, verified evidence answers the claim the gap names, with its population match graded
   `EXACT` or `PARTIAL` (`add-population-match`, `R13`): `close-gap`, whose `--help` says what each resolution kind must
   point at. Evidence about the topic is not evidence for the claim. Lived-experience evidence accumulates; one find
   narrows a Co-1 gap and rarely closes it. The contract criterion `adversarial-fields-complete` and
   `scripts/audit/gap_mining_audit.py` also ask, before a closure by evidence, for four columns of `gaps`
   (`falsification_condition`, `confidence_interval`, `shift_conditions`, `named_dissenter`), and no `db.py` verb
   writes them: that is a tooling gap to file (`add-gap`, `CLAUDE.md` rule 10), never a reason for hand SQL.
7. A pass that found nothing leaves the gap open; it is worth searching again only for literature published since.

## Leads: where to start looking, by jurisdiction

**These tables are search aids carried over from the prior version, typed from memory and never verified.** They say
where to look, not what exists. Never copy a name, an edition or a number from them into a source, an alias or a
lead: write those from the fetched page. An organisation or standard that cannot be found is a logged search with
zero found, not an error in the search. A row for a jurisdiction `base_jurisdictions` does not hold cannot be logged
until the jurisdiction is admitted. Being listed here puts nothing in scope: scope is `v_research_scope`.

### Disability-led organisations (Step 1: Co-1, and Tier 2 where the publication is a guideline or restates a norm)

| Jurisdiction | Where to look |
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

### Occupational-therapy professional bodies (Step 1: Co-2)

| Jurisdiction | Where to look |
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

### Beyond-code frameworks (Step 3)

| Jurisdiction | Where to look |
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

### Statutory codes and standards (Step 3; editions as last typed, confirm the current one)

| Jurisdiction | Where to look |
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
