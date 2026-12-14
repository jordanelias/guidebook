# All-direction research pipeline: a design from the premise

Date: 2026-12-14. Status: the design layer of a premise check. This was written from the owner's brief alone,
without reading the existing machinery, so it can be compared with that machinery and not shaped by it.
Assumptions are tagged `[ASSUMPTION: … — basis]`; uncertain points are tagged `[CONFIDENCE: …]`.

---

## Premises

This section comes first because it is meant to be used on its own: to check existing machinery against what the
owner expects. It speaks of concepts and expectations, not tables or code. §1 onward is the design that follows from
it; §5 gives the concrete, runnable form of each behaviour listed here.

**Corrections 2026-12-14** (delegated resolution OD-141; each rests on owner words recorded in
`references/project-standards.md`, headings given). The cards below are left as the blind design wrote them; where a
card and this list differ, this list wins, and the owner's words win over both.
1. **Determinations** (pipeline premise "computed … rather than written by a model"; Specification Purpose, "Must
   never: Be written by a model", behaviour 1; R12 in §1; §2.6): the state and marker are computed; where context
   decides which value is the ideal, an Opus-class-or-above model chooses by pointing at recorded figures with its
   reason, never typing a value; the owner vets the result. "Owner answers 2026-12-14", answer 3; OD-136.
2. **Codes and standards** (pipeline premise "without letting them stand as evidence"; Specification "Must never: let a
   code anchor a determination"; §2.6 "T4–T6 never anchor"): a code value is evidence of a weaker grade, shown with the
   ◐ or ○ marker. Answer 5.
3. **Translation review** (pipeline premise "who translated and who reviewed it"; Base "Must conserve"; Evidence "hands
   on" and "Non-English"; Judgment "Receives", "Must never: judge a passage whose translation is unreviewed",
   "Non-English" and behaviour 1; Render "Must conserve" and behaviour 2; §3.4's "reviewed rendering" cells): machine
   translation is accepted for now; whether a person reviewed it is recorded, not required. Translation still runs
   before judgment. A translator still never reviews their own work (Base "Must never" and behaviour 3 stand). Answer 2.
4. **Scope of research** (Research Purpose "for each term in each language and jurisdiction"; §3.4 research "done"):
   only where there is literature, within the owner's priority set; research on a term in a pair ends when searches
   stop finding anything new. Answers 1 and 4; OD-138.
5. **The ideal** (§2.6 "the value supported by the most independent clusters"): best practice is not the most common
   or agreed value; the ideal is the most accommodating value found unless research shows it leads to worse results.
   "Owner rulings 2026-10-30".
6. **Single source and disagreement** (Specification "One source: … thin-basis mark", "Contradicting sources: a
   provisional state"; §2.6 "unresolved conflict makes the state `provisional`" and "one independent cluster … puts
   ⚠"): a single basis is stated as single, not marked thin for that reason (an unverified basis still takes ⚠);
   disagreement is shown, side by side where groups' needs oppose, and does not set the state ("provisional" is thin
   evidence, OD-10). Answer 9.
7. **Provisions** (Specification "give a provision a number" stands; §2.6 "Provisions … presented grouped"): that an
   item is provided is the subject of its page and is not graded; each statement of how to provide it carries its
   source's evidence tier. OD-137.
8. **Who reviews what** (Base "Must never: leave the owner to map …"; §3.5 "The owner never reviews translations,
   extractions or code. Nothing else needs the owner."): the owner also reviews proposed identity–need–ICF triples in
   batches, and vets determinations at the final stage. "Owner statement 2026-11-20 (second)"; answer 3; OD-140.
9. **Render's first screen** (§2.7): what is shown first is curated, and a row with no value is not shown; its gap is
   stated. "Owner statements 2026-12-02 and 2026-12-04" and "Owner rulings 2026-10-30".

### (a) The pipeline premise

The pipeline turns a list of terms, held in the database so the owner never has to ask for a topic, into design
specifications for disabled people that an English reader can trace, step by step, back to the search that found
each source and the copy of the source that was retrieved. End to end it must guarantee that nothing in the book was
written from memory, that every figure from another language stands beside its original with the names of who
translated and who reviewed it, that every search is kept with the expectation written before it ran, including those
that found nothing, and that every determination is computed from admitted evidence by a stated rule rather than
written by a model. It must search lived-experience and participatory work, syntheses and occupational-therapy
guidelines first, credit the disabled people who co-produced work as part of the evidence, and show codes and
standards beside the evidence without letting them stand as evidence of what disabled people need. It must evaluate
each finding beside the others on the same quantity, from other languages, other groups of disabled people and
related quantities, and show agreement, disagreement, harm, failure and gaps rather than settle them out of sight. It
must be able to say, by computation, what is finished and what is not, for every term and every stage. A systematic
reviewer would say it had failed if a search could not be repeated from its record, or if empty searches and
exclusions had disappeared; a research librarian, if any author, title or figure did not match the source as
retrieved; an editor of a standards reference, if a figure appeared with no traceable basis, no grade, or a grade the
stated rule does not produce, or if a reader could not tell a code's value from a research finding.

### (b) Premise cards

#### Base

- **Purpose.** Supply, before any research, what to research, the words for it in each language, the ways disabled
  people are named and served (identity, access need, ICF code with name), and the units in which quantities are
  compared.
- **Receives / hands on.** Receives the owner's scope and priorities, and later the new terms, units, quantities and
  unmapped populations other stages find. Hands on research topics with their native-language vocabulary, the common
  keys every later stage compares by, and the English renderings of foreign-language text.
- **Must never.** Judge evidence about a topic; invent a code, a name or a translation; let a translator review their
  own work; treat a provision (placement, installation, presence) as a measured quantity; leave the owner to map
  identities, access needs and ICF codes.
- **Must conserve.** Every original beside its rendering, with translator, reviewer and date; ICF codes with their
  names as published; identities as disabled people name them; the warrant for every mapping.
- **At the extremes.** *Nothing found*: a term with no equivalent in a language is recorded as such, with warrant, not
  skipped. *One source*: a mapping resting on one source stands, and its single warrant is visible. *Contradicting
  sources*: two renderings or two mappings are both kept, each with its warrant. *Non-English*: base is where English
  renderings come from.
- **Normal returns received.** A new term, an unparsed unit, a quantity with no parameter, a population with no lens,
  a disputed translation, search vocabulary that misses the literature.
- **Testable behaviours.**
  1. With the owner naming nothing, the machinery lists what to research next.
  2. For any identity, one request gives its access needs and ICF codes with names, each with a warrant.
  3. A self-reviewed translation, and an ICF code or name not in the published classification, are refused.
  4. A quantity recorded in one unit can be read in any compatible unit, and the recorded original is unchanged.
  5. A term raised by a later stage appears in base's work and keeps the term from being "done" until settled.

#### Research

- **Purpose.** Find, for each term in each language and jurisdiction, the sources that bear on it, in a way another
  researcher could repeat from the record.
- **Receives / hands on.** Receives terms with their native vocabulary, gaps from specification, and leads from
  evidence and judgment. Hands on candidate sources, each work counted once, with the search that found it and the
  reason it was kept.
- **Must never.** Run a search whose expectation was written after it; discard a search that found nothing; record
  any bibliographic detail beyond what the catalogue returned; search controlled research, grey literature or codes
  for a term before lived-experience work, syntheses and occupational-therapy guidelines; treat non-English
  peer-reviewed work as grey.
- **Must conserve.** Each query exactly as run, in its language; the order of searching; every exclusion and its
  reason.
- **At the extremes.** *Nothing found*: the empty search is kept and shown; repeated emptiness becomes a visible
  evidence gap, not a silent absence. *One source*: it goes forward and its references and citing works are followed.
  *Contradicting sources*: research does not choose; all go forward. *Non-English*: searched in the language's own
  vocabulary and carried forward like any other.
- **Normal returns.** To base: vocabulary that misses, new terms. Received: gaps, leads, requests to re-screen.
- **Testable behaviours.**
  1. A search with no prior expectation, or one written after the search ran, is refused.
  2. A search that found nothing is kept and appears in the rendered provenance.
  3. A controlled-research search for a term is refused until lived-experience, synthesis and guideline searches for
     it are recorded.
  4. An exclusion without a reason is refused.
  5. One work found by two searches, in two languages, is one candidate.
  6. For an unresolved determination, the machinery names the languages and strata not yet searched.

#### Evidence

- **Purpose.** Record what each source is and says exactly as the retrieved copy shows it, so that anyone can check
  the record against that copy.
- **Receives / hands on.** Receives candidate sources. Hands on a checked record of the source's identity, all its
  authors including co-producers, its study as stated, and verbatim passages and figures as printed, each with a
  reviewed English rendering.
- **Must never.** Write anything from memory; decide relevance, tier or admissibility; paraphrase where the verbatim
  text is needed; leave out a harm, failure or no-effect finding; put English where the original belongs; drop or
  add an author.
- **Must conserve.** The retrieval record; the original-language text; each figure as printed with its unit; author
  order; the source's own statement of co-production.
- **At the extremes.** *Nothing found*: a source that cannot be obtained is recorded as unobtainable, with the
  attempts, and stays visible. *One source*: recorded as fully as any other. *Contradicting sources*: each is recorded
  as it speaks, with no reconciling; two conflicting figures within one source are both recorded. *Non-English*: the
  original is kept, and an English rendering is made and independently reviewed before judgment reads it.
- **Normal returns.** To base: new terms, unparsed units, disputed translations. To research: leads. Within itself:
  re-fetch when a copy is lost or has changed. Received: requests to re-read.
- **Testable behaviours.**
  1. An author absent from the retrieved copy is refused.
  2. A source with no retrieval record is refused.
  3. A figure or passage not found in the retrieved text is refused.
  4. English text in the place of an original is refused.
  5. When an independent second reading of a figure disagrees, the figure is held back from any determination until
     the disagreement is settled.
  6. Co-producers named by the source are credited and appear on the rendered page.

#### Judgment

- **Purpose.** Decide, each time with a stated reason, what each recorded passage is evidence of, for which disabled
  people, how sound it is, and whether it is admitted.
- **Receives / hands on.** Receives checked records with reviewed English renderings, and base's keys. Hands on
  admitted claims, each tied to one quantity or provision and to at least one group of disabled people, with tier,
  soundness, the match between the people studied and the people served, and the reason.
- **Must never.** Retype a value instead of pointing at the recorded figure; judge a passage whose translation is
  unreviewed; grant lived-experience standing without credited co-producers; let a code stand as research; let
  language affect a grade; leave an admitted claim tied to no group of disabled people; be done by a model below the
  owner's floor where the owner's rule requires it.
- **Must conserve.** The link to the exact passage and figure; every reason given; disagreement between judges.
- **At the extremes.** *Nothing found*: a source with no salient passage is still recorded as judged, with the
  reason. *One source*: judged on its own merits; its being alone is synthesis's concern. *Contradicting sources*:
  each judged on its own; contradiction is not resolved here. *Non-English*: judged from the reviewed rendering beside
  the original, with the same standing as English work.
- **Normal returns.** To evidence: re-read. To base: missing quantity, unmapped population, new term, disputed
  translation. To research: leads, re-screen. Received: requests to re-judge.
- **Testable behaviours.**
  1. A claim on an untranslated or unreviewed passage is refused.
  2. There is no way to give a claim a value except by pointing at a recorded figure.
  3. Lived-experience standing for a source with no credited co-producer, and research standing for a code, are
     refused.
  4. Admission without a grade of the people studied against the people served is refused.
  5. Changing a source's language changes no grade.
  6. When the figure under a claim is corrected, the claim shows as needing judgment again.

#### Synthesis

- **Purpose.** Show what the admitted claims say together for each quantity and each group of disabled people, and
  how quantities and groups bear on one another.
- **Receives / hands on.** Receives admitted claims. Hands on agreements, disagreements, independence, and relations
  between quantities and between groups, each with a judged statement and its reason.
- **Must never.** Count one study as two; settle a conflict by leaving a claim out; change a judgment (it sends it
  back); supply a value; be written by a model below the owner's floor.
- **Must conserve.** Every admitted claim visible; every dissent; each claim's language of origin.
- **At the extremes.** *Nothing found*: no admitted claims means nothing to synthesize, and that is shown as a gap.
  *One source*: stated as a single basis. *Contradicting sources*: the conflict is recorded and explained, and both
  sides stay visible. *Non-English*: such claims sit beside English ones in common units.
- **Normal returns.** To judgment: re-judge. Lateral: to the synthesis of a related quantity or group.
- **Testable behaviours.**
  1. Two claims from one study or one author group count as one independent basis.
  2. Non-overlapping ranges for two groups on one quantity are found by the machine, not left to an agent to notice.
  3. Synthesis text from a model below the floor is refused.
  4. Claims from several languages on one quantity can be read together in common units.

#### Specification

- **Purpose.** Compute, for each quantity and each group of disabled people, the ideal within all the evidence, the
  value to choose, and the grade of its evidence, by a rule the owner has ratified.
- **Receives / hands on.** Receives synthesized evidence. Hands on determinations, each with a marker and a state,
  and the list of gaps.
- **Must never.** Be written by a model; let a code anchor a determination; hide that a basis is single or thin; give
  a provision a number.
- **Must conserve.** Reproducibility: the same inputs give the same output; a link to every input.
- **At the extremes.** *Nothing found*: the state is pending, shown as a gap, and sent back to research if research is
  unfinished. *One source*: a determination with the thin-basis mark. *Contradicting sources*: a provisional state,
  with both sides beneath it. *Non-English*: no different from English.
- **Normal returns.** Gaps to research.
- **Testable behaviours.**
  1. No command lets a model write a determination's value.
  2. Recomputing on unchanged inputs gives the same output; changing one admitted claim changes it, and the earlier
     published figure can still be reproduced.
  3. A quantity whose only evidence is codes and standards never receives the full-strength mark.
  4. Every determination carries a marker and a state, and every unresolved one is listed as a gap.

#### Render

- **Purpose.** Present each determination and everything beneath it to an English reader, without claiming
  correctness.
- **Receives / hands on.** Receives determinations and their provenance. Hands on pages for readers and a record of
  what was published, so a published figure can be reproduced; receives the owner's questions and sends them on.
- **Must never.** Show a figure that traces to nothing; show a figure without its mark; show a foreign-language figure
  without its original; hide dissent, harm, gaps or empty searches; treat a rendered page as the record.
- **Must conserve.** The chain from each figure down to its retrieval; the names of co-producers, translators and
  reviewers.
- **At the extremes.** *Nothing found*: the page shows the gap and the searches made. *One source*: the page says the
  basis is single. *Contradicting sources*: both are shown. *Non-English*: original beside English, with who
  translated and reviewed it and when.
- **Normal returns.** The owner's questions to any stage; a rendering fault to the stage whose record is at fault.
- **Testable behaviours.**
  1. From any figure on a page, a reader can follow the chain to the retrieved copy and its hash.
  2. Every foreign-language figure shows its original, its English rendering, translator, reviewer and date.
  3. Empty searches, harm and failure findings, dissent and gaps appear on the page.
  4. Correcting a record and rendering again changes the page; no committed page stands as authoritative.

---

## 0. Six working principles

These follow from the owner's rulings and keep the machinery small. Each later section relies on them.

- **P1. Forward work is computed from the rows; only a decision that sends work elsewhere is recorded.** "This source
  is ready for judgment" is a query over existing rows, never a queue entry. "Judgment finds this passage misread" is a
  decision an agent made, so it becomes a recorded return (§2.8).
- **P2. A correction is a new row that names the row it supersedes.** Nothing is edited in place. Every row that
  rests on a superseded row is stale by computation, so nobody has to remember to revisit it.
- **P3. Every verbatim string is held once, in its original language.** An English rendering is its own row that
  points at the original and names who translated it, who reviewed it, and when.
- **P4. A figure is held as printed.** The number parsed from it and its unit are recorded beside the printed string;
  a conversion to any other unit is computed when read, and never stored.
- **P5. Each stage writes only its own rows and points back at earlier ones.** A later stage never retypes a value an
  earlier stage holds.
- **P6. A model fills fields; the machine computes what it can.** Where judgment is needed, the writer constrains the
  answer to the schema's vocabulary and demands a warrant.

---

## 1. The premise as requirements

| # | Requirement | Owner's words it traces to |
|---|---|---|
| R1 | The work starts from a large list of concepts and terms, held in the database, so the owner never has to name a topic. | "a large list of concepts/terms to research"; "base is the substitute for me asking for a research topic directly" |
| R2 | Each term is researched across languages and across jurisdictions, using each language's own vocabulary. | "across languages and jurisdictions" |
| R3 | Research is done and recorded with academic rigour: every search logged verbatim with a prior expectation, zero-yield searches kept, Co-1, T2 and Co-2 searched first. | "perform research and record evidence with academic rigour"; standing rules |
| R4 | The output of research is rows in a database, not a document. | "the recording of information in databases rather than the collation and synthesis of source material into a master document" |
| R5 | What is recorded is shown to match what the source says, and the check leaves an artefact. Nothing bibliographic or numeric is written from memory. | "we verify we recorded things accurately"; fetch-first rule |
| R6 | Every non-English text the book relies on is translated into English, with the original kept beside it and the translator, reviewer and date recorded; translation finishes before judgment reads it. | "the base has to record all the translation work for me"; "we need to actually also translate the stuff from other languages so that i can actually see it"; "translation runs before judgment" |
| R7 | The mapping between disability identities, access needs and ICF codes (with names) is prepared once, in the database, and reused. | "i don't want to have to constantly map and cross-reference disability identities vs access needs vs ICF codes" |
| R8 | Units are converted by the machine so figures from different sources can be compared. | "this is also why we need to be able to convert units etc" |
| R9 | Evidence records; judgment vets for saliency and decides what evidence could not, including admissibility, each decision with its warrant. | "Evidence is the recording of our research, and Judgment is the vetting of it to show saliency"; "the judgment phase will adjudicate the missing domains/values/relationships/etc and thereby determine admissible" |
| R10 | Each finding is evaluated beside related findings: other sources on the same parameter, other languages, other lenses, other parameters it constrains. | "we evaluate things in context with other related things" |
| R11 | Judgments are synthesized; judged synthesis text is written only by an Opus-class model or above. | "synthesize judgments"; standing rules |
| R12 | Each determination is computed, keyed on a parameter crossed with at least one disability-lens, and states the ideal, the choice, and the grade of the evidence. | "determination means to determine the ideal within the context of all evidence factors and consequently what to choose and how to grade quality of evidence for it"; "a determination is computed, not written by a model" |
| R13 | Every specification carries its provenance down to the retrieval of each source. | "a comprehensive set of design specifications with provenance" |
| R14 | The book shows the information, including dissent, harm, failure and gaps, without claiming correctness. | "radically transparent … while simply PRESENTING information without claiming correctness myself" |
| R15 | Each stage is run by Claude agents writing through Python machinery into one SQLite database. | "extensive use of LLM Claude agents with an SQLite database and Python machinery for each stage" |
| R16 | Work can move in any direction between stages, and each such movement is a recorded, typed event. | "an all-direction pipeline using our existing phases/stages as a template" |
| R17 | Completeness ("comprehensive") is computed, per term and per stage, not asserted. | "a comprehensive set of design specifications" |
| R18 | Build as little as possible. | "we build as little machinery as possible to enact our goal" |

---

## 2. The pipeline

Shared by every stage, and therefore built once:

- **Session row**: who acted (agent role), which model, when, under which batch. Every written row points at one.
  [ASSUMPTION: the agent runtime can report its model identifier to the writer — basis: the model floor in R11 can
  only be held by a refusal if the model is known at write time; otherwise it is self-reported and a convention.]
- **Retrieval record**: URL, time, HTTP status, byte count, sha256, and where the payload is cached. The payload's
  extracted text is cached by sha256 outside the repository. [ASSUMPTION: payloads are kept privately so verification
  can be re-run — basis: R5 requires an artefact; a hash alone proves which bytes were read, not what they said.]
- **Return event** (§2.8).
- **A `supersedes` pointer** on every row kind that can be corrected (P2). This is a column, not a table.

### 2.1 Base

**Purpose.** Hold the terms, vocabularies, renderings, lenses and units that let research begin without the owner
naming a topic, and let every later stage compare like with like across languages, units and lenses.

**Reads.** Owner-approved scope; fetched reference files (the WHO ICF classification, glossaries, terminology
clauses of standards), each through a retrieval record.

**Writes.**
- *Term*: the English concept, its definition, its warrant, and its kind (parameter, provision, or general concept).
- *Parameter*: a measured quantity (e.g. ramp slope), its dimension (length, ratio, force, illuminance, sound level,
  time …) and canonical unit. *Provision*: a qualitative or spatial matter (placement, installation, presence). A
  provision is never a parameter.
- *Language*; *jurisdiction* (with the language or languages its instruments are written in).
- *Scope*: which research cells are in scope (§3.1). Owner-approved.
- *Term rendering*: the native-language term used to search, its warrant (where it is attested), translator,
  reviewer, date. Several renderings per term and language are normal.
- *Translation register*: the English rendering of any original-language string the project holds (a passage, a
  figure's surrounding text, a title), pointing at that original, with translator, reviewer, date, and method.
  [CONFIDENCE: medium — the owner placed "all the translation work" in base; passage translations therefore make base
  rows point at evidence rows. The row kind is the same wherever it is labelled; only the stage label is in question.]
- *Lens vocabularies*: identities (as named by disabled people, with source), access needs, ICF codes with their
  names as fetched.
- *Crosswalk*: identity ↔ access need, access need ↔ ICF code; each row with a warrant (a source pointer, or a
  judgment with reason and judge).
- *Unit*: symbol, dimension, conversion to canonical. Slope needs a non-linear conversion (ratio, percent, degrees),
  so conversion is a small function keyed by unit, not a factor column alone.

**Agents.** *Base curator* (Opus-class): proposes terms, parameters, provisions and crosswalk rows; may not invent an
ICF code or name, or a vocabulary term outside the schema. *Translator* (any capable class) and *reviewer* (an
independent instance in another session): may not be the same session. The owner approves scope and any new identity
term (population taxonomy is doctrine).

**Machinery.** One writer per row kind. Refusals: a rendering or crosswalk row without a warrant; reviewer equal to
translator; an ICF code or name not in the fetched classification; a parameter without dimension and canonical unit;
a unit without a conversion; English written into an original-language field. Computed: the conversion function; a
crosswalk view that prints, for any identity, its access needs and ICF codes with names and warrants (this is what
saves the owner the mapping); the next-cells view (§3).

**Verification.** ICF codes and names are compared with the fetched file by the machine. Translation review is a
second instance's signature on the row; base is not done for a term until its renderings are reviewed.

**Returns.** Forward: new in-scope cells appear in research's work list by computation. Received: `new_term`,
`missing_unit`, `missing_parameter`, `crosswalk_gap`, `retranslate`, `rendering_review` (§2.8).

### 2.2 Research

**Purpose.** For each in-scope cell, find the sources that speak to it, through searches logged verbatim with a prior
expectation, in the order Co-1, T2, Co-2 first.

**Reads.** Base (terms, renderings, scope); returns addressed to research; computed gaps from specification.

**Writes.**
- *Search plan*: the cell, the engine or catalogue, the language, the query verbatim, the renderings it uses, the
  stratum it targets, and the prior expectation (expected yield band and expected kind of source), written before it
  runs.
- *Search run*: the plan it executes, when, the result count as reported, and the retrieval record of the results
  page. A count of zero is an ordinary row.
- *Hit*: the citation exactly as the engine returned it, its rank, its identifier (DOI, URL).
- *Screening decision*: include or exclude, a reason from the vocabulary, the screener.
- *Lead*: a work named by a source (backward citation), citing it (forward citation), or named in a judgment; with
  the row that produced it. Leads become hits through a mining run, which is logged like a search.

**Agents.** *Searcher-screener* per language (Sonnet-class acceptable) [ASSUMPTION: the owner's model floor applies to
judged synthesis text, so research model class is a cost choice — basis: the brief names the floor only for that].
May not write any bibliographic field except as returned by the engine.

**Machinery.** Writers for plan, run, hit, screening, lead. Refusals: a run without a plan; a plan timestamped after
its run; a plan without a prior expectation; a plan targeting T1, T3 or T4–T6 for a cell before Co-1, T2 and Co-2
plans exist for it; an exclusion without a reason from the vocabulary. Computed: one candidate per work across hits
(normalised DOI or URL), so a work found in three languages is one candidate; the next-work view.

**Verification.** The retrieval record of each results page. A second screener re-screens a sample of exclusions,
and every exclusion of a candidate whose hit text suggests lived-experience or participatory work.
[CONFIDENCE: medium — the sample rate is an operating choice; the wrong thing it guards against is a Co-1 source
silently excluded at title screening.]

**Returns.** Forward: included candidates without a source row are evidence's work, by computation. Sent:
`rendering_review` (a rendering yields nothing where the expectation was high, or hits use a different native term),
`new_term`. Received: `lead`, `rescreen`, and the computed gaps.

### 2.3 Evidence

**Purpose.** Record what each included source is and says, exactly as the retrieved payload shows it, with originals
kept and English renderings beside them before judgment reads them.

**Reads.** Included candidates; payloads; base (units, language).

**Writes.**
- *Retrieval record* (shared) for each source payload.
- *Source*: title, year, venue, identifiers, language, document type as stated — each copied from the payload.
- *Author*: one row per author, in order, name and affiliation as printed; a co-producer row where the source states
  that disabled people co-produced the work, with the locator of that statement.
- *Study as stated*: design, study population, setting, jurisdiction, sample size, each as printed.
- *Passage*: a verbatim original-language string with its locator (page, table, figure). Every passage reporting a
  value, a harm, a failure, or no effect is extracted; harm and failure are not optional.
- *Figure*: the passage it sits in, the value as printed, the parsed number, the unit as printed and the base unit it
  parses to.
- *Term observation*: a concept seen in the source, verbatim and unjudged.
- English renderings of every non-English passage, title and figure context, through the translation register.

**Agents.** *Recorder* (Sonnet- or Opus-class); *verifier* (an independent instance that re-extracts figures blind);
*translator* and *reviewer* as in base. None may write a field from memory.

**Machinery.** Refusals: a source with no retrieval record; any bibliographic field, author name, passage or figure
string not found in the payload text (after normalising whitespace, hyphenation and diacritics); a figure string not
inside its passage; a figure unit not in base (raises `missing_unit`); English text in an original-language field.
Computed: the blind-extraction comparison (parsed number and unit must agree); judgment readiness (all non-English
passages of the source have reviewed renderings).

**Verification.** The payload match is the artefact: each stored string can be shown in the payload. This is what
stops invented co-authors; a populated-field check does not. Blind double extraction is required for every figure
that a determination reads (computed set) and deferrable for the rest. [CONFIDENCE: medium — scanned documents need
optical character recognition; its text output must itself be cached under a retrieval record and its errors can
produce false refusals.]

**Returns.** Sent: `new_term` (from term observations), `missing_unit`, `lead` (references and citing works),
`refetch` (payload missing, or a re-fetch hashes differently). An unobtainable source is recorded as such and stays
visible as a finding. Received: `reread`, `refetch`, `retranslate`.

### 2.4 Judgment

**Purpose.** Vet each recorded passage for saliency to a parameter or provision and to a disability-lens, and decide,
with a warrant, what evidence could not: tier where it cannot be derived, soundness, population match, admissibility.

**Reads.** Passages with reviewed English renderings, figures (and their computed conversions), source and study as
stated, base vocabularies.

**Writes.**
- *Claim*: the passage it rests on; its subject, a parameter or a provision (never both); its kind (recommends a
  value or range, finds a threshold, finds harm, finds failure, finds no effect, describes a provision); the figure it
  points at. A value is never retyped.
- *Lens link*: claim × identity, access need or ICF code; at least one per admitted claim. The crossing is judgment's
  output.
- *Appraisal*: tier (derived from document type and design as stated where the mapping is defined; judged with warrant
  otherwise); soundness rating with the appraisal tool used; population match: study population as stated against the
  population served by the lens (direct, partial, indirect, mismatch), on every admission.
- *Verdict*: admit, admit with caveat, exclude, or not salient, with reason from the vocabulary and warrant.
- *Not applicable*: a parameter does not bear on a lens, with warrant. This is the only judged input specification
  reads.

**Agents.** *Judge* (Opus-class). *Second judge* (independent instance) for every verdict on a source that is the sole
or deciding anchor of a determination (computed set); disagreements become `rejudge`. *Adversary* (Opus-class,
read-only) on a sample after each batch; it may raise returns, not write verdicts.

**Machinery.** Refusals: a claim on a non-English passage without a reviewed rendering; a claim whose value is not a
figure pointer; a subject not in base (raises `missing_parameter` or `new_term`); a figure whose unit dimension differs
from the parameter's; Co-1 without a co-producer author row and locator; T1–T3 for a regulatory document type (the
wall); an admission without a population-match grade; a judged row from a session below the model floor. The tier
derivation never reads the source's language, so non-English peer-reviewed work cannot fall into grey by language.
Computed: judgment done (every passage has a verdict; every admitted claim has a lens link; zero links after judgment
is reported as a defect).

**Verification.** The done view; the second-judge agreement record; the adversary's returns.

**Returns.** Sent: `reread`, `retranslate`, `missing_parameter`, `crosswalk_gap`, `new_term`, `lead`, `rescreen`.
Received: `rejudge`. Stale claims (their passage or figure superseded) appear in judgment's work list by computation.

### 2.5 Synthesis

**Purpose.** Put admitted claims together, per parameter × lens and across parameters, so each is evaluated in the
context of the others: agreement, disagreement, independence, constraint, and conflict between lenses.

**Reads.** Admitted claims, lens links, appraisals, converted values.

**Writes.**
- *Finding*: kind (converge, conflict, constrains, compounds, cross-lens conflict, method finding), its member claims
  (one row each, at least two), the judged statement text, its warrant.

**Computed, not written.** Per parameter × lens: the admitted claims from every language side by side with converted
values, tier spread, range, and independence clusters (claims sharing authors, dataset or study count once). Per
parameter: lenses whose admitted ranges do not overlap (conflict candidates the machine finds; the agent explains).

**Agents.** *Synthesist* (Opus-class or above; the only author of synthesis text).

**Machinery.** Refusals: a finding with fewer than two members, or a member not admitted; text from below the floor.
The computed views above.

**Verification.** Every conflict candidate has a finding or a recorded reason it is not one (done is computed).

**Returns.** Sent: `rejudge` (two "independent" claims are one study; a verdict looks wrong in context);
`link_attention` (lateral: a finding that one parameter constrains another reaches that parameter's synthesis).
Cross-language comparison needs no link: claims in every language share the parameter key and the canonical unit,
which is what base and translation exist to make possible.

### 2.6 Specification

**Purpose.** Compute, for each parameter × lens, the determination — the ideal within all the evidence, the value to
choose, and the grade of its evidence — by a rule the owner ratifies.

**Reads.** Synthesis views and findings, appraisals, verdicts, not-applicable rows.

**Writes.** Nothing judged. The determination is a function over the current rows. A *snapshot* is written only at
publication (§2.7).

**The rule** (a default for the owner to ratify, open question 3): only admitted claims count; T1, Co-1, T2 and Co-2
anchor at ●, T3 at ◐; T4–T6 never anchor and are shown beside the determination as the regulatory comparison; the
ideal is the value supported by the most independent clusters on the outcome that matters to the lens; unresolved
conflict makes the state `provisional`; one independent cluster or an unverified basis puts ⚠ in place of the circle;
no anchoring claim makes it `pending`; a not-applicable verdict makes it `not_applicable`; otherwise `stated`.
Provisions receive no computed value; their claims are presented grouped (open question 6).

**Agents.** None write. An agent may run the computation and read its output.

**Machinery.** One determination function; a gap view: every `pending` or `provisional` determination with the cells
and strata whose research is not done. A gap whose research is done is an evidence gap, and the book shows it.

**Verification.** Same inputs give the same output; every determination has a marker and a state.

**Returns.** Gaps go back to research by computation, not by event (P1): the gap view is part of research's work list.

### 2.7 Render

**Purpose.** Show each determination and everything beneath it to an English reader, from the database at the time of
rendering, without claiming correctness.

**Reads.** Determinations and the provenance chain.

**Writes.** *Snapshot*: the determination output, the rule's version (the commit), and a hash of its inputs, so a
published figure can be reproduced later. Rendered pages are output, never a record.

**Shows, per parameter × lens.** Value, marker, state; the regulatory values beside it, labelled as such; every
supporting and dissenting claim; harm, failure and no-effect findings; original text beside English with translator,
reviewer and date; each source with all authors, co-producers named; retrieval date and sha256; the searches run for
the cells, zero-yield ones included, with their prior expectations; gaps.

**Agents.** None write. The owner reads.

**Machinery.** One renderer. It refuses to emit a figure that does not trace to a snapshot row, an unmarked figure, or
a non-English figure without its original beside it.

**Returns.** Sent: `owner_query`, the owner's note on what was read, addressed to any stage.

### 2.8 Returns: the all-direction events

A return is one row: kind (from the schema's vocabulary), the row that raised it, the subject it concerns, the stage
it goes to, the reason, the session that raised it, and, when resolved, the row that resolved it or a closing reason
with warrant. An open return blocks "done" for its subject.

| Kind | Raised at | Goes to | Raised when | Resolved by |
|---|---|---|---|---|
| `new_term` | research, evidence, judgment | base | a concept is seen that base lacks | a term row, or declined with warrant |
| `missing_unit` | evidence | base | a printed unit does not parse | a unit row |
| `missing_parameter` | judgment | base | a source gives a quantity for no base parameter | a parameter row, or mapping to an existing one |
| `crosswalk_gap` | judgment | base | a stated population maps to no lens | a crosswalk row |
| `rendering_review` | research | base | a rendering misses the literature's term | a new or superseding rendering |
| `retranslate` | evidence, judgment | base (translation register) | a rendering is disputed | a superseding translation |
| `refetch` | evidence | evidence | payload missing or changed | a new retrieval record |
| `reread` | judgment, synthesis | evidence | an extraction is wrong or incomplete | a superseding passage or figure |
| `lead` | evidence, judgment | research | a work is named or cites the source | a hit through a mining run |
| `rescreen` | judgment | research | an excluded hit appears relevant | a superseding screening decision |
| `rejudge` | synthesis, second judge, adversary | judgment | a verdict appears wrong | a superseding judgment row |
| `link_attention` | synthesis | synthesis | a finding constrains another parameter | a finding on that parameter |
| `owner_query` | render (owner) | any | the owner asks about what was read | the target stage's row, or an answer with warrant |

**Computed, never recorded as returns:** forward readiness, staleness from superseded rows, gaps, conflict
candidates, independence clusters, conversions, derivable tiers, and done.

---

## 3. Orchestration at scale

### 3.1 The unit of work

A **research cell** is term × language for the academic strata (T1, Co-1, T2, Co-2, T3) and term × jurisdiction for
the regulatory stratum (T4–T6), because instruments belong to a jurisdiction and are written in its languages. This
avoids the full term × language × jurisdiction product. [ASSUMPTION: the list is in the hundreds of terms and tens of
languages and jurisdictions — basis: the brief says "large"; the design does not depend on the figure.] Whether every
term is researched in every language is open question 1.

### 3.2 Dividing the work

The axis of division changes at judgment. **Research, evidence and translation are divided by language**: the agent
needs the native vocabulary and catalogues. **Judgment, synthesis and specification are divided by parameter**: the
agent must see every language's evidence together. Translation before judgment is what lets the axis change.

### 3.3 Scheduling and resuming

One computed next-work view lists, per stage, what is ready: open returns first (they block done), then cells by the
owner's term priority (one value per term in base; the default is base order), and within a cell the stratum order.
A batch is a slice of that view for one partition (a language, or a parameter group). Partitioning by language or
parameter means two sessions do not take the same work, so no claim table is needed. [ASSUMPTION: parallel batches
emit migrations independently — basis: the database is one binary file that cannot be merged; identifiers must
therefore be allocated so two batches cannot collide, either namespaced by session or allocated when the migration is
applied.] A session resumes by reading the view; no state lives anywhere but the database.

### 3.4 What "done" means, computed

| Subject | Done when |
|---|---|
| Base, per term | definition with warrant; at least one reviewed rendering per in-scope language, or "no equivalent" with warrant; linked to its parameters or provisions; each parameter has dimension, canonical unit and a convertible unit set; no open base return. |
| Research, per cell | a run for each stratum in order, in each engine required for that language; every hit screened; depth-one citation mining run on every admitted source; no open research return. |
| Evidence, per source | retrieval record; every stored string matched in the payload; blind extraction agrees on every determination-bearing figure; every non-English passage has a reviewed rendering; no open evidence return. |
| Judgment, per source | every passage has a verdict; every admitted claim has a lens link, an appraisal and a population-match grade; no stale claim; no open `rejudge`. |
| Synthesis, per parameter × lens | every conflict candidate answered; findings where two or more admitted claims exist; no open `link_attention`. |
| Specification, per parameter × lens | a determination with marker and state; if `pending` or `provisional`, the gap names its unfinished cells or is shown as an evidence gap. |
| Term | all its cells and their sources done at every stage, and every determination it feeds done. |

"Comprehensive" is then a computed statement: every in-scope cell is done, and every remaining gap is shown.

### 3.5 Where the owner enters

1. Approve scope: terms, languages, jurisdictions, term priority (an English list).
2. Ratify doctrine: the determination rule, tier definitions, and any new identity term.
3. Answer open questions in §6.
4. Read rendered pages and raise `owner_query`.

The owner never reviews translations, extractions or code. Nothing else needs the owner.

---

## 4. Build list

In dependency order. E = essential, D = deferrable.

| # | What | Read by | Wrong thing that reaches the book without it | |
|---|---|---|---|---|
| 1 | SQLite database, append-only migration applier, rebuild from migrations | every stage | an unreproducible database; a hand edit no one can trace | E |
| 2 | Session row and one writer pattern (refuse, then write, stamped with session and model) | every writer | rows with no author or model; the model floor unheld | E |
| 3 | Retrieval logger, payload cache by sha256, text extraction | evidence writers, base ICF loader, render | a figure or author written from memory with nothing to check it against | E |
| 4 | Base row kinds and writers; ICF loader from the fetched file; unit conversion function; crosswalk view | research, judgment, synthesis, render | wrong ICF names; incomparable units; the owner left to map lenses by hand | E |
| 5 | Translation register writer (translator ≠ reviewer; original kept) | judgment, render | an English figure with no original; an unreviewed rendering judged | E |
| 6 | Research writers with the order and prior-expectation refusals; candidate de-duplication | evidence, render | unlogged or post-hoc searches; Co-1 searched last or not at all; one work counted as three | E |
| 7 | Evidence writers with the payload-match refusal; blind figure comparison | judgment, render | invented co-authors; a misread figure anchoring a determination | E |
| 8 | Judgment writers with refusals; tier derivation | synthesis, specification | Co-1 claimed without co-producers; a code anchoring at ●; non-English work graded grey; claims with no lens | E |
| 9 | Return event writer and resolver | next-work view, done views | a misread passage noticed and forgotten; new terms lost | E |
| 10 | Computed views: staleness, next work, done, coverage | agents, owner | determinations resting on superseded rows; "done" asserted; work repeated or skipped across sessions | E |
| 11 | Synthesis views (independence clusters, conflict candidates) and finding writer | specification, render | one study counted as several; cross-lens conflicts unseen | E |
| 12 | Determination function and the ratified rule, written down | render | a figure chosen by a model's prose; grades inconsistent between pages | E |
| 13 | Renderer and snapshot | the reader | a page with figures that trace to nothing; dissent and gaps hidden | E |
| 14 | One brief per agent role (curator, translator, reviewer, searcher, recorder, verifier, judge, synthesist, adversary) | agents | agents improvising scope and writing outside their stage. A convention, not code. | E |
| 15 | A short check list run over the database, each reporting how many rows it examined: stale rows feeding a snapshot, open returns on "done" subjects, admitted claims with no lens | the operator before publication | conditions that arise after write time and that no refusal can catch | E |
| 16 | Second judge on all verdicts, not only deciding anchors | judgment | rarer misjudgments on non-deciding sources | D |
| 17 | Screening audit beyond the sample | research | rare wrong exclusions | D |
| 18 | Supersession sweep: newer work replacing an anchor | research | an anchor outdated by later evidence | D |
| 19 | Currency tracking for codes and standards | research, render | a superseded code shown as current | D |
| 20 | Saturation measure for research cells | done view | research stopped too early or run too long (open question 4) | D |

Needs no build, only a convention: research rows and tooling ship apart; owner rulings supersede on contact; the
model floor, beyond the refusal in item 2. Deliberately absent: a container layer for filing findings, per-stage queue
tables, stored conversions, hand-maintained lists of tables or vocabularies, and any master document.

---

## 5. Premise-check questions

Each is meant to be run on a scratch copy of the database.

**Base**
1. With the owner naming nothing, does one command list the next research cells from base alone?
2. Write a rendering whose reviewer is its translator: is it refused?
3. Write an ICF code, or a name for it, that the fetched classification does not hold: is it refused?
4. For one identity, does one command print its access needs and ICF codes with names and warrants?
5. Record "1:12" and read it in percent and degrees: is the conversion computed, the original unchanged, and no
   converted value stored?

**Research**
1. Write a search run with no plan, or a plan dated after its run, or a plan with no prior expectation: refused?
2. Plan a T1 search for a cell before Co-1, T2 and Co-2 plans exist: refused?
3. Record a zero-result run: is it kept, and does it appear in the rendered provenance?
4. Exclude a hit with no reason, or a reason outside the vocabulary: refused?
5. Find one work in two languages: is it one candidate?
6. For a `pending` determination, does the work list name the cells and strata not yet searched?

**Evidence**
1. Write an author name absent from the payload: refused? (the invented co-author test)
2. Write a source with no retrieval record: refused?
3. Write a figure not inside its passage, or a passage not in the payload: refused?
4. Put English text in the original field of a non-English passage: refused?
5. Let the blind extraction disagree: is a return raised, and does the determination stop reading that figure until it
   is resolved?
6. For a source stating co-production, are the co-producers credited with a locator, and named on the rendered page?

**Judgment**
1. Write a claim on a non-English passage with no reviewed rendering: refused?
2. Is there any way to give a claim a typed value instead of a figure pointer?
3. Assign Co-1 to a source with no co-producer row, or T1–T3 to a code: refused?
4. Admit a claim with no population-match grade: refused?
5. Change a source's language: does any tier change? (it must not)
6. Supersede the figure under a claim: does the claim show stale, and leave judgment "not done"?

**Synthesis**
1. Two claims by one author group: does the independence count treat them as one?
2. Two lenses with non-overlapping ranges on one parameter: does a conflict candidate appear with no agent having
   noticed it?
3. Write synthesis text from a session below the model floor: refused?
4. Write a finding with one member, or a non-admitted member: refused?
5. Do claims from three languages on one parameter appear in one view with converted values?

**Specification**
1. Is there any command by which a model writes a determination value? (there must be none)
2. Compute twice on the same rows: same output? Change one admitted claim: does the output change while the earlier
   snapshot still reproduces?
3. A parameter with only T4–T6 evidence: is it never ●?
4. Is every determination marked and stated, and is every `pending` one listed as a gap?

**Render**
1. From any figure on a page, can the reader follow the chain to the retrieval record and sha256?
2. Does every non-English figure show its original, the English rendering, translator, reviewer and date?
3. Do zero-yield searches, harm and failure findings, dissent and gaps appear?
4. Supersede a row and render again: does the page change, with no committed page standing as authoritative?

**Returns**
1. For each return kind, raise one: does it appear in the target stage's work list, and block "done" until resolved?
2. Close a return with no change: is a warrant required?

---

## 6. Open questions for the owner

1. **Scope.** Is every term researched in every language, or only in languages where its topic has literature? The
   first makes "comprehensive" literal and costly; the second needs a recorded reason for each language left out, or
   gaps will look like absence of evidence.
2. **Translation review.** Is review by a second model instance enough for a figure that decides a determination, or
   must a fluent person review those? This decides whether the book's non-English figures can be marked ● without a
   human reader of the language.
3. **The determination rule.** Ratify or amend the default in §2.6. Without a ratified rule, every figure in the book
   is a model's choice, which the owner has ruled out.
4. **When research on a cell ends.** A fixed set of searches per stratum and engine, or until a stated number of
   further searches add nothing new? This decides what "done" and "evidence gap" mean to the reader.
5. **Regulatory-only parameters.** Where only codes and standards speak to a parameter, is it shown as `pending` with
   the regulatory values beside it, or given a ◐/○ determination? The reader sees a figure in one case and not in the
   other.
6. **Provisions.** Does a provision receive anything like a determination (a recommended placement, graded), or is
   its evidence only presented? This decides whether half of the book's subject matter carries a marker.
7. **Crosswalk warrant.** Must each identity–access need–ICF mapping cite a source, or may an Opus-class judgment with
   a recorded reason stand? A mapping error moves evidence to the wrong lens across every parameter.
8. **Payload keeping.** May full payloads be kept privately so verification can be re-run? Without them, a later
   doubt about a figure can only be answered by re-fetching, which fails when a source moves or closes.
9. **Conflict between lenses.** When two lenses need opposed values for one parameter in a shared space, does the book
   show each lens's determination side by side only, or also compute a shared-space value? The second needs its own
   rule.
10. **Jurisdiction of academic work.** Is jurisdiction recorded and shown for research studies (where the study was
    done), or only for codes? This affects whether a reader can see that a value comes from one country's setting.

**Answered 2026-12-14.** The owner's answers to these questions are recorded in `references/project-standards.md`
(`grep -n -F "Owner answers 2026-12-14" references/project-standards.md`) and win over this design wherever they
differ. Answer 3 in particular changes the specification card and section 2.6: a determination is "not so much a strict
computation as a contextual adjudication", vetted by the owner. Question 6 is still open.
