# Slice s3c-standards-3

Reader slice: `references/project-standards.md` lines 6388 (start of the OD-45 entry, which straddles 6401) to 9501 (end of file), and `references/owner-notes/2026-08-27-architecture-note.md` (the only file in `references/owner-notes/`). Every line in that range was read. Paths below are relative to the repository root; `PS` = `references/project-standards.md`, `ON` = `references/owner-notes/2026-08-27-architecture-note.md`. Senses outside the slice were found with `git grep` and the read-only database. Each block says whether a ruling in this range **redefines**, **narrows** or **retires** a sense used elsewhere.

### TOKEN: item   (variants: items, evidence item, judgment item, `items` table, `v_item_provenance`, "one item per PR", "items A and B", `[A-Z]-NN`)
- type: homonym
- senses:
  1. evidence item = the source | "the evidence item is the SOURCE; the judgment item is the extracted, tiered value" | ON:24 | authority: owner adoption 2026-08-27 (item #2) | live (scripts/db.py:11956 "Record ONE judgment item")
  2. building element (the `items` table) | "`base.building` (elements) | `items` | 93" | ON:141 | authority: schema of 2026-08-27, since dropped | retired (the layer was dropped by `drop_item_layer_cluster`), but `v_item_provenance` is still in sqlite_master
  3. one piece of evidence / one source's figure in a tier | "tier 1 item convergence is more significant than tier 4 item convergence" | PS:6648 | authority: owner statement 2026-11-14 | live (owner's words)
  4. a remediation task | "we will stack branches into single PR instead of one item per PR" | PS:7578 | authority: owner instruction 2026-11-15 | live
  5. an entry on an approval list | "approve A and B all; reject C4; D1 retire" / "items A1 to A5 and B1 to B10 of the approval list" | PS:8657, PS:8665 | authority: owner 2026-11-26 | live
  6. a clause or figure judged one at a time | "the document's stated audience judged per item by context" | PS:7993 | authority: OD-47, ratified 2026-11-19 | live
- self-flagged: no (CLAUDE.md §7 warns about `[A-Z]-NN` item codes only)
- confusion risk: high | a reader who knows CLAUDE.md's "item layer is gone" can read "judgment item" or "per item" as a deleted container, or treat an owner's "tier 1 item" as a prior-version code.
- confidence: high | every sense quoted; the live code sense checked in scripts/db.py.
- ruling in range: none retires the word; owner uses it in four new senses (3 to 6) after the layer was deleted.

### TOKEN: determination   (variants: determine, determining, element-level determination, `determination_gates`, `v_determination_provenance`, `v_open_determination_gates`, `determinations_resting_on`, "best-practice determination")
- type: scope-drift
- senses:
  1. a verdict, to be avoided | "remember that we are showing data, not determining" | PS:6783 | authority: owner 2026-11-14 | superseded as to the stage name by sense 2
  2. identifying the ideal and grading its evidence | "determination means to determine the ideal within the context of all evidence factors and consequently what to choose and how to grade quality of evidence for it" | PS:7212 | authority: owner 2026-11-14 | live
  3. the stage's product should be called "specification", not "determination" | "the noun for what the specification stage writes is "specification", not "determination"" | PS:7232 | authority: owner 2026-11-14 ("stage tools should match the actual name of the stage", PS:7230); reading [ASSUMPTION] | live, not applied (`determination_gates` and two views still exist)
  4. element-level determination with no value column | "an element-level determination lists the provisions an element should carry; a provision is not a parameter" | PS:6637 | authority: OD-56 owner answer 2026-11-14 | live
  5. the scope of a determination (universal / population specific / individual) | "the chain runs scope of a determination (universal, population specific, individual) → the groups it is stated for" | PS:9104 | authority: recorder's reading of owner 2026-11-28 | live
- self-flagged: yes | "the tension recorded between them and "showing data, not determining" is resolved by this definition" PS:7214
- confusion risk: high | the same word names the act, a cell with a value, an element-level row that holds no value, and objects the owner said should be renamed; a session can mint a fifth "determination_*" name against PS:7239.
- confidence: high | quotes read; schema object names checked in sqlite_master.
- ruling in range: redefines (sense 2) and narrows the stage noun (sense 3).

### TOKEN: specification   (variants: specifications table, specification stage, "ramp specification draft", Part-4 specification)
- type: scope-drift
- senses:
  1. the stage and its output | "Settles the word question ... in favour of "specification" for the stage's output and tools" | PS:7234 | authority: owner 2026-11-14 | live
  2. a test page, not a finding | "Treat this ramp specification draft as provisional only, ie it was only a test case to help find more rules." | PS:9483 | authority: owner 2026-12-04 | live
  3. browsing filters "specifications" by lens | "our project filters specifications based on three approaches" | PS:8412 | authority: owner 2026-11-22 | live
- self-flagged: no
- confusion risk: medium | a rendered draft page called a "specification" can be taken for a stage row that may be emitted (PS:9494 forbids it).
- confidence: medium | senses differ in object (row, page) rather than in definition.
- ruling in range: redefines the stage's output noun (from "determination").

### TOKEN: best practice   (variants: best, ideal, most accommodating, `best_practice_synthesis`, `v_best_practice`, "best practice as currently known")
- type: synonym-split (and retired-live)
- senses:
  1. the most accommodating identified value | "best practice is the best/most forgiving/etc of all values/approaches for a given term" | PS:6707 | authority: owner 2026-11-13/14 | live
  2. three words, one meaning | "my definition of best practice IS the same as ideal IS the same as most accommodating" | PS:6747 | authority: owner 2026-11-14 | live
  3. the maximum in accommodation order | "the best (ideal, most accommodating) figure is therefore the maximum in accommodation order" | PS:6891 | authority: recorder [ASSUMPTION], carried into U4 PS:7874 | live
  4. ranked rungs (retired-live) | "**Ideal → Best Practice → Acceptable → Minimum**" | skills/prose-style-checker_SKILL.md:53 | authority: prose register, declared stale by OD-60 (PS:7310) | retired-live
  5. selected by the evidence hierarchy (superseded) | "best practice for the guidebook is determined by the evidence hierarchy" | PS:7887 (quoting DR-2026-05-24) | authority: superseded by the Unification 2026-11-14 | superseded
