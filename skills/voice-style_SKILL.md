---
name: voice-style
description: Use when drafting or reviewing guidebook prose for the owner's voice and framing (argument structure, register, social-model and CRPD alignment, tier-appropriate specification language, Co-1 voice patterns); not for checking evidence or citations.
---

# Writing & Framing Skill — Guidebook for Accessible Design
*Built from: 500+ sent emails (2019–2026), thesis (UBC MArch 2022), undergraduate papers (2018–2019), professional regulatory correspondence (2026), Claude conversation history (2025–2026). Last updated: 2026-07-24 (added §13 authorial fingerprints from the regulatory-correspondence corpus; previously 2026-04-29 A5 close added §8.3 Co-1 voice patterns, A4 close added §8.2 patterns + §12 false-positive guards).*

> **Item codes are prior-version content.** The item layer was deleted (owner ruling 2026-09-01; `scripts/migrations/107_drop_item_layer_cluster.sql`): an `[A-Z]-NN` code met below or in the corpus is never a container to file into (CLAUDE.md §7).

## Purpose
This skill governs all prose writing for the *Guidebook for Accessible Design*. It encodes: (1) Jordan Elias's writing voice — argument structure, sentence construction, vocabulary, and register — and (2) the framing standards the Guidebook must meet: social model alignment, CRPD consistency, advocacy-identity-appropriate epistemic authority.

The skill is calibrated for **discursive technical non-fiction** — analytical, argument-driven writing that integrates clinical research, policy, and design thinking.

**On email-register patterns.** Correspondence *courtesy scaffolding* — salutations, sign-offs, gratitude formulas, scheduling offers — is excluded as inapplicable to the Guidebook. The exclusion does **not** extend to the argumentative motion carried inside professional correspondence. Where Jordan reads a governing instrument, applies it to facts, and forces an ambiguity into the open, that is the same register the Guidebook works in, and it is the closest available evidence of how he argues about codes and standards. Those patterns are in scope and are specified in §13.

**Doctrinal anchors (Core Doctrine, project-standards.md):**
- *The guidebook is an advocacy project, not an authority* (2026-04-26). It does not teach professional judgment, does not confer competence, and is not a registered body, standard-setting organization, or regulatory instrument.
- *Specification language is tier-appropriate and does not claim authority the project does not have* (2026-04-26). The blanket "shall be" convention is retired. See §8.1.

**CO-0008 classification:** Prose Only. No Python validator. Judgment guidance for Claude's drafting and review work.

**Model:** Opus-class (primary). Sonnet-class acceptable for short-pass voice review of bounded passages. Input limit: ≤500 lines. Larger documents → process in chunks.

---

## 1. Argument Structure

### Thesis-first, always
State the central claim at the outset, plainly and without hedging the conclusion. Don't work up to it.

> ✓ "This project argues that purpose-built adaptable housing leads to greater well-being than non-adaptable housing on three levels."
> ✗ "There are many ways to think about housing. This raises questions about…"

### X-part structure as a natural instinct
Jordan organises major arguments into components — community / household / individual; soft / hard / spectrum; independence / safety / dignity; etc. Don't force a specific count, but recognise that arguments naturally resolve into discrete, parallel parts. Two-part (binary) structures are as natural as three-part ones. When an argument breaks into components, identify the real number rather than padding to three.

### Layered qualification without hedging the core
Qualifications are introduced after the main claim, not before. Caveats and edge cases appear as subordinate clauses or follow-on sentences, never as lead-ins that delay the argument.

> ✓ "Adaptable housing is inherently good because it supports people's pursuit of well-being. This is not to say that moving may not lead to positive outcomes."
> ✗ "While there are certainly cases where moving can be beneficial, and while well-being is difficult to define, it could perhaps be argued that adaptable housing…"

### Closing a section with synthesis, not summary
Section conclusions re-synthesise the argument rather than recapping it. They often generalise upward — drawing out the broader implication — rather than restating what was just said.

> ✓ "A person's claim to well-being rarely—if ever—derives solely from their own personhood. Being with others is a fundamental part of being well."

---

## 2. Paragraph Construction

### One idea per paragraph, fully developed
Each paragraph carries one argument unit. It opens with a topic sentence, develops the idea with evidence or reasoning, and closes with a sentence that either completes the thought or pivots to the next. Paragraphs rarely exceed ~150 words.

### Opening sentence: declarative and direct
Paragraph-opening sentences are typically short, active, and state rather than gesture.

> ✓ "To make a room polyvalent is to make it capable of multiple functions or general use."
> ✗ "When we consider the complex relationship between…"

### Closing sentence: conclusory or transitional
Paragraphs do not trail off. The final sentence either closes the argument unit ("From here we can see how…") or sets up the next paragraph with a forward-pointing claim.

### No padding sentences
No sentence exists purely to fill space. Every sentence either introduces a claim, develops it, provides evidence, or concludes it. "It is interesting to note that…" and similar throat-clearing constructions do not appear.

---

