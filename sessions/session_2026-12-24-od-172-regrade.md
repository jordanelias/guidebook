# Sources held: which commissioned reports are grey under OD-172, and institutes at tier 2 under OD-175

A research-data session: rows only. No code, schema or check was changed, and nothing new was searched for or admitted.

**The ruling applied** (owner, 2026-12-24, OD-172): "grey unless it's a disability institute". The question it answers was whether a commissioned
institute report that nothing outside its authors reviewed is grey literature or ordinary research. Read here with the recorder's unratified
reading in `references/project-standards.md`, "Owner answers 2026-12-24": the publisher escapes the grade only if its own subject is disability.

## Result

**Three sources change.** REF-00468 and REF-01060 go from grey to tier 2 on the owner's answer to OD-175, set out below. **REF-01133** goes from ordinary research (`clinical`, scope `lower_control`) to `grey`. Its tier is computed and stays 3.

**REF-01126 is the owner's exception and stays tier 3 research, not grey**: "make it an exception, tier 3 research" (owner, 2026-12-24, recorded in pull request #294). This session had first regraded it, on
the rule alone, before that answer reached it; the fourth migration restores it and its notes record the exception. Committed migrations are never edited, so its history shows the round trip.

What the texts show:

- **REF-01126**, *Bedarfsgerecht barrierefreier Wohnraum in Sachsen* (2017). Commissioned by the Saxon Ministry of the Interior (pp. 1, 3 and 10), which carries it on the state's
  site with its minister's foreword (p. 2); the text has no imprint. Written by a wood-technology institute (IHD) with a labour-research firm (ATB), both described on p. 201. IHD says it has
  also researched accessibility for some years (p. 10); that is one of its topics, not its subject. The logged text states no advisory board, review or outside assessment. The pilot of its
  questionnaire tested the form, and the interviews at Lebenshilfe Dresden, a disability association, were a source of data; neither is a review of the report.
- **REF-01133**, *Untersuchungsbericht zur Sicherheit Rollstuhlzugang bei Bahnperrons* (2022). Commissioned and published by the Swiss Federal Office of Transport. Its main author, Anton
  Scheidegger, is called the office's outside adviser in the office's own 2017 memorandum, and ran the earlier trial with its official for barrier-free transport (addendum, pp. 6 and 7). The title
  page carries the letterhead of an architect, Ruedi Berchtold, whose part is not stated. An annex of measurements was commissioned by Scheidegger from an accident-mechanics group (AGU Zürich).
  Read whole: no reviewer is named. The annex shows initials ("Vis.: kus") that it does not explain. The objections answered in the 2023 addendum (REF-01134, already grey) were sent to the
  office about its draft rules, after this report. The office has a unit for barrier-free transport, but its own subject is transport.

## How the candidates were found

```
SELECT ref_id FROM evidence_sources WHERE evidence_type <> 'grey' AND superseded_by_ref_id IS NULL
  AND (source_type IN ('report','grey','conference_paper','thesis','book','book_chapter','other','internal','primary_research','case_study')
       OR (doi IS NULL AND pmid IS NULL AND journal_name IS NULL));
```

It takes every live source not already grey that is typed as something other than an article, or that has no DOI, no PubMed number and no journal name.
Every live source outside this set carries a DOI. For each source with a DOI, a logged Crossref record gives its type
(`scratchpad/session_2026-12-24-od-172-regrade/work/crossref_types.py` prints them): `journal-article` for all but the two book chapters in the table below, so none of
the others is a commissioned report, whatever its empty journal column says. One, REF-01004, is a paper in the proceedings of the Human Factors and Ergonomics Society.

## Every candidate, and why

| Source | Decision | Why |
|---|---|---|
| REF-01133 | **grey** | Above |
| REF-01126 | Stays tier 3 research | The rule would reach it; the owner excepted it, above |
| REF-01135 | Stays | A conference paper, not a commissioned report; its first page is marked "reviewed paper" |
| REF-01002 | Stays | A journal article (Journal of Architectural and Planning Research 26(2)) whose journal column is empty |
| REF-01033 | Stays | A book chapter in an IOS Press series indexed by PubMed, not a commissioned report. Its review is not stated in what is held |
| REF-01056 | Stays; **review could not be told** | A chapter by two academics in a publisher's edited volume, not a commissioned report, so the ruling does not reach it. The held chapter says nothing about review |
| REF-01121 | Stays (Co-1) | Funded project report, published by White Unicorn e.V., an association for an autism-friendly environment, whose autistic members were on the project team. Co-1 rests on that co-production, not on review |
| REF-01084 | Stays (Co-1) | Brochure of the Finnish Federation of the Visually Impaired: a disability body |
| REF-00989 | Stays (Co-1) | A web article from lived experience, not a commissioned report |
| REF-00993 | Stays (Co-1) | Statement of DPI Japan: a disabled people's organisation |
| REF-01068, REF-01069, REF-01092, REF-01119 | Stay | Guidance published by organisations of or for blind, visually impaired or hard-of-hearing people (Aveugles de France, DBSV, RNIB, Deutscher Schwerhörigenbund): disability bodies, and guidance rather than study reports |
| REF-00994 | Stays | Guide of the International Paralympic Committee, the governing body of sport for disabled athletes; not a commissioned study |
| REF-01014 | Stays | A draft ISO standard |
| REF-00078, REF-00988, REF-00996, REF-00997, REF-00998, REF-01021, REF-01024, REF-01030, REF-01040, REF-01047, REF-01048, REF-01070, REF-01072, REF-01120 | Stay | Official or professional guidance, rules and explanations of them (`national_fw`), not research reports. REF-00997's document could not be opened again (its site refuses), so its row was judged on what is recorded |
| REF-01054 | Stays | Guide made by a state institute (Cerema) for the ministerial delegation on accessibility: the nearest case among the official guides. It is guidance, not a study |
| Every candidate with `evidence_type` `code` | Stay | Laws, regulations, building codes and one digest of them (REF-01042): not reports. Judged from title, type and publisher; their texts were not reopened |