- self-flagged: yes | "this makes any passage that ranks "ideal" and "best practice" as different rungs ... a conflict" PS:6749
- confusion risk: high | the live prose-register skill still ranks ideal above best practice and keeps "Acceptable", which the owner ruled "isn't relevant as that's a value judgment" (PS:6783).
- confidence: high | prose-style-checker lines confirmed by git grep.
- ruling in range: redefines; OD-62 keeps the name (no rename, PS:8009).

### TOKEN: most common practice   (variants: most common, mode, convergence)
- type: synonym-split
- senses:
  1. where values come together | "convergence is not evidence of best practice but most common practice" | PS:6652 | authority: owner 2026-11-14 | live
  2. the mode | "*most common* is the mode (the value or cluster where values come together ...)" | PS:6803 | authority: recorder [ASSUMPTION] on owner's "we just have minimum, mode, median, maximum" | live
- self-flagged: yes | "best practice =/= most common or agreed upon" (cited PS:6575)
- confusion risk: medium | "mode" in statistics is one value, while the ledger's "most common" can be a cluster within a 2% band; a reader may compute a strict mode.
- confidence: medium | the mode reading is the recorder's.
- ruling in range: introduces.

### TOKEN: minimum   (variants: floor, code floor, minimum comparator word, "Minimum" rung, `code_floor_only`)
- type: scope-drift
- senses:
  1. the code floor | "*floor* (the code floor: the lowest value the regulatory stratum requires)" | PS:6767 | authority: recorder reading of owner 2026-11-14 | live
  2. code stratum unless none | "minimum is code stratum unless there is no code data" | PS:6819 | authority: owner 2026-11-14 | live
  3. least accommodating, not numerically lowest | "the minimum in some contexts may be the highest allowable number in absolute terms" | PS:6889 | authority: owner 2026-11-14; withdraws the numeric reading of PS:6821 (PS:6893) | live
  4. a bound word mapped to a comparator | ""minimum" (and "at least") a floor, `>=`" | PS:6687 | authority: recorder [ASSUMPTION] | live
  5. a prose rung | "Ideal → Best Practice → Acceptable → Minimum" | skills/prose-style-checker_SKILL.md:53 | authority: stale register (OD-60) | retired-live
- self-flagged: yes | "[CORRECTION: ... That reading counted the minimum numerically." PS:6893
- confusion risk: high | for a lower-is-better parameter the "minimum" is the highest number; taking `MIN()` or reading a source's word "minimum" as the guidebook's minimum gives the opposite figure.
- confidence: high | all quoted.
- ruling in range: redefines (sense 3), narrows the scope (sense 2).

### TOKEN: code   (variants: code value, code stratum, code floor, regulatory stratum, `evidence_type='code'`, "code side", code-compliance status; also identifier codes)
- type: scope-drift
- senses:
  1. T6 statutory code only | ""code" is T6, the statutory code; "tier 4 is above jurisdiction code"" | PS:6947 | authority: recorder reading of owner proposal 2026-11-14 | live
  2. code stratum = T4 to T6 | "the stratum stays T4–T6, T4 carrying ◐ and T5 and T6 ○" | PS:6976 | authority: recorder [ASSUMPTION] | live
  3. T4 as the code side of the harm test | "T4 is the code side of "if so, research wins. if no, code wins"" | PS:8791 | authority: OD-94 option (b), referred | live (unresolved)
  4. `evidence_type='code'` excludes T4 standards | "ISO and EU instruments are `standard_eb` at T4 ..., so `evidence_type='code'` can never clear them" | PS:9383 | authority: independent check 2026-12-02 | live
  5. code-compliance status as a circumstance | ""code" is read as a figure's code-compliance status as a circumstance only" | PS:6597 | authority: recorder [ASSUMPTION] on owner 2026-11-14 | live
  6. `tier >= 4` is not "code" | "`tier >= 4` selects the regulatory stratum, not "in-scope code sources": it includes T5 non-codes" | PS:9229 | authority: second-pass finding F10 | live
- self-flagged: yes | F10 at PS:9229 and the T4 note at PS:9383
- confusion risk: high | "if the only values are from code then code determines the ideal/best" (PS:6871) and the minimum's scope both turn on whether T4 and T5 count as "code"; queries already disagree (F4, F10).
- confidence: high | quoted; DB CHECK on evidence_type not re-derived.
- ruling in range: the owner never fixes the membership; the range shows four different scopes.

### TOKEN: marker   (variants: circle, ●, ◐, ○, ⚠, band, weight band, triangle, grade)
- type: scope-drift (and retired-live)
- senses:
  1. present band table (before 2026-11-14) | "● full for T1, Co-1, T2, Co-2 and T3-clinical; ◐ partial for T4 and T5; ○ weak for T3-grey and T6" | PS:6677 | authority: DR-2026-07-20 weighted-strength model | superseded (PS:7938)
  2. owner's table | "● for T1, T2, Co-1 and Co-2; ◐ for T3 and T4; ○ for T5 and T6" | PS:6992 | authority: owner 2026-11-14, applied by OD-57 "yes" (PS:7304) | live (CLAUDE.md:370)
  3. ⚠ as a fourth state, in place of the circle | "no, triangle instead if the value is coming from grey or unverified" | PS:7054 | authority: owner correction 2026-11-14; "triangle for all" grey (OD-64, PS:7402) | live
  4. old gloss (retired-live) | "◐ (policy/standards only) or ○ (grey, thin, or unverified because the source could not be retrieved)" | governance/mission-and-epistemics.md:136 | authority: pre-2026-11-14 | retired-live (also governance/owner-browser.yaml:111, skills/evidence-auditor_SKILL.md:47)
  5. ○ means not academically or clinically derived | "the empty circle makes it clear that it's not academically or clinically derived" | PS:6909 | authority: owner 2026-11-14 | live
- self-flagged: yes | "the two glosses are not reconciled here" PS:6911
- confusion risk: high | three live files still gloss ○ as "grey, thin or unverified", which the owner moved to ⚠; an auditor following evidence-auditor will mark a grey source ○ where the rule is ⚠.
- confidence: high | live files confirmed by git grep.
- ruling in range: redefines and retires the old gloss.