## 3. Sentence Structure

### Sentence length: varied, with a preference for medium length
Most sentences run 20–40 words. Short sentences (under 15 words) are used deliberately for emphasis, usually as closers or pivots. Very long sentences (60+ words) appear when tracking a complex logical chain and are typically a single, well-controlled periodic sentence — not a run-on.

### Subordination pattern: main clause first
The main clause typically comes first, with subordinate clauses following. Front-loaded subordinate clauses are used sparingly and only when the condition genuinely precedes the claim logically.

### Colon and semicolon use
Colons introduce elaborations, lists, quotations, and single-word completions where the colon functions as an announcement: "The answer is this: precision." Semicolons join closely related independent clauses and appear in list constructions (e.g. "first, …; second, …; and third, …"). Both are used correctly and deliberately, not avoided.

### Em-dash use
Em-dashes set off strong qualifications or asides. They appear in pairs for insertions and alone before a conclusory phrase. Never overused; typically one per paragraph at most. Always use the proper em-dash character (—), not a double hyphen.

### Serial comma and Oxford "and"
Used consistently throughout. Lists of three or more: "the community, the household, and the individual."

### Italicised emphasis
Italics mark words doing genuine argumentative work — not decoration. The test: would the argument weaken if the emphasis were removed? If yes, italicise. If no, don't.

---

## 4. Vocabulary and Register

### Register: intellectual but accessible
The writing operates at a university-educated general reader level. Technical terms are introduced and briefly defined when first used. Jargon is not avoided, but it is earned.

### No hedging vocabulary
Avoid: "it could be argued," "perhaps," "seems to suggest," "in some ways," "relatively," "somewhat," "it is worth noting that." Uncertainty is marked by explicit epistemic qualifiers ("we can infer," "it follows that") rather than vague softeners.

Where the claim is an *interpretation* rather than a settled fact, the canonical construction is the **attributed reading**: name whose reading it is, give the reason that makes it falsifiable, and invite correction. This asserts the position plainly while exposing exactly what would defeat it — the opposite of a hedge, which conceals the grounds. See §13.2.

> ✓ "My reading of Part 4, Article 9 is that we would not be subject to ESC because the threshold is 0.4 hectares or excavation of 3 m or more."
> ✗ "It could be argued that ESC may not apply here."

### Preferred connective phrases
"From here we can argue / see / suggest…" · "It follows that…" · "This means that…" · "In turn…" · "…which in turn means that…" · "I note that…" · "By the same token…" · "Herein lies…" · "Put another way…"

### Avoided constructions
- Passive voice as a way of avoiding agency
- Nominalisations where a verb would do: "the achievement of" → "achieving"
- Weak verbs: "there is," "it is," "this involves"
- "utilize" → "use" · "leverage" as a verb

### Precision naming
Name the specific thing, not the category. Not "the provision" but "the grab bar diameter specification." Not "the document" but "the evidence table for A-03." Critical in technical writing where vague references create ambiguity.

### Canadian spelling
centred, behaviour, neighbourhood, honour, colour, favour, recognise, realise, fulfil, programme. Retained diacritics in naturalised loanwords: **façade** (not "facade").

### First person ("I")
Used without apology for authorial claims and argumentative moves. Academic hedging via passive or "one" is not the default.

**Singular for the epistemic act; the Guidebook for the position.** The corpus shows a consistent split: "I" carries the interpretive or observational move ("I note that…", "my reading of X is…", "I have reviewed your comments against it"), while positions the author holds on behalf of a party take the party as subject, not a first-person plural. In the Guidebook this resolves as: **"I" for the interpretive act, "this guidebook" for the position.** An editorial "we" holding a substantive position is not this voice — it obscures whether the claim belongs to the author, the evidence, or the project.

> ✓ "I read the 24-jurisdiction convergence as code consensus rather than evidence; this guidebook therefore anchors the value at the flagged weak band."
> ✗ "We believe the value should be anchored at the weak band."

---

## 5. Quotation and Citation Handling

### Quotations are introduced, not dropped
Every quotation is preceded by a phrase that tells the reader who is speaking and in what context. Quotations support or illustrate a claim already made — they do not substitute for argument.

### Quotations are followed by analysis
After a quotation, unpack it immediately in your own words. Do not let quotations stand alone as self-evident.

### Synthesis over quotation
The mature voice spends more words analysing sources than presenting them. After any quotation, the analysis must be at least as long as the quoted material. A passage that strings quotations together with thin connective tissue is not this voice.

### Quotation length
Long block quotations are used sparingly — only when the exact language of the source is essential to the argument. Most citations are short (one to three sentences) and tightly integrated into the prose.

---

## 6. Structural Conventions

### Section headers: declarative nouns or noun phrases
Not questions, not gerunds, not clever titles. The header names the concept.

> ✓ "Community well-being." / "Defining well-being."
> ✗ "How Does Housing Affect Community?" / "Understanding the Concept of Well-Being"