## What would change on the page

**Nothing stored changes.** No determination is live (`SELECT count(*) FROM specifications WHERE retired_at IS NULL`), so none rests on either source, and no
rendered value does. None was computed or stored in this session.

**Future determinations would differ in 8 cells.** The engine was run on throwaway copies, with the rows of `main` and with this branch's, for each of the 21 single lens codes and parameters under which REF-01133 holds a
figure (`engine_compare.py` and `engine_ref01133_only.tsv` in the folder above). In all 8 the answer goes from provisional, with the warning triangle, to pending, so it would not be rendered (owner, 2026-12-15): the raised edge
of a ramp or platform (parameter 36, three cells), the gap between platform and vehicle (parameter 49, four) and path slope for maintaining a position (d415; parameter 66, one, which loses its 12
percent). The other 13 keep their answer. With a placeholder direction supplied where none is recorded, the same 8 differ and no others. Cells combining lenses were not tried.

`engine_before_after.tsv` and `engine_with_direction_supplied.py` are the earlier comparison, with both sources grey, which the critic read. It reached 155 of 175 cells, nearly all through REF-01126. **It no longer describes this branch.**

These are what the engine would print, not determinations.

## OD-175: reports of disability institutes are tier 2

The brief covered sources not already grey. The exception, "unless it's a disability institute", also bore on two already graded grey, so the owner was asked what makes a body a disability institute, and whether
only the publisher counts. The owner answered in this session (2026-12-24):

> "those should be t2, actually. institutes are basically formalized funded overseen advocacy groups"

**Applied to the two named**, which go from grey, tier 3, to `standard_eb`, scope `national`, tier 2, by the fifth migration:

- **REF-00468**, *Anthropometry of Wheeled Mobility Project* (2010), by the Center for Inclusive Design and Environmental Access at the University at Buffalo, for the US Access Board; first funded by the National
  Institute on Disability and Rehabilitation Research (p. 2).
- **REF-01060**, by the Accessibility Institute of Carleton University, funded by Accessibility Standards Canada.

The tier is computed from the type, and that type is the one the ladder gives to work of disability and professional organisations (RNIB and DBSV are filed so). Its name reads as "standard" and these are research reports; each
source's notes say so.

`[ASSUMPTION: an institute whose subject is accessibility or inclusive design counts as a disability institute, and a new unreviewed report of one is tier 2 — the owner's answer gives both cases and a general reason]`

**Effect** (`engine_od175.tsv`): of the 6 single-lens cells where either source holds a figure, none gets another state, value or marker today.
Once a direction is recorded for reverberation time (parameter 7), two would differ: for BLIND, provisional instead of stated on codes and guidance alone; for DEAF, another value at the same full circle.

**Left as they are, for OD-176:** four works of disability organisations are still grey: REF-01022 and REF-01025 (letters answering consultations, by Ieder(in) and FUB), REF-01029 (a method, by CERMI Comunidad de Madrid) and REF-01052
(a policy statement, by the RNID under its trading name). The owner's reason, that institutes are a kind of advocacy group, suggests tier 2 for these too, but they are not institute reports and the ruling names only the two.

**The ledger was not edited**, as the brief instructs; the merging session has the words to enter.

## The independent critic

One critic (adversarial pass 25) read the first commit. It confirmed that the rule reached both sources, before the owner's exception for REF-01126 was known, the candidate query and the engine table, and found faults in the account: 115 more affected cells than first said, the word "independent" for the author of
REF-01133 (now gone from the stored reason), what was left out about REF-00468, and smaller points. All were accepted. Two could not be repaired by a row and are in the issue register: findings 468 and 507, which
waited for the owner's answer to OD-172, cannot be closed by any verb; and an older retrieval log points two sources at other papers' files. These repairs, the restoring of REF-01126 and the change under OD-175 were not read by a second critic; the next batch's
critic takes them.

## Checks

A batch that searches and admits nothing fails rules R1, R9a and R9b of the research gate by construction (OD-84), and no other. `sessions/LATEST-RESEARCH` is not moved.