### TOKEN: thin   (variants: [THIN BASE], thin base, conjecture)
- type: scope-drift (and retired-live)
- senses:
  1. sparse evidence for a cell or population | "the doctrine's `[THIN BASE]` flag marks a cell or population where the identified evidence is sparse" | PS:7008 | authority: doctrine (armature_v4) | superseded in meaning; retired-live in skills (evidence-auditor_SKILL.md:47 "thin base"; gap-driven-mining, multilingual-research)
  2. indirect basis, conjecture | "I think thin is when the evidence doesn't directly concern someone but is conjecture" | PS:7088 | authority: owner 2026-11-14 | live
  3. not a count of roots | "a count of independent roots is not the test of thin" | PS:7090 | authority: recorder [ASSUMPTION] | live
  4. the project's own inference | "we aren't clinicians so it is flagged as thin" | PS:7124 | authority: owner 2026-11-14 | live
- self-flagged: yes | "*Thin*: not a property of a source ... its definition is open" PS:7008
- confusion risk: high | skills still treat thin as few sources; under the owner's sense a single direct study is not thin and a well-supported project inference is.
- confidence: high | quoted; skills listed by git grep.
- ruling in range: redefines.

### TOKEN: unverified   (variants: UNVERIFIED, `verification_status`, could not be retrieved)
- type: key-collision
- senses:
  1. could not be retrieved | "*Unverified*: a source that could not be retrieved, stored with `verification_status` `UNVERIFIED`" | PS:7008 | authority: owner 2026-10-21 gloss | live
  2. retrieved, stored UNVERIFIED for identity or edition | "A source that was retrieved and logged but is stored UNVERIFIED, its identity or edition unconfirmed" | PS:8846 | authority: OD-99, referred | live (unresolved)
- self-flagged: yes | "The owner's words tie "unverified" to retrieval, so confidence is low to medium." PS:8849
- confusion risk: high | the ⚠ rule ("grey or unverified") applies to one or both populations of rows depending on the sense; the engine refuses cells until it is settled (PS:8857).
- confidence: high
- ruling in range: exposes; not settled (OD-99 referred).

### TOKEN: convergent   (variants: convergence, converge, `single_axis`, divergence, cluster)
- type: scope-drift (and retired-live)
- senses:
  1. clinical and Co-1 agreement, higher confidence (retired-live) | "Tier 1–3 clinical evidence and Co-1 evidence agree ... The converged claim carries higher confidence than either dimension alone." | governance/evidence-methodology.md:245 | authority: methodology §3.2; superseded by owner 2026-11-14 | retired-live
  2. values coming together, any tiers | "convergence just means values coming together." | PS:6646 | authority: owner 2026-11-14 | live
  3. within a tolerance of 2% | "2% is a tolerance. it applies to whatever is converging." | PS:7408 | authority: owner 2026-11-14 (replaces 5%, PS:6662) | live
  4. code-only agreement as "convergence of floors" (superseded) | "multiple T4–T6 codes agreeing on a value is convergence of floors" | PS:7942 | authority: DR-2026-07-20, superseded | superseded
- self-flagged: yes | "joins two facts in one word: whether values come together (descriptive), and whether the agreement is corroboration" PS:6677
- confusion risk: high | the live methodology text still says convergence raises confidence; the validator still requires two axes (PS:6698 item 7).
- confidence: high
- ruling in range: redefines; retires the confidence sense.

### TOKEN: divergent   (variants: divergence between clusters, OR-6b "not divergent")
- type: scope-drift
- senses:
  1. two clusters on different values | "then we have divergence between two sets of converged values" | PS:6654 | authority: owner 2026-11-14 | live
  2. differing floors that can all be met are not divergent | "Two clusters on different floors that can all be met ... are "divergence ..." by statement 4 and "not divergent" by OR-6b." | PS:6679 | authority: OR-6b vs owner; closed by default to OR-6b (OD-66 (d), PS:7454) | live
- self-flagged: yes | PS:6679 quoted above
- confusion risk: medium | a cell can be `divergent` (needs a synthesis approach) or not, by which ruling is read.
- confidence: high
- ruling in range: narrows (OD-66 (d) default).

### TOKEN: within   (variants: "within 5 mm", "tolerance should be within 5%")
- type: homonym
- senses:
  1. a source's bound word | "followed by one figure ("within 5 mm", "within 5 %") it states a ceiling on a deviation, `<=`" | PS:6687 | authority: recorder [ASSUMPTION] | live
  2. the owner's grouping tolerance | "the owner's own tolerance for grouping values ("tolerance should be within 5%", statement 6), which is not a figure any source states" | PS:6687 | authority: owner 2026-11-14 | live (now 2%)
- self-flagged: yes | "**Two uses of "within" are kept apart:**" PS:6687
- confusion risk: low | already separated in text.
- confidence: high