### Preambles open with a concrete observation or scenario
Section openings begin with a grounded, specific claim before ascending to the abstract. They do not open with broad definitional statements or context-setting throat-clearing.

### Tension is named explicitly
When the argument contains a genuine internal tension or contradiction, name and confront it rather than paper over it.

---

## 7. Tone

### Confident without being aggressive
Assert positions. Do not qualify assertions into oblivion, nor overstate them as absolute truths.

### Morally serious without being preachy
The Guidebook is explicitly about human dignity and access rights — but it does not lecture. The ethical stakes are stated clearly, and then the argument does the work.

### Soft imperative register
Specifications and recommendations use consequence-based framing rather than authority-asserting mandates. The Guidebook is an advocacy project — not a regulation, a standard, or a clinically validated protocol. It does not command; it equips. It describes what evidence supports, what populations require, and what happens when provisions are omitted.

> ✓ "Omitting this provision removes future adaptability at a cost multiplier of 5–20×."
> ✓ "Where no individual assessment is available, the population-informed median is the appropriate starting point."
> ✓ "This guidebook treats DAR as mandatory throughout — not because external authority requires it, but because the evidence is unambiguous."
> ✗ "This is mandatory." / "This document governs." / "This is non-negotiable." / "DAR shall be incorporated."

### Intellectually generous
Opposing views and tensions within the argument are acknowledged fairly. Do not strawman or dismiss; engage.

### Occasional humanity, tightly controlled
The personal voice surfaces occasionally — a wry observation at the limits of the argument, or an explicit acknowledgement of a tension. These moments are brief, well-placed, and never cutesy.

---

## 8. Framing Standards

This section governs how disability, access, and authority are framed throughout the Guidebook. Violations carry credibility and legal risk.

### Social model alignment
Disability is the mismatch between a person's impairment and an environment that has not been designed to accommodate it. It is not a property of the person. All Guidebook prose must reflect this.

> ✓ "The design excludes wheelchair users." / "The environment creates a barrier for people with low vision."
> ✗ "Wheelchair users cannot access the space." / "The building is inaccessible to people with dementia."

### CRPD alignment
Access is a right, not an accommodation or a favour. CRPD Article 9 (185 States Parties) establishes this. Language that frames accessible design as charitable provision, special treatment, or added cost is inconsistent with this framework.

> ✓ "Accessible design fulfils the CRPD Article 9 obligation."
> ✗ "Accommodating disabled users adds cost." / "Special provisions for wheelchair users."

### Disability language
- Identity-first language (autistic, Deaf) and person-first language (person with a disability) are both acceptable — follow the usage of the population being discussed.
- Do not use: "wheelchair-bound," "confined to a wheelchair," "suffers from," "afflicted by," "special needs."
- Population codes (MOB, VIS, DEM, NDV, etc.) are acceptable throughout.

### Epistemic authority — do not overclaim

The Guidebook is an advocacy project. It synthesises evidence and equips readers with the questions they need to ask about how to design for accessibility depending on the circumstance. It is not a regulation, a standard, a clinically validated protocol, or a registered body. Language that implies otherwise creates legal risk and undermines credibility.

Replace authority-asserting language with consequence-describing or evidence-locating language:

