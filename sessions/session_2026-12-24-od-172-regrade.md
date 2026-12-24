# Sources held: which commissioned reports are grey under OD-172

A research-data session: rows only. No code, schema or check was changed, and nothing new was searched for or admitted.

**The ruling applied** (owner, 2026-12-24, OD-172): "grey unless it's a disability institute". The question it answers was whether a commissioned
institute report that nothing outside its authors reviewed is grey literature or ordinary research. Read here with the recorder's unratified
reading in `references/project-standards.md`, "Owner answers 2026-12-24": the publisher escapes the grade only if its own subject is disability.

## Result

Two sources change, from ordinary research (`clinical`, scope `lower_control`) to `grey`. Their tier is computed and stays 3.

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
| REF-01126, REF-01133 | **grey** | Above |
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

**Future determinations would differ.** To say how, the engine was run on throwaway copies for each single lens code under which either source holds a
figure, before and after the regrade; the copies were discarded, and `engine_before_after.tsv` in the folder above holds each answer. **The regrade reaches 155 of the 175 cells.** Cells combining two or three lenses were not tried.

- **Forty would get another state, value or marker, or move into or out of a refusal, today.** Twenty go from provisional to pending, so they would not be rendered (owner, 2026-12-15):
  ramp slope under reaching limits (A-REACH) loses its 6 percent. Fifteen become stated on codes and official guidance alone, with the empty circle: path width for wheelchair users (MOB) goes
  from an unresolved interval to 1800 mm. Five concern refusals, below.
- **A further 115 look unchanged only because something else holds them back.** They are pending both before and after because no one has recorded which way is better for their parameter. With a
  placeholder direction supplied on throwaway copies, 84 of them go from provisional to pending and 31 from provisional to stated on codes and guidance alone. So once directions
  are recorded, the regrade will show there too.
- **Ramp slope for MOB**, answered before (6 percent), is now refused, naming OD-92, OD-99 and OD-100.
- **Path slope for MOB and three related cells** were refused under OD-92 (the marker when several sources state one value). They would now be answered: at most 3 percent, provisional, with
  the warning triangle. That needs care: both sources that state 3 percent, REF-01126 and REF-01135, take it from the German standard DIN 18040, so one standard would show through two research
  sources. Compare "Owner ruling 2026-09-13" on grey literature that states a code's value.

These are what the engine would print, not determinations.

## Not decided here: OD-175, for the merging session to register with the owner

The brief covered sources not already grey. **No source already grey was changed**, but "unless it's a disability institute" may lift some out. The next free number is used; the ledger was not
edited, as instructed.

**OD-175: what makes a body a "disability institute", and does the exception look at the publisher only?** Its cases:

- **REF-00468**, *Anthropometry of Wheeled Mobility Project* (2010), for the US Access Board, by the Center for Inclusive Design and Environmental Access at the University at Buffalo. It was first funded by the
  **National Institute on Disability and Rehabilitation Research** (p. 2). The report is filed as not reviewed; it says that journal articles and conference papers from the same findings were peer
  reviewed (pp. 119 and 120), which is not a review of the report.
- **REF-01060**, by the Accessibility Institute of Carleton University, funded by Accessibility Standards Canada.
- **REF-01126**, regraded here, stands on the answers of about 2,400 disabled residents. If the owner's words look to whose experience a report carries, it would be different.

Statements, methods and letters of disability organisations, not commissioned studies, are also graded grey: REF-01022, REF-01025, REF-01029, REF-01052, and the statement of Inclusion Handicap annexed to
REF-01134. The question asked in OD-172 does not reach them. The other grey sources (REF-01005, REF-01008, REF-01127, REF-01128) are not from disability bodies.

Until it is answered, the narrower reading stands: only the publisher counts, and nothing already grey is lifted out.

## The independent critic

One critic (adversarial pass 25) read the first commit. It confirmed both regrades, the candidate query and the engine table, and found faults in the account: the 115 cells above, the word "independent" for the author of
REF-01133 (now gone from the stored reason), what was left out about REF-00468, and smaller points. All were accepted. Two could not be repaired by a row and are in the issue register: findings 468 and 507, which
waited for the owner's answer to OD-172, cannot be closed by any verb; and an older retrieval log points two sources at other papers' files. These repairs were not read by a second critic; the next batch's
critic takes them.

## Checks

A batch that searches and admits nothing fails rules R1, R9a and R9b of the research gate by construction (OD-84), and no other. `sessions/LATEST-RESEARCH` is not moved.
