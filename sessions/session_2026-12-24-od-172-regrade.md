# Sources held: which commissioned reports are grey under OD-172

A research-data session: rows only. No code, schema or check was changed, and nothing new was searched for or admitted.

**The ruling applied** (owner, 2026-12-24, OD-172): "grey unless it's a disability institute". The question it answers was whether a commissioned
institute report that nothing outside its authors reviewed is grey literature or ordinary research. Read here with the recorder's unratified
reading in `references/project-standards.md`, "Owner answers 2026-12-24": the publisher escapes the grade only if its own subject is disability.

## Result

Two sources change, from ordinary research (`clinical`, scope `lower_control`) to `grey`. Their tier is computed and stays 3.

- **REF-01126**, *Bedarfsgerecht barrierefreier Wohnraum in Sachsen* (2017). Commissioned and published by the Saxon Ministry of the Interior
  (pp. 1, 3 and 10); written by a wood-technology institute with a labour-research firm, both described on p. 201. The logged text was searched for any
  advisory board, review or outside assessment and none is stated. The pilot of its questionnaire tested the form, and the interviews at Lebenshilfe
  Dresden, a disability association, were a source of data; neither is a review of the report.
- **REF-01133**, *Untersuchungsbericht zur Sicherheit Rollstuhlzugang bei Bahnperrons* (2022). Commissioned and published by the Swiss Federal Office of
  Transport; written by Anton Scheidegger, with an annex of measurements that he in turn commissioned from an accident-mechanics group. Read whole: no reviewer is
  named. The annex carries a sign-off initial ("Vis.: kus") within that group, which is not review from outside. The objections answered in the 2023
  addendum (REF-01134, already grey) were sent to the office about its draft rules, after this report.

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
| REF-01054 | Stays | Guide made by a state institute (Cerema) for the ministerial delegation on accessibility: the nearest case among the official guides. It is guidance, and its publisher's subject is accessibility for disabled people |
| Every candidate of type `code` | Stay | Laws, regulations, building codes and one digest of them (REF-01042): not reports. Judged from title, type and publisher; their texts were not reopened |

## What would change on the page

**Nothing stored changes.** No determination is live (`SELECT count(*) FROM specifications WHERE retired_at IS NULL`), so none rests on either source, and no
rendered value does. None was computed or stored in this session.

**Future determinations would differ.** To say how, the engine was run on throwaway copies for each single lens code under which either source holds a
figure, before and after the regrade; the copies were discarded, and `engine_before_after.tsv` in the folder above holds each answer. Of 175 cells, 40 would get another state, value or
marker, or move into or out of a refusal; 135 keep their answer, 127 of them because they are pending both before and after. Cells combining two or three lenses were not tried.

- **Twenty go from provisional to pending**, so they would not be rendered (owner, 2026-12-15). Ramp slope under reaching limits (A-REACH) loses its 6 percent.
- **Fifteen become stated on codes and official guidance alone**, with the empty circle. Path width for wheelchair users (MOB) goes from an unresolved interval to 1800 mm.
- **Ramp slope for MOB**, answered before (6 percent), is now refused, naming OD-99 and OD-100.
- **Path slope for MOB and three related cells**, refused before under OD-92 (the marker when several sources state one value), would now be answered.

These are what the engine would print, not determinations.

## Not decided here: the ruling may also work the other way

The brief covered sources not already grey. Some already graded grey come from bodies whose subject is disability or accessibility, and "unless it's a disability institute" may lift them out
of grey. **None was changed.** Two are commissioned, unreviewed research reports: REF-00468 (University at Buffalo, Center for Inclusive Design and Environmental
Access, for the US Access Board) and REF-01060 (Carleton University, Accessibility Institute, funded by Accessibility Standards Canada). Whether a centre for inclusive design or
accessibility is a "disability institute" is the owner's to say. Others are statements or methods of disability organisations rather than commissioned studies: REF-01022, REF-01025, REF-01029, REF-01052.