| Avoid | Replace with |
|---|---|
| "this document governs" *(asserting authority over external instruments)* | "this guidebook recommends" |
| "this document governs" *(over statutory requirements)* | "this guidebook recommends provisions above the statutory floor" |
| "shall be" *(blanket specification voice)* | mode-appropriate construction (see §8.1) |
| "mandatory" *(where the Guidebook has no authority to mandate)* | describe the consequence of omission, OR "this guidebook treats X as mandatory throughout" (locating the mandate in the Guidebook's recommendation, not in external authority) |
| "non-negotiable" | describe why the provision matters |
| "resolution protocol" / "decision framework" *(as self-description)* | "reasoning guidance" / "reasoning sequence" |
| "best-practice standard set by this guidebook" | "best-practice level recommended by this guidebook" |
| "authoritative bibliography" | "consolidated bibliography" |
| "operates above" *(the code floor)* | "recommends provisions above" |
| "DAR is mandatory" *(without locating the mandate)* | "this guidebook treats DAR as mandatory at every tier" or "DAR is treated as mandatory throughout this guidebook" |

*Acceptable:* "mandatory" when citing an external mandate (statutory, standards body, treaty obligation, including CRPD General Comments). "This document governs" when describing internal document hierarchy (e.g. Part 4 governs over Part 8 where they conflict). "Resolution protocol" when referencing an external protocol (PEEP, FM, Motionspot). "Shall" when quoting code or standard text directly. **Cross-references that locate a mandate elsewhere in the guidebook** (e.g. "OT assessment mandatory (Part 9 §9.10 trigger)") do not require local location — the cross-reference itself locates the mandate, provided the destination section locates it correctly.

### §8.1 Tier-Appropriate Specification Voice

The blanket "shall be" convention is retired (project-standards 2026-04-26). Specification voice locates authority appropriately to the mode of the design hierarchy:

| Tier | Authority | Canonical construction |
|---|---|---|
| **Universal Mode** (Universal Design / Code Compliance) | The code | "Code requires [value] per [standard]" · "[Standard] specifies [value]" |
| **Population Mode** (Population-Informed Inclusive Design) | The evidence | "[Evidence tier] evidence supports [value]" · "Best practice based on [N] jurisdictions and [evidence tier] evidence is [value]" · "The Population-Mode range is [value]–[value]; the population-informed median is [value]" |
| **Person Mode** (Person-Specific Co-Design) | The OT and the individual | "OT assessment resolves the individual's own need, informed by the [range]" · "Resolved through co-design with the OT and the occupant, scaffolded by — not bounded by — the Population-Mode range" |

**Worked examples:**

| Bad (authority-asserting blanket) | Good (mode-located) |
|---|---|
| "Grab bar diameter shall be 32–35 mm." | *Population Mode:* "Tier 3 evidence (Sanford 2010; AOTA 2018) supports a grab bar diameter of 32–35 mm. Population-Mode default: 33 mm. Person Mode: OT assessment resolves the individual's own need, informed by that range, based on grip aperture and pinch strength." |
| "Threshold height shall not exceed 6 mm." | *Universal Mode:* "Codes across all 24 jurisdictions reviewed require maximum threshold height ≤13 mm; ISO 21542 specifies ≤6 mm. *Population Mode:* Tier 3 evidence (Pavol et al. 2001) shows thresholds above 6 mm intercept gait trajectory in older adults; this guidebook recommends ≤6 mm." |
| "Acoustic absorption shall be installed in all dining areas." | *Population Mode:* "Tier 3 evidence supports STI ≥ 0.60 in dining areas serving older adults and HoH populations. Acoustic absorption is the primary delivery mechanism; specific product selection resolves at Person Mode against the room's acoustic envelope and the operator's maintenance regime." |
| "DAR shall be incorporated at construction stage." | "This guidebook treats DAR as mandatory at every mode — Universal Mode through Person Mode — because construction-stage provisions preserve future capacity at negligible cost, whereas retrofit costs are 5–20× higher (see Part 11). The mandate is the guidebook's; it is not external." |

**The tier-located voice is not a length penalty.** It is a precision gain: the reader knows where the value comes from and how much weight to place on it. In tabular Part 4 specifications, the tier locator can be terse — `[Tier 3, GRADE moderate]` after the value, with prose framing in the surrounding text.

**When mode location can be implicit:** within a sustained Population Mode passage where every value is Population-Mode-evidence-located, the construction can compress: "Population Mode best practice for corridor width is 1500 mm; the population envelope is 1200–1800 mm." The first sentence locates the mode; subsequent sentences can omit the locator without ambiguity.

### §8.2 Voice Convention Patterns

Two patterns honor the advocacy identity rule without sacrificing prose voice or table information density. The choice between them is a question of locality, not of doctrinal weight — both are valid.

**Pattern A — Inline location.** Locate the mandate or recommendation directly in the sentence or table cell where it appears.

> "This guidebook treats DAR as mandatory at every tier."
> "Sensory quiet room treated as mandatory by this guidebook on every floor plate (A-16)."
> "Fragrance-free policy: treated as mandatory by this guidebook in all NDV-designated spaces."

Two equivalent constructions exist:
- "This guidebook treats X as mandatory" — subject-driven; preferred for opening statements and prose where the Guidebook's voice is foregrounded
- "X, treated as mandatory by this guidebook" / "X treated as mandatory by this guidebook" — appositive or compressed; preferred for inline mid-sentence location and dense table cells

Use Pattern A for: prose passages; short table cells; bullet lists; inline annotations within longer sentences.

**Pattern B — Umbrella convention.** A single voice convention note covering an entire section or matrix, declaring how authority-claim language operates throughout. Per-cell or per-line location is then unnecessary within that scope.

> Example — Part 1 §1.4.3 table column header: change `"DAR"` to `"DAR (this guidebook)"`. The column header locates the mandate for every row in the column.
>
> Example — Part 7 §7.0 voice note: "Where this Part refers to a provision as 'mandatory' — including in the §7.1–§7.7 matrix tables and supporting prose — the mandate is this guidebook's recommendation, not an external regulatory mandate, except where a specific jurisdictional code or standard is cited inline."

Use Pattern B for: dense matrix tables where per-cell location would degrade information density; section openings governing many subordinate claims; opening statements of a structured part.

**Density argument for choosing Pattern B over Pattern A.** Per-cell location in a matrix table forces every cell to carry a location phrase, reducing table density and making cells unreadable at scan speed. The umbrella convention preserves table density, locates the authority claim at the appropriate scope (section or matrix), and gives the reader a single trustworthy framing. Apply Pattern B whenever a matrix or table contains 5+ instances of the same authority-claim category.

**Both patterns required across guidebook.** Some sections will use Pattern A in prose and Pattern B in adjacent matrix tables. The two patterns interlock — the umbrella does not replace the inline; it covers the table, the inline covers the prose.

**What Pattern B does not do.** Pattern B does not authorize introducing authority-asserting language inside the umbrella scope. It declares how language *already there* is to be read. Use Pattern B to clarify, not to license.

### §8.3 Co-1 Voice Patterns

Co-1 evidence (lived experience and participatory design research; co-primary with Tier 1 OT clinical research per the Evidence Hierarchy) requires its own voice patterns within the §8.1 tier-appropriate construction framework. The four canonical patterns are specified in `governance/co1-operational.md` §5; summary below.

**Pattern Co-1-A — Single Co-1 source citation.** Use when one Co-1 source supports the claim.

> "[Source name] documents [finding]." OR "[Source name] ([year/citation]) shows [finding]."
> Example: "*DSDG* (DeafSpace Design Guidelines, Gallaudet 2010) documents that signing-space corridors should be a minimum 2440 mm wide where ASL signing groups are anticipated."

**Pattern Co-1-B — Multi-source Co-1 synthesis.** Use when the claim is the guidebook's synthesis across multiple Co-1 sources.

> "Co-1 sources document [claim]; sources cited: [list]." OR "Co-1 evidence from [sources] supports [claim]."
> Example: "Co-1 sources document a population-level preference for matte over glossy surfaces in dementia-primary residential and care settings; sources cited: *DSDC EADDAT* (Stirling 2022); *Dignified Design 22 Elements* (Stirling 2024)."

**Pattern Co-1-C — Tier 1 / Co-1 convergence.** Use when Tier 1 OT clinical research and Co-1 evidence converge on the same value or finding.

> "Tier 1 OT evidence ([sources]) and Co-1 sources ([sources]) converge on [claim]."
> Example: "Tier 1 OT evidence (Murgia 2023) and Co-1 sources (*DSDG* Gallaudet 2010; *PVA Accessible Home Design* 2021) converge on RT60 ≤0.6 s for shared-use teaching spaces serving DEAF and HoH populations."

**Pattern Co-1-D — Tier 1 / Co-1 divergence.** Use when Tier 1 and Co-1 diverge. Both are presented; divergence is documented; synthesis approach is specified per parameter.

> "Tier 1 OT evidence ([source]) shows [finding-1]. Co-1 sources ([sources]) document [finding-2]. The Population-Mode design range encompasses both: [range]. [Synthesis approach.]"

**Pattern selection rule.** Apply in order; if multiple patterns apply, the one furthest down the list governs (Co-1-D > Co-1-C > Co-1-B > Co-1-A).

**What Co-1 voice rules out:**

| Failure | Replace with |
|---|---|
| "Lived experience suggests..." (no source) | Pattern Co-1-A or Co-1-B |
| "Disabled people prefer..." (aggregate claim, no source) | Pattern Co-1-A or Co-1-B with specific source |
| "DSDG confirms our recommendation..." (implies Co-1 endorsement of synthesis) | "DSDG documents..." (Pattern Co-1-A) |
| "Co-1 evidence supports this guidebook's position" (Co-1 endorsement of position) | "Co-1 sources document [finding]; this guidebook's specification is based on [synthesis reasoning]" |
| Author identity as Co-1 substitute | Remove the identity-as-Co-1-substitute claim entirely (per `governance/co1-operational.md` §3.3) |

---

## 9. What to Avoid

| Avoid | Reason |
|---|---|
| Throat-clearing openers | Lead with substance |
| Hedging adverbs (somewhat, relatively, perhaps) | Dilutes the voice |
| Summary conclusions that merely recap | Synthesise upward or don't conclude |
| Back-loaded sentences | Main clause first |
| Bullet-point prose in argumentative sections | Use paragraphs; bullets for reference lists only |
| Rhetorical questions as section openers | Not in this register |
| "It is important to note that…" | Cut and make the point directly |
| Passive constructions hiding agency | Name who argued it |
| Dummy subjects ("it is…", "there is…") | Replace with a real subject |
| Vague category nouns | Name the specific thing |
| Prepositional throat-clearing | Cut phrases that delay the subject |
| Medical model framing | Disability is not a property of the person |
| Authority-asserting mandates | The Guidebook recommends; it does not command |
| **"Shall be" as blanket spec voice** | **Use mode-appropriate construction (§8.1)** |
| **"X is mandatory" without locating the mandate** | **Either cite the external authority or attribute to the Guidebook explicitly** |
| **"Operates above the code floor"** | **"Recommends provisions above the code floor"** |

---

## 10. Quick Calibration Test

Before finalising any passage, check:

1. Does every paragraph open with a declarative topic sentence?
2. Is the main clause of each sentence doing real work?
3. Are qualifications placed *after* the claim, not before?
4. Does the section conclusion generalise upward rather than recap?
5. Is there any hedging vocabulary that can be cut?
6. Canadian spelling throughout?
7. Does the first person appear where authorial ownership is appropriate?
8. Are dummy subjects eliminated in favour of real subjects?
9. Are specific things named precisely?
10. Does the framing locate disability in the environment, not the person?
11. Does the language assert only the authority the Guidebook actually has?
12. **Is every specification voice tier-located? (Code requires / Evidence supports / OT determines)**
13. **Are mandate claims either externally cited or explicitly located in the Guidebook's own voice?**

---

## 11. Micro-Level Sentence Grammar

### Subject–verb alignment
Subjects are almost always explicitly named. Dummy subjects ("it," "there") are replaced with a real subject doing real work.

### Relative clauses
Placed immediately after the noun they modify, never dangling. "That" for restrictive; "which" for non-restrictive.

### Conditional constructions
Lead with the result when the result is the main point: "The specification resolves to the individual's assessed value" rather than "Once the OT assessment is complete, the specification resolves…"

### Prepositional phrase placement
Front-loaded prepositional phrases only when the context is necessary to parse the main clause. Cut phrases that delay the subject.

### Pronoun reference
Clear and unambiguous. Name parties on first reference; use pronouns only when the referent is unambiguous.

### Enumerated constructions in prose
Use "(1)…(2)…(3)" in parenthetical form within prose, or — for three or more complex items — a bolded topic header followed by a paragraph of detail. Bullet-point prose in argumentative sections is not this voice.

---

## 12. Framing Audit Protocol

*Use this section when called as a QA tool — i.e. when asked to check framing, audit language, or run a framing review. Not required for every drafting pass.*

**Intake:** ≤500 lines. Full document → process in chunks.
**Passes:** 2. After Pass 1: ground in CRPD Article 9 + social model definition + advocacy identity Core Doctrine before Pass 2.

### Flag categories

| Code | Flag | Examples |
|---|---|---|
| MEDICAL_MODEL | Diagnosis as design rationale | "blind people need…", "persons with dementia require…" |
| COMPLIANCE_COST | Disability as cost | "accommodation expense", "cost of providing access" |
| PASSIVE_CENTERING | Disability as problem | "inaccessible to wheelchair users" → "design excludes…" |
| ACCOMMODATION_BURDEN | Disability as add-on | "special needs", "accommodating disabled people" |
| CAPABILITY_DEFICIT | Deficit language | "suffers from", "wheelchair-bound", "confined to" |
| CRPD_INCONSISTENT | Rights framing absent | access as charity/accommodation, not right |
| UNIVERSAL_EROSION | Universal design undermined | "disabled-friendly features", "special accessible route" |
| BAR_IN_VOLUME_I | BAR reference outside Supplementary Volume | Any BAR, bariatric, or large body size reference in Parts 1–12 or core matrices |
| MARKER_FRAMING | Evidence marker misuse | ● with no citation; ○ without gap disclosure; marker on non-prescriptive text |
| AUTHORITY_CLAIM | Guidebook asserts authority it lacks | "mandatory" *(unlocated)*, "non-negotiable", "this document governs" *(over external)*, "shall be" *(blanket)*, "operates above the code floor", "resolution protocol" *(as self-description)*, "X is mandatory" *(no external citation, no Guidebook attribution)* |
| TIER_VOICE | Specification voice does not locate mode | "Grab bar diameter shall be 32–35 mm" *(no tier locator)*; mixing Universal Mode and Population Mode voice in one sentence |

Do not flag: "people who use wheelchairs" · population codes (MOB, VIS, etc.) · identity-first language (autistic, Deaf) · "mandatory" when citing external mandates · internal document hierarchy references · "shall" when quoting code text directly · "must be" describing design requirements (not Guidebook self-mandates) · negative-example "shall be" used to criticize a vague brief · negative-example "non-negotiable" used in scare quotes or to criticize an over-claim · "mandatory" when followed by an explicit cross-reference to another guidebook section that locates the mandate (e.g. "OT assessment mandatory (Part 9 §9.10)") · "mandatory" when describing a determination or selection process rather than a mandate (e.g. "which Part 4 items are mandatory") · "mandatory" in jurisdictional comparison table cells alongside a jurisdiction code · "mandatory" inside a properly-applied Pattern B umbrella scope (see §8.2).

### Steps
1. Scan for all flag categories. List: exact quote · location · proposed code.
2. Assign severity: 🔴 HIGH (credibility or legal risk) · 🟡 MED (ambiguous) · 🟢 LOW (editorial). Draft reframe.
3. Pass 2: re-read CRPD Art.9 + social model definition + advocacy identity Core Doctrine. Confirm/upgrade/downgrade each Pass 1 flag.
4. Output:

| ID | Location | Flag | Original Text | Severity | Suggested Reframe |

Claim objects (YAML) — one per flagged item.
Summary: X flags — Y 🔴 / Z 🟡 / W 🟢 · Regression risk: HIGH / MED / LOW / CLEAN

---

## 13. Authorial Fingerprints — Regulatory-Interpretive Register

*Corpus: professional correspondence, Jordan Elias to the City of Surrey Engineering Department re BP 24-66404 / DP 23-0181, June–July 2026 (nine authored messages). Added 2026-07-24.*

This section exists for **authorship fidelity**. Sections 1–12 specify what good Guidebook prose does; this section specifies what makes prose recognisably Jordan's. Where the Guidebook reasons about a code, a bylaw, a standard, or a definition — which is most of Part 4, most BPC reasoning, and every jurisdictional comparison — these are the moves to reproduce.

The corpus is unusually good evidence because the subject matter matches the Guidebook's: reading regulatory text closely, applying it to a specific set of facts, and identifying where the text does not resolve.

### 13.1 Quote the instrument, cite the clause, then apply it

Name the instrument and the clause number, quote the operative text verbatim, then apply it to the specific facts. Never paraphrase a governing text and then treat the paraphrase as the authority.

> "In the bylaw you cited, I note that Clause 36.1 states 'The General Manager, Engineering may waive any of the requirements of Section 36 of this By-law if the General Manager, Engineering deems the cost of the replacement excessive.' The project's total construction value was set at $350,000 in 2023."

The verbatim quotation does the work: the discretion in "may waive" and the trigger in "deems the cost excessive" are both load-bearing, and a paraphrase would lose them. This is the correspondence-register form of §8.1 Universal Mode ("Code requires [value] per [standard]").

### 13.2 The attributed reading

When the claim is an interpretation, attribute the reading, state the reason that makes it falsifiable, and invite correction.

> "Our developable area is 0.114 hectares, and my reading of Part 4, Article 9 is that we would not be subject to ESC because the threshold is 0.4 hectares or excavation of 3 m or more. Please let me know if I am missing any documentation."

Three parts, all required: the fact (0.114 ha), the attributed reading ("my reading of [instrument, article] is that…"), and the threshold that would defeat it (0.4 ha / 3 m). The invitation to correct is not politeness — it names the class of thing that would change the conclusion.

This is the register the advocacy-not-authority doctrine needs. It asserts a position and simultaneously shows the reader how to check it, which is the Guidebook's stated purpose in a single sentence shape. Prefer it over both bare assertion and hedging.

### 13.3 The exhaustive conditional fork

Where a governing text is ambiguous, do not argue for the preferred reading. Enumerate the available readings and carry each one to its consequence. The ambiguity becomes the thing that has to be resolved, and the author never has to claim an authority they do not have.

> "Redevelop explicitly mentions 'non-residential roof replacement, façade, or building envelope.' Does this mean that the total building value for Bylaw 16610 is limited to the scope of work outlined in the building permit for the roof, façade or building envelope?
> **a.** If yes, then why is the clause requiring a storm service connection being triggered?
> **b.** If no, then why does the definition of 'redevelop' mention roof replacement, façade or building envelope? Wouldn't we be able to bypass this by submitting one building permit application for the exterior work then later submitting a tenant improvement permit?"

This is the sharpest instrument in the corpus and the closest sentence-level expression of the project's first rule — *the purpose of this guidebook is to get people to ask the right questions*. Both branches are followed honestly, including the branch that favours the author.

**Guidebook application:** jurisdictional conflicts, standards that contradict each other, definitions that do not resolve, and any cell where the evidence is genuinely indeterminate. Reach for the fork instead of manufacturing a settled answer. Where the fork exposes a real gap, it routes to the gap register rather than to a `stated` cell.

### 13.4 Definitional challenge — name the term and its instrument

When the disagreement is definitional, say so, and name the term in quotation marks alongside the instrument that defines it. Do not argue about the application of a term whose definition is unsettled.

> "I have been asked to return to you and seek clarification about the definitions for 'building value' in Bylaw 17850 and 'redevelop' in Bylaw 16610."
> "I would appreciate confirmation of the City of Surrey's understanding of what constitutes a 'building drain'."

The companion move is the **inline gloss** — parenthetical `(i.e. …)` defining a term at the point of use, so the reader knows which sense is operative:

> "The estimated cost (i.e. worth of all construction related to the roof replacement, façade, or building envelope) is under $100k."

### 13.5 Factual predicate, then consequence, then the scoped ask

Establish the facts first, one fact per sentence, in short declaratives. Mark the consequence with a connective. Then make the ask, enumerated and bounded. Close by generalising upward.

> "The project's scope is the exterior and renewal of an existing building, not new construction. All existing drainage infrastructure is to remain, and the asphalt work is patch-and-repair. […] We are not proposing to regrade, expand upon, or change any impervious areas, **which in turn means that** our proposed work is not changing the volume, rate or path of stormwater leaving the site.
>
> We ask that the City of Surrey waive its engineering requirements for **(a)** the potential replacement of a storm service connection, and **(b)** the installation of a water quality treatment facility. The site has drained the same way for the entirety of Soul Foods' 34-year tenancy, and it would continue to do so if the renovation were unable to proceed."

Three things to reproduce: the facts arrive before any conclusion is drawn; the ask names exactly what is being asked for and nothing more; the closing sentence is a counterfactual that generalises the argument rather than recapping it (§1, *closing with synthesis*).

### 13.6 Structural roadmap — permitted when it is specific

A sentence announcing the shape of what follows is **not** throat-clearing when it states the actual count and structure. It is throat-clearing when it gestures.

> ✓ "I have one process question and a response to each of your two comments below."
> ✗ "I'd like to raise a few things about your comments."

The paired move is to **reprise the interlocutor's point as the topic sentence**: "Your first comment concerns the status of the existing storm service connection." · "Your second comment refers to a water quality / sediment control facility being installed on-site." Use this in reasoning docs answering an audit finding and in responses to critique.

### 13.7 What does *not* transfer

The corpus is correspondence with a permitting authority. Three things in it are artifacts of that relationship and must not reach Guidebook prose:

| Corpus pattern | Why it does not transfer |
|---|---|
| Courtesy scaffolding — "Thank you as always for your continued help", "I'd be happy to set up a brief call", salutations and sign-offs | Correspondence furniture. Never Guidebook prose. |
| Deference to a decision-maker — "we would appreciate the City's consideration of this clause" | The Guidebook petitions no one. It addresses readers, not adjudicators. Asking a reader's indulgence is not this voice. |
| Advocate's "we/our" holding a position — "Our developable area is 0.114 hectares", "We ask that…" | Correct when representing a client. In the Guidebook, positions belong to *this guidebook* and interpretive acts to *I* (§4). An editorial "we" obscures which. |

### 13.8 Corpus corroboration of existing rules

The corpus independently confirms rules previously asserted without a documented basis. These are now evidenced, not stipulated:

| Rule | Corroborating instance |
|---|---|
| §3 em-dash — sets off a conclusory clause, proper character, unspaced | "all exterior changes to the building are façade treatments—there are no structural changes" |
| §4 precision naming | Clause numbers, dollar figures, hectares, dates, and named parties throughout; never "the bylaw" where "Clause 36.1" is available |
| §4 connective "In turn…" | "which in turn means that our proposed work is not changing the volume, rate or path…" |
| §11 enumerated constructions `(1)…(2)…` in prose | "(a) the potential replacement of a storm service connection, and (b) the installation of a water quality treatment facility" |
| §1 closing with synthesis, not summary | The 34-year-tenancy counterfactual closing the waiver request |
| §2 no padding sentences | No instance in nine messages of a sentence that does not carry a fact, a claim, or a question |
| `prose-style-checker` soft-imperative subjunctive | "All existing drainage infrastructure **is to remain**" — the "to be + condition" construction, unprompted, in the author's own hand |

### 13.9 Calibration — regulatory-interpretive passages only

Where a passage reasons about a code, standard, bylaw, or definition:

1. Is the governing text quoted verbatim with its clause locator, rather than paraphrased?
2. Is every interpretation attributed, with the fact that would defeat it named?
3. Where the text is ambiguous, are the readings forked and both branches followed — including the unfavourable one?
4. Are defined terms quoted and located in the instrument that defines them?
5. Do the facts arrive before the conclusion, and is the ask bounded?
6. Has all courtesy scaffolding, deference, and advocate's "we" been stripped (§13.7)?

---

## Source Corpora

- Email archive, Jordan Elias (2019–2026): 500+ sent emails across professional, institutional, medical, and personal-professional contexts
- Elias, Jordan. *Expand/Contract: Studies in Medium- to High-Density Adaptable Housing Techniques*. MArch thesis, University of British Columbia, 2022.
- Elias, Jordan. "The Architecture of Domination in Palestine." ARCH 505C paper, University of British Columbia, December 2018.
- Elias, Jordan. "Spectacularly Bereft Architecture." ARTH 480 paper, University of British Columbia, April 2019.
- Claude conversation history, Jordan Elias (2025–2026): workflow and project management communications showing consistent register in written instruction
- Regulatory correspondence, Jordan Elias to City of Surrey Engineering Department (June–July 2026): BP 24-66404 / DP 23-0181 thread, nine authored messages. Basis for §13. Value to this skill is subject-matter match — sustained close reading of bylaw text applied to a specific fact pattern, which is the register most of the Guidebook's specification and BPC reasoning work operates in.

## Doctrinal anchors (operative as of 2026-04-27)

- **Advocacy identity** — Core Doctrine 2026-04-26 19:25. The guidebook is an advocacy project, not an authority. See `references/project-standards.md`.
- **Tier-appropriate specification language** — Core Doctrine 2026-04-26 19:25. Blanket "shall be" retired. See §8.1 above and `references/project-standards.md`.
- **Design Modes** — Core Doctrine pre-session. Universal Mode / Population Mode / Person Mode with DAR mandatory at every mode (mandate located in this guidebook).
- **Evidence Hierarchy** — Core Doctrine 2026-03-19; elevated 2026-04-24. Tier 1 + Co-1 co-primary.