### TOKEN: lens   (variants: lenses, identity/ICF/access-need lens, medical lens, audience lens, disability lens, three approaches, `adversarial_findings.lens`)
- type: homonym (and scope-drift)
- senses:
  1. three disability lenses after the medical one was deleted | "the lens set becomes three, identity, ICF and access need" | PS:7699 | authority: owner 2026-11-16 (migration 138) | live
  2. browsing "approaches" | "our project filters specifications based on three approaches, and the browsing user chooses one" | PS:8412 | authority: owner 2026-11-22 | live
  3. audience lens | "There is an audience lens (the four audiences) and a disability lens" | PS:8921 (quoting owner at PS line 4841) | authority: owner 2026-10-30 | live
  4. adversarial critic lens | `lens IN ('L1-existence','L2-fidelity',...)` | schema `adversarial_findings.lens` | authority: schema CHECK | live
  5. stage of lens assignment: evidence, then judgment | "that should be done in evidence stage" then "yes lens in judgment" | PS:7446, PS:7527 | authority: owner 2026-11-14 (second supersedes first's reading) | live = judgment
- self-flagged: no
- confusion risk: medium | "lens" alone may mean disability lens, audience lens or critic lens; the 2026-11-14 back-and-forth on the stage is easy to read half-way.
- confidence: high
- ruling in range: retires the fourth (medical) lens; owner adds no lens.

### TOKEN: population   (variants: populations, population identity, "disability identities/populations", `population_code`, Population Mode, design_scale `population`)
- type: synonym-split (and homonym with design scale)
- senses:
  1. = identities | "a code value that carries an ICF code and an access need as its lens reaches the populations (identities)" | PS:7543 | authority: recorder reading of owner 2026-11-14 | live
  2. owner uses both words | "gather all ICF, access needs, disability identities/populations in base" | PS:8406 | authority: owner 2026-11-22 | live
  3. the `populations` table = identity taxonomy | "`base.taxonomy_identity` | `populations` | 23" | ON:144 | authority: schema 2026-08-27, since renamed | retired
  4. design scale value | "`specifications.design_scale` (`universal`, `population`, `person`)" | PS:6683 | authority: schema CHECK | live
- self-flagged: no
- confusion risk: medium | "population" names both an identity group and a design scale, so "population-specific" may mean either.
- confidence: medium
- ruling in range: owner treats population and identity as one (PS:7541).

### TOKEN: design scale   (variants: `design_scale`, universal / population / person, "individual", Universal Mode, Population Mode, Tier 1 / Tier 2 design modes)
- type: synonym-split (and scope-drift)
- senses:
  1. schema values | "`design_scale` (`universal`, `population`, `person`)" | PS:6683 | authority: schema CHECK on `specifications` | live
  2. owner's words: individual, not person | ""universal versus population versus individual"" | PS:9478 | authority: owner 2026-12-02 | live
  3. Universal Mode, two readings | "The first Design Modes rule itself carries both readings ("Universal Mode = Universal Design / Code Compliance")" | PS:6525 | authority: OD-48 answered "whom it is for" (PS:7996) | live
  4. Universal Mode as regulatory-only (superseded) | "T4–6-only determinations are Universal-Mode regulatory determinations, never rendered as best practice" | PS:7901 | authority: DR-2026-07-12 G1(a), superseded by U6 | superseded (still live in ~20 governance files by git grep)
- self-flagged: yes | PS:6525 quoted
- confusion risk: high | "Universal Mode" still means code compliance in governance/legal-regulatory.md:53 ("Universal Mode = code"), while the owner's chain makes "universal" a scope of who is served.
- confidence: high
- ruling in range: retires G1(a)'s sense; OD-48 narrows to "whom it is for".

### TOKEN: tier   (variants: T1 to T6, Co-1, Co-2, Tier 1/Tier 2 design modes, task ids T-NNN)
- type: homonym (and scope-drift)
- senses:
  1. evidence tier, computed | "OD-70: type and scope judged, tier computed" | PS:7755 | authority: owner 2026-11-17 | live
  2. Co-2 rank | "Co-2 is co-primary with tier 2." | PS:8655 | authority: owner 2026-11-26 | live (sweep C1 not approved)
  3. judgment delivers a tier verdict (superseded) | "delivers a verdict on an evidence item for what tier of evidence hierarchy it belongs to" | ON:89 | authority: thought document, not adopted | superseded by OD-70
  4. design mode "Tier 1 / Tier 2" (retired-live) | "Universal Mode = code; Tier 1 = evidence; Tier 2 = OT-assessed" | governance/legal-regulatory.md:53 | authority: older design-modes doctrine | retired-live
  5. task identifiers | "T-068 carries answer 1" | PS:6614 | authority: remediation plan | live
- self-flagged: no
- confusion risk: high | "Tier 2 specification" in governance/legal-regulatory.md:53 means person-specific design, not T2 synthesis evidence; "T-117" and "T1" differ by one hyphen.
- confidence: high | legal-regulatory line read by grep.
- ruling in range: redefines who assigns (computed) and Co-2's rank.

### TOKEN: element   (variants: elements, element level, element-level determination, building element)
- type: homonym
- senses:
  1. building component, second building level | "an element row, when a reader needs it, points at its term and holds no name of its own" | PS:6414 | authority: OD-49 delegated; owner "three tables" 2026-08-27 | live
  2. container for provisions | "an element-level determination (OR-14b, T-060) lists the provisions an element should carry" | PS:6625 | authority: OD-56 owner 2026-11-14 | live
  3. a topic such as ramp slope | "more specific elements like ramp slopes, grab bar heights, hearing loops, contrast strips" | ON:55 | authority: thought document | superseded (ramp slope is now a parameter, PS:8062)
  4. a declinable non-parameter term | "Decline only elements, lens terms and methods, one reason each." | PS:6463 | authority: OD-53 delegated | live
- self-flagged: no
- confusion risk: medium | the owner note calls parameters (ramp slopes, grab bar heights) elements, which OD-53 lets a batch decline.
- confidence: medium
- ruling in range: narrows (OD-56).

### TOKEN: provision   (variants: provision of presence, provision term, contrast provision)
- type: homonym
- senses:
  1. a feature whose question is presence | "A provision whose question is whether it is present — a hearing loop, a visual alarm ... — is **not a parameter**" | PS:6627 | authority: OD-56 owner 2026-11-14 | live
  2. a clause of an instrument | "a provision under a general disability heading carries "no identity, only its ICF and access-need lenses"" | PS:6514 | authority: OD-31 (superseded for judged context, PS:7559) | live
  3. a separate term beside a named term | "OD-52: names the term; the contrast provision is separate" | PS:8002 | authority: OD-52 ratified 2026-11-19 | live
- self-flagged: no
- confusion risk: medium | a "provision" read as presence-feature is barred from being a parameter; read as a clause it is the source of any figure.
- confidence: medium
- ruling in range: introduces sense 1 as a typed concept.

### TOKEN: parameter   (variants: canonical parameter, `base_parameters`, "same parameter")
- type: scope-drift (and synonym-split with term/concept)
- senses:
  1. a question | "Criterion 1: a parameter is a question, not a value." | PS:6436 | authority: OD-50 delegated | live
  2. one measured quantity with a kind | "OD-24 holds that a parameter is one measured quantity with a kind" | PS:6627 | authority: OD-24 delegated | live
  3. forms of one term | "grab bar and grab bar are obviously the same parameter" | PS:8044 | authority: owner 2026-11-19 (read as whitespace variants of one term) | live
  4. concept or parameter left open | "whether the preferred-display cell lives on the concept or on the parameter (the owner wrote "displayed name of parameter")" | PS:7835 | authority: recorder | live
- self-flagged: yes | PS:7835 quoted
- confusion risk: medium | the owner uses "parameter" for what the schema holds as a term's aliases; a session could mint a parameter per spelling.
- confidence: high
- ruling in range: narrows (OD-56: a provision is not a parameter).

### TOKEN: term / concept / form / alias / name   (variants: `terms`, `term_aliases`, appearance, displayed name, preferred display term, label, homograph)
- type: synonym-split
- senses:
  1. one written word in two languages = two names | "OD-68: two independent names" | PS:7749 | authority: owner 2026-11-17 | live
  2. "form" = a row of `term_aliases` | "an occurrence of a form written in a given way, that is, one row of `term_aliases`" | PS:7826 | authority: recorder reading of owner 2026-11-18 | live
  3. owner's word set: terms/aliases/parameters | "evidence that allows for new terms/aliases/parameters to be found" | PS:7779 | authority: owner 2026-11-18 | live
  4. "same concept (one term, one parameter)" | ""are the same" says the forms are names of ONE concept (one term, one parameter)" | PS:8070 | authority: recorder reading of owner 2026-11-19 | live
  5. preferred display term | "have a preferred display term column maybe" | PS:7818 | authority: owner 2026-11-18; OD-72 resolved PS:8023 | live
- self-flagged: no
- confusion risk: medium | alias, form, name, label and display term name overlapping things; OD-72's rule counts "appearances" of a "form", which a reader may count per alias row or per source.
- confidence: medium
- ruling in range: defines appearance (PS:8023).

### TOKEN: category   (variants: categories, domain, topic area, `terms.domain`, `base_taxonomy_identity.category`, `gaps.category`, `decisions.category`, `rooms.category`)
- type: key-collision (and synonym-split with domain)
- senses:
  1. topic area of a parameter | "od69 like the overall class of a parameter eg circulation for all the ones that deal with ramps and stairs" | PS:7739 | authority: owner 2026-11-17; OD-69 resolved PS:8016 | live
  2. readings ruled out | "The other readings of "category" (an evidence type, a claim type, a quantity kind, a design scale) are not what was meant" | PS:7764 | authority: OD-69 | live
  3. "categories" = "domains" for parameters | "this is why we have categories for parameters too: so that we can automatically relate parameters to their needs" / "Domains should be automatically connected identities/ICF/needs." | PS:9093, PS:9095 | authority: owner 2026-11-28 | live
  4. schema columns with other vocabularies | `category IN ('mobility','sensory',...)`; `gaps.category IN ('RP','SW',...)`; `decisions.category IN ('D-DOCT',...)` | schema CHECKs | authority: schema | live
  5. category of a judgment item | "determines category of judgment item, derives value/process/figure/goal for it" | ON:91 | authority: thought document | superseded
- self-flagged: yes | PS:7764 quoted
- confusion risk: high | four columns named `category` hold unrelated vocabularies; the owner's "category" is stored in `terms.domain`, not in any `category` column.
- confidence: high | CHECKs read from the DB.
- ruling in range: redefines (OD-69), and the 2026-11-28 statements make domain and category one.

### TOKEN: domain   (variants: `terms.domain`, `conflicts.domain`, NON_QUANTITY_DOMAINS, "accessible design domains", medical domain)
- type: homonym
- senses:
  1. topic area (circulation) | "`terms.domain` already carries `circulation`" | PS:7746 | authority: OD-69 | live
  2. kinds of concept that may not be parameters | "`functional_axis`, `methodology`, `medical`, `legal`, `economics`, `population` are the ones `dbcore.NON_QUANTITY_DOMAINS` refuses" | PS:7746 | authority: code | live
  3. design domains under which parameters are categorised | "relates to accessible design domains under which parameters are categorized" | PS:9103 | authority: owner 2026-11-28 | live
- self-flagged: yes | "which of the domains now in use are topic areas and which are kinds of concept" PS:7746
- confusion risk: medium | one column mixes topic areas and refusal kinds; the owner wants domains to key groups automatically (PS:9097).
- confidence: high

### TOKEN: medical   (variants: medical lens, medical model, `domain = 'medical'`, `medical_code`, MD- codes)
- type: retired-live
- senses:
  1. deleted lens | "delete medical taxonomy , medical maps and medical codes btw" | PS:7693 | authority: owner 2026-11-16 | retired
  2. term domain kept | "the word "medical" in the `domain` of a term ... names a kind of concept a parameter may not be, not the lens, and stays" | PS:7699 | authority: recorder [ASSUMPTION] | live
  3. framing to avoid | "The medical model as a *framing to avoid* ... is doctrine and is untouched." | PS:7711 | authority: doctrine | live
  4. ruled in as a lens (superseded) | "yes we include the medical model too. we give our users the choice" | ON:107 | authority: owner 2026-08-27 | superseded
- self-flagged: yes | "Whether "medical codes" reaches them is the owner's reading, not a fact." PS:7723
- confusion risk: medium | "medical" survives in live files (governance/pipeline-operations.md, research-contract.yaml by grep) next to a deleted lens.
- confidence: high

### TOKEN: identity   (variants: disability identity, identity lens, a source's identity)
- type: homonym
- senses:
  1. disability identity, the first lens | "disability identities ... are going to be by far the most common lens upon which people will navigate" | PS:8137 | authority: owner 2026-11-20 | live
  2. a source's bibliographic identity | "stored UNVERIFIED, its identity or edition unconfirmed" | PS:8846 | authority: OD-99 | live (CLAUDE.md:256 "its identity and its verification")
- self-flagged: no
- confusion risk: low | context usually separates them, but CLAUDE.md §3's evidence row could be read as the identity lens.
- confidence: medium

### TOKEN: umbrella   (variants: ICF umbrella, umbrella identity, population umbrella)
- type: homonym
- senses:
  1. WHO ICF block | "I really want those classification umbrellas like "Movement functions"" | PS:8404 | authority: owner 2026-11-22; OD-74 | live
  2. umbrella identity (NDV, COM, BRAIN, MH) | "a need's row may be keyed on the umbrella identity (NDV, COM, BRAIN, MH) and on each specific member" | PS:8296 | authority: owner 2026-11-21 | live
  3. forbidden population umbrellas | "never bare axis codes, never population umbrellas" | CLAUDE.md:376-377 | authority: CLAUDE.md §6 | live
- self-flagged: no
- confusion risk: high | CLAUDE.md forbids "population umbrellas" while the owner has since allowed rows keyed on umbrella identities; a session can refuse a lawful NDV row.
- confidence: medium | CLAUDE.md sense not defined in slice.
- ruling in range: narrows CLAUDE.md's ban in practice (PS:8300).

### TOKEN: axis   (variants: axes, clinical axis, Co-1 axis, functional_axis, `axes` table, independent axes)
- type: homonym (and retired-live)
- senses:
  1. evidence dimension | "limited `convergent` to agreement between the clinical axis (Tier 1 to 3) and the Co-1 axis" | PS:6577 | authority: OD-43 delegated, limit superseded by owner | superseded
  2. ICF-demand table | "`base.taxonomy_icf` | `axes` (→ `icf_demands`, §R8) | 17" | ON:145 | authority: schema 2026-08-27 | retired ("the retired axis layer", PS:8316)
  3. coverage dimension | "language coverage and jurisdiction coverage are distinct axes ... is overtaken" | PS:7623 | authority: superseded by OR-8 | superseded
  4. term domain value | "`functional_axis`" | PS:7746 | authority: `NON_QUANTITY_DOMAINS` | live
- self-flagged: no (owner's 2026-08-18 "bad coined term" is outside the slice)
- confusion risk: medium | validator still counts "two or more axes" for `convergent` (PS:6698 item 7).
- confidence: medium

### TOKEN: source   (variants: evidence source, `base.sources`, governing source, stating source)
- type: homonym
- senses:
  1. target registry, not evidence | "none of these are evidence, and none of these are research. they are all prompts for research to target" | ON:101-103 | authority: owner 2026-08-27 | live as doctrine; no table
  2. evidence source | "the evidence item is the SOURCE" | ON:24 | authority: owner adoption | live
  3. governing source of a value | "the figure's governing source (the source its extraction rests on)" | PS:7056 | authority: recorder | live
- self-flagged: yes | "it is a TARGET registry, not a corpus and not a defect" ON:97
- confusion risk: medium | "sources" in base can mean bodies to search, not admitted evidence.
- confidence: high

### TOKEN: cell   (variants: cells, value cell, qualitative cell, matrix cell, `3 × WHEEL`)
- type: homonym
- senses:
  1. parameter by lens and context | "the cell's key is already a parameter by at least one lens" | PS:6731 | authority: recorder | live
  2. a parameter crossed with one identity | "Run the engine for 3 × WHEEL and 12 × WHEEL" | PS:8729 | authority: OD-91 | live
  3. a table cell | "the session writes the corrected value itself ... "specific columns" means columns whose content is a qualitative judgment" | PS:8276-8277 | authority: owner 2026-11-21 | live
  4. a matrix position with or without a row | "a cell with no row reads as not yet judged and a not_applicable row as judged and not applying" | PS:8163 | authority: owner confirmed 2026-11-20 | live
- self-flagged: no
- confusion risk: medium | "a qualitative cell" (hand-editable, a table cell) and "a cell" (a determination) occur in the same entries.
- confidence: medium

### TOKEN: stated   (variants: cell states stated/provisional/pending/not_applicable)
- type: key-collision
- senses:
  1. evidence-state of a cell | "a state from the project's cell states (stated, provisional, pending, not_applicable)" | PS:8163 | authority: owner confirmation 2026-11-20 | live
  2. owner-reviewed triple | "only the owner's review of a batch marks a row `stated`" | PS:8254 | authority: recorder [ASSUMPTION] on owner "Yes @ T-145" | live
- self-flagged: no
- confusion risk: medium | in the matrix `stated` means "owner approved"; on a determination it means evidence sufficiency.
- confidence: medium

### TOKEN: pending   (variants: `pending`, `pending_assessment`, "CHECK: pending")
- type: key-collision
- senses:
  1. cell state | "A grey-only cell stays `pending`" | PS:8821 | authority: DR-2026-07-12 | live
  2. convergence status | "agreement among codes alone kept `pending_assessment`" | PS:6691 | authority: T-068 carve-out, withdrawn | superseded
  3. a check not yet run | "OD-88 CHECK: pending" | PS:8633 | authority: ledger convention | live
- self-flagged: no
- confusion risk: low
- confidence: high

### TOKEN: grade   (variants: grading, match_grade, PARTIAL/PROXY)
- type: homonym
- senses:
  1. marker of the showcased value | "the showcased value carries the grade of its own source" | PS:7320 | authority: OD-59 owner "yes" | live
  2. population-match grade | "`assess_cell.population_match` returns the lowest `match_id` ... a PARTIAL grade, which a later PROXY row corrects" | PS:9051 | authority: schema `match_grade` | live
- self-flagged: no
- confusion risk: medium | "every grade row" on the page (PS:8907) is population matches, not markers.
- confidence: medium

### TOKEN: role   (variants: reader role, `lang_jur_map.role`, `convergence_sources.role`, `specification_extraction_links.role`, `specification_source_links.role`, `figure_role`, `input_role`)
- type: key-collision
- senses:
  1. reader role | "Advocate is a reader role, so the roles are designer or architect, disabled reader, advocate, therapist and policymaker." | PS:9487 | authority: owner 2026-12-04 | live
  2. language role | "`TW`/`ZH` admitted through `db.py add-lang-jur-pair --role PRIMARY`" | PS:9469 | authority: `role IN ('PRIMARY','SECONDARY')` | live
  3. convergence role | "whose role CHECK today names only `clinical`, `co1`, `co2`, `down_weighted` and `discounted`" | PS:6695 | authority: schema | live
  4. specification link role | "`select ref_id, role from specification_source_links`" | PS:8716 | authority: `role IN ('governing')` | live
- self-flagged: no
- confusion risk: medium | six columns named role with disjoint vocabularies; a reader role is not stored in any of them (`weighting_profile` holds audiences, PS:9487).
- confidence: high | CHECKs read from DB.

### TOKEN: scope   (variants: `scope_status`, `evidence_sources.scope`, `target_scope`, `text_scope`, in-scope, built-environment scope, scope of a determination)
- type: homonym
- senses:
  1. jurisdiction research scope | "`lang_jur_map.scope_status`" in-scope / scoped-out | PS:9042 | authority: OD-04, OD-112 | live
  2. evidence scope that computes the tier | "the tier is computed from a judged evidence type and scope" | PS:7747 | authority: OD-70 | live
  3. subject scope of the guidebook | "A-AT is in scope" | PS:8328 | authority: owner 2026-11-21 | live
  4. scope of a determination (design scale) | "Universal/Population Specific/Individual relates to Identity/ICF/Access Needs" read as "scope of a determination" | PS:9103-9104 | authority: owner 2026-11-28 | live
- self-flagged: no
- confusion risk: medium | "out of scope" can mean a jurisdiction not searched, a topic outside the book, or a tier input.
- confidence: high

### TOKEN: pair   (variants: language-jurisdiction pair, identity-need pair, machine pair (SUPERSEDES/BY), pair testing, stage pair)
- type: homonym
- senses:
  1. language and jurisdiction | "`lang_jur_map` pairs ISO/EN, ISO/FR, UN/EN ..." | PS:9445 | authority: owner 2026-12-02 | live
  2. identity and access need | "a pair is a row whose ICF code is one of the need's own `access_need_icf` codes" | PS:8587 | authority: OD-73 delegated | live
  3. supersession back-pointer | "One pair per passage of a decision record ... a marker naming SUPERSEDED" | PS:7883 | authority: audit grammar | live
  4. pair testing in synthesis | "when we do cross referential analyses in synthesis and pair testing etc" | PS:7124 | authority: owner 2026-11-14 | live
- self-flagged: no
- confusion risk: low | usually qualified.
- confidence: high

### TOKEN: gate   (variants: the gate, status line, CHECK line, `determination_gates`, check, registry check)
- type: homonym
- senses:
  1. decision gate read from ledger status lines | "Read this decision through the gate; its independent check is recorded below." | PS:6401 | authority: convention 2026-11-12 | live
  2. a determination gate row | "`select parameter_id, identity_code from determination_gates` shows the gate's key" | PS:9020 | authority: schema | live
  3. a check in the registry | "a gate red by construction is avoided" | PS:6456 | authority: check-registry | live
- self-flagged: no
- confusion risk: medium | "CHECK: confirmed" lines, SQL CHECK constraints and registry checks share one word.
- confidence: medium

### TOKEN: ledger   (variants: rules ledger, search record, tool-call ledger, `v_scan_ledger`)
- type: homonym
- senses:
  1. five referents | ""ledger" names at least five things (the rules ledger `references/project-standards.md`, the tool-call ledger that R8 reads, `v_scan_ledger`, the retrieval-log manifests, `data_migrations`)" | PS:9233 | authority: second-pass finding F14 | live
  2. rule for writing | "Session writing says "rules ledger" for `references/project-standards.md` and "search record" for `search_executions` ... and does not use "ledger" alone." | PS:9424 | authority: OD-134 delegated after owner "I don't know? i was using your terminology" | live
  3. bare use (retired-live) | "the ledger reads the small-payload carve-out as unratified" | CLAUDE.md:357 | authority: none | retired-live
- self-flagged: yes | PS:9233
- confusion risk: medium | the owner did not know which ledger was meant (PS:9423).
- confidence: high

### TOKEN: base   (variants: base stage, "the base grounds itself", `input_role = 'base'`, base form)
- type: key-collision
- senses:
  1. the owner's request layer | "base is the substitute for me asking for a research topic directly" | PS:8127 | authority: owner 2026-11-20 | live
  2. self-grounding vocabulary | "the base grounds itself except for when evidence that allows for new terms/aliases/parameters to be found is pointed to" | PS:7779 | authority: OD-71 owner 2026-11-18 | live
  3. no request object | "the machine has no request object ... the phrase means the owner requests a topic by its base term or parameter" | PS:9300 | authority: OD-134 delegated | live
  4. extraction input role | `input_role IN ('base', 'delta', 'factor')` | schema `extraction_relations` | authority: schema CHECK | live
- self-flagged: no
- confusion risk: low | the CHECK value is the one collision.
- confidence: medium

### TOKEN: evidence / judgment (stage boundary)   (variants: evidence stage, judgment phase, admission, admissible)
- type: scope-drift
- senses:
  1. CLAUDE.md table | "What was admitted, its identity and its verification" | CLAUDE.md:256 | authority: CLAUDE.md §3 | live
  2. owner's words | "Evidence is the recording of our research, and Judgment is the vetting of it to show saliency" | PS:9113 | authority: owner 2026-11-28 (mission critical) | live
  3. admissibility at judgment | "the judgment phase will adjudicate the missing domains/values/relationships/etc and thereby determine admissible" | PS:9108 | authority: owner 2026-11-28 | live
  4. evidence as cursory scan | "evidence is probably working by doing more cursory scans ... judgment phase will actually do the deep read" | ON:124-127 | authority: owner 2026-08-27 | live
- self-flagged: yes | "CLAUDE.md §3 places admission at the evidence stage ... so this statement may move part of admission" PS:9109
- confusion risk: high | where admission happens decides which refusals belong at recording; the owner called it mission critical.
- confidence: high
- ruling in range: redefines (not yet carried into CLAUDE.md).

### TOKEN: translation (stage placement)
- type: scope-drift
- senses:
  1. synthesis translates | "replacing the default of `translation: default_stage: synthesis` in `governance/pipeline-contract.yaml`" | PS:8143 | authority: owner 2026-11-12 | superseded
  2. before judgment | "yes, translation runs before judgment" | PS:8139 | authority: owner 2026-11-20 | live
- self-flagged: yes | PS:8150 ACTION (1)
- confusion risk: medium | the contract file may still say synthesis.
- confidence: medium | contract file not re-read.

### TOKEN: fixed by hand   (variants: hand fix, hand edit, failed write, refusal)
- type: scope-drift
- senses:
  1. qualitative columns only | ""specific columns" means columns whose content is a qualitative judgment or wording" | PS:8277 | authority: owner 2026-11-21 | narrowed
  2. whatever does not work | "whatever doesn't work in a session just gets fixed by hand logically within context of project" | PS:9071 | authority: owner 2026-11-28 | narrowed
  3. qualitative or failed write | "fixed by hand is qualitative or for failed writes" | PS:9211 | authority: owner 2026-12-02 | live
  4. failed write vs refusal | "A failed write is correct content that a writer cannot take for a reason other than the rule it enforces" | PS:9325 | authority: OD-129 owner 2026-12-02 | live
- self-flagged: yes | PS:9392 lists what the answer overtakes
- confusion risk: high | CLAUDE.md §4 and rule 10 still forbid hand SQL against a table the CLI can reach (PS:9284 says they are false for these cases).
- confidence: high

### TOKEN: approach   (variants: approaches, "values/approaches/data", three approaches)
- type: homonym
- senses:
  1. a design method shown like a value | ""approach" is held as a value-bearing item alongside a figure, so approaches (a method, a provision such as a hearing loop) are shown" | PS:6839 | authority: recorder [ASSUMPTION] | live
  2. a browsing lens | "three approaches, and the browsing user chooses one" | PS:8412 | authority: owner 2026-11-22 | live
- self-flagged: no
- confusion risk: low
- confidence: medium

### TOKEN: matrix   (variants: research.matrix, 3D matrix, cube, crosswalk, triples)
- type: homonym
- senses:
  1. search crossing | "works from an expansive matrix whereby searches are performed in manners akin to base.taxonomy_x * base.building * base.jurisdictions" | ON:78-79 | authority: thought document | not adopted
  2. identity by need by ICF | "you basically need to have a big 3D matrix of ICF codes * access needs * disability identities" | PS:8159 | authority: owner 2026-11-20 | live (`identity_need_icf`)
- self-flagged: no
- confusion risk: low
- confidence: high

### TOKEN: attestation   (variants: `term_aliases.attestation`, `attestations/<slug>.json`)
- type: key-collision
- senses:
  1. vocabulary of a form's provenance | "`attestation` `owner_supplied`, a value of the column's CHECK" | PS:8074 | authority: schema CHECK | live
  2. synthesis-path attestation file | "Touching `references/connection-reasoning/` ... needs `attestations/<slug>.json`" | CLAUDE.md rule 2 | authority: CLAUDE.md | live
- self-flagged: no
- confusion risk: low
- confidence: medium

### TOKEN: batch   (variants: research batch, remediation-plan batch, carry-only batch, data batch, review batch)
- type: homonym
- senses:
  1. a batch of `REMEDIATION-PLAN.md` | ""batch" is a batch of `REMEDIATION-PLAN.md`" | PS:7599 | authority: recorder | live
  2. a research batch that searches nothing | "A batch that searches nothing and admits nothing is red on R1, R9a and R9b by construction" | PS:8615 | authority: OD-84 | live
  3. owner's review batch of triples | "a session proposes the triples and the owner reviews each batch before it counts as stated" | PS:8163 | authority: owner 2026-11-20 | live
- self-flagged: no
- confusion risk: low
- confidence: medium

### TOKEN: rule and item identifiers   (variants: R1, R17, C1, C10, D-02, D-0182, T-068, OD-, OR-, OI-)
- type: key-collision
- senses:
  1. research-contract rules R1 to R17 | "run-pipeline versus R1 to R17 is a false choice" | PS:9174 | authority: research contract | live
  2. render rules R17 to R32 | "the render rules R17 to R32 are in `.../spec-page-design-requirements-2026-10-29.md` section 13" | PS:9500 | authority: render requirements | live
  3. reconciliation rulings R1 to R4 | "The reconciliation's R1 to R4 (a pairs table)" | PS:8442 | authority: reconciliation | live
  4. command C1(P) vs approval item C1 vs check C10 | "**C1(P)**: the code-stratum quantity figures" / "The sweep ... (item C1) is not approved" / "C10 meanwhile fails a live cell" | PS:8712, PS:8668, PS:8860 | authority: various | live
  5. done-lines D-02 vs decision D-0182 | "D-02 traces to the owner's OW-2" | PS:8992 | authority: plan | live
- self-flagged: no
- confusion risk: medium | "R17" is a research-contract rule and a render rule; "C1" is three things within forty lines of OD-90 to OD-99.
- confidence: high

### TOKEN: provenance
- type: homonym
- senses:
  1. a cell nothing depends on | "ref_id as provenance? sure. but it's ONLY for provenance" | PS:7785 | authority: OD-71 owner 2026-11-18 | live
  2. where a gap's solution came from | "add a resolved column and a solution provenance column or something" | PS:8090 | authority: owner 2026-11-20 | live
  3. a view over pointers | "`v_determination_provenance`" | PS:7232 | authority: schema | live
- self-flagged: no
- confusion risk: low
- confidence: medium

### TOKEN: verdict
- type: scope-drift
- senses:
  1. judgment's tier verdict | "delivers a verdict on an evidence item for what tier of evidence hierarchy it belongs to" | ON:89 | authority: thought document | superseded (OD-70)
  2. a claim about how to design | "a passage saying a design must or should is still a verdict" | PS:7218 | authority: owner 2026-11-14 | live
- self-flagged: no
- confusion risk: low
- confidence: medium

### TOKEN: route   (variants: academic route, Wayback route, WHEEL route, run-pipeline route)
- type: homonym
- senses:
  1. academic citation route for an unretrievable source | "a route-less unretrievable T1 to T3 source does not anchor" | PS:8803 | authority: OD-95 | live
  2. pipeline variant | "This batch uses `run-pipeline from-evidence` for parameter 13" (heading "OD-121 (route and first searches)") | PS:9171-9172 | authority: OD-121 | live
- self-flagged: no
- confusion risk: low
- confidence: medium

### TOKEN: topic   (variants: topics, `base.topics`, slug, topic area)
- type: homonym
- senses:
  1. a slug | "`base.topics` | `slugs` | 106" | ON:142 | authority: schema 2026-08-27 | live as slug
  2. a slug names a topic | "A slug names a topic; it is not a population." | PS:7622 | authority: owner 2026-08-24 rule | live
  3. a topic area (category) | "OD-69: a concept's topic area; the list is not fixed" | PS:8016 | authority: OD-69 | live
- self-flagged: no
- confusion risk: medium | "topic" is both the search slug and the parameter's class.
- confidence: medium

## Examined, one stable meaning
slug (as search topic, apart from the "topic" collision), stage, layer, extraction (figure row; synonyms figure and judgment item noted under item), claim (no conflicting definition in slice), value (no new definition beyond best and minimum), practice, row (only "Row 65" = triple_id, PS:8388), alias (under term), grey, comparator, tolerance, appearance, carry-only batch, failed write, coverage (ICF coverage, PS:8367), harm finding, warrant, root, family, component, block, colour chip, reader role (under role), DRAFT, published, owner-supplied

## Undefined in slice
thin base (doctrine flag, defined outside), Population Mode, weighting_profile, OR-6 / OR-6b / OR-6c text, OD-24 quantity kinds, R1 / R9a / R9b, D-0182, D-0184, voice pattern Co-1-C, regulatory_stratum_only, standard_eb, walkability (said to be defined in adjudication section 0, PS:7982), provenance (same), substrate (ON:25), Kawa Model (ON:50), `[THIN BASE]`, design modes (Universal/Population Mode rules sit outside the range)

## Not read
None. The slice was read in full: PS lines 6388 to 9501 (6388 to 6400 is the head of the straddling OD-45 entry), and ON lines 1 to 157. Out-of-slice files were read only by `git grep` line hits and DB schema queries, never in full.
