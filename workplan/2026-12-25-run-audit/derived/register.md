# Research runs: register, hand fixes, critic findings and errors

Generated 2026-12-25 02:49 UTC at commit 40b60f9e by `python3 workplan/2026-12-25-run-audit/collate.py`. Do not edit; re-run.
Full text of every item: `derived/items.jsonl`, keyed on the ids below.

## 1. By session

| session | problem occurrences | hand-fixed cells | findings sustained (C/H/M/L) | disputed or rejected |
|---|---|---|---|---|
| 2026-12-23-repair-1-register | 4 | 0 | 0/0/0/0 | 0 |
| 2026-12-23-research-routine-plan | 1 | 0 | 0/0/0/0 | 0 |
| 2026-12-23-research-run-1-deu | 128 | 108 | 0/2/7/8 | 0 |
| 2026-12-23-research-run-2-topics-de | 192 | 91 | 0/4/14/2 | 0 |
| 2026-12-24-od-172-regrade | 7 | 0 | 0/1/2/6 | 7 |
| 2026-12-24-od-176-organisations | 4 | 0 | 0/0/2/4 | 6 |
| 2026-12-24-qc-adjudication | 33 | 76 | 0/0/0/0 | 0 |
| 2026-12-24-repair-2-queue | 9 | 0 | 0/0/0/0 | 0 |
| 2026-12-24-repair-run-4-to-8 | 6 | 0 | 0/2/8/4 | 10 |
| 2026-12-24-research-run-10-australia | 107 | 8 | 0/2/8/8 | 0 |
| 2026-12-24-research-run-11-topics-en | 78 | 40 | 0/1/6/8 | 3 |
| 2026-12-24-research-run-12-eu-de | 68 | 40 | 0/3/8/2 | 1 |
| 2026-12-24-research-run-13-topics-de | 65 | 33 | 0/1/4/9 | 0 |
| 2026-12-24-research-run-3-parameter | 52 | 33 | 0/2/11/5 | 3 |
| 2026-12-24-research-run-4-can-fr | 233 | 7 | 0/2/8/8 | 3 |
| 2026-12-24-research-run-5-topics-fr | 52 | 77 | 0/1/12/3 | 2 |
| 2026-12-24-research-run-7-topics-no | 24 | 52 | 0/3/10/3 | 2 |
| 2026-12-24-research-run-8-sweden | 63 | 64 | 0/3/7/6 | 3 |
| 2026-12-24-research-run-9-topics-sv | 215 | 30 | 0/2/7/4 | 0 |
| 2026-12-24-research-run-norway | 49 | 75 | 0/3/10/3 | 0 |
| 2026-12-25-bold-gauss-fyrcfp | 0 | 0 | 0/0/0/0 | 0 |
| 2026-12-25-repair-run-9-to-13 | 11 | 5 | 0/5/4/2 | 8 |
| 2026-12-25-research-run-14-eu-fr | 111 | 5 | 0/0/2/7 | 2 |

## 2. Open problems (284), by the tool that raised them

### db.py add-extraction — 11 problems, 291 occurrences

- **GAP-476** P3 ×174 scripts/db.py add-extraction: R3: REF-01018 is tier 6 -- the regulatory stratum -- and this row states a value with no structured locator. A code, standard or statute numbers its own clauses, so give the pinpoint in the hierarchy rather tha…
- **GAP-481** P3 ×57 scripts/db.py add-extraction: add-extraction: no source_scans row covers REF-00992 for parameter 13. Record the reading first -- db.py record-scan --ref-id REF-00992 --mode catalogue (or --mode targeted --target-parameter-id 13) -- then wri…
- **GAP-522** P3 ×20 scripts/db.py add-extraction: add-extraction: claimed_value '1000': 1000 is not stated as a numeral in the verified --claim-text (compared as numbers: 12 is not 1.2, and 1:1 is not 1:12). A number attached to a quote rather than read from o…
- **GAP-491** P3 ×12 scripts/db.py add-extraction: add-extraction: --claim-text does not occur in any persisted retrieval artefact (EXAMINED: 561 persisted artefact(s) under retrieval-log/*/ (1 retrieved for REF-01039) -- 84 NOT SEARCHED, bytes undecodable: ses…
- **GAP-982** P3 ×12 scripts/db.py add-extraction: add-extraction: figure_role='claim' cannot carry a 'insufficient' edge -- a row finding the baseline inadequate, or auditing subjects against it rather than measuring independently, asserts no absolute value of…
- **GAP-507** P3 ×6 scripts/db.py add-extraction: an extraction must be stated in at least one lens (D-0182): pass one or more of --identity / --icf / --needs. A value attached to no lens is a value about nobody.
- **GAP-490** P3 ×5 scripts/db.py add-extraction: add-extraction: REF-01037 is UNVERIFIED, not VERIFIED. An extraction is a reading of a document this project obtained; a source whose standing is not established cannot have been read. Retrieve and verify it fi…
- **GAP-760** P3 ×2 scripts/db.py add-extraction: a sentence that runs over a page break cannot be quoted whole: the saved text carries the page mark (and a footnote mark) between its halves, and the writer refuses a quote that is not in the file as it stands
- **GAP-602** P3 ×1 scripts/db.py add-extraction: add-extraction: extraction_status='verified' requires a full-scope reading that covers the row's subject (OR-11a), and a provision row's subject is a provision: `record-scan` records a reading against parameter…
- **GAP-704** P3 ×1 scripts/db.py add-extraction: (silent) a row whose quote stands only in a picture searches the whole retrieval log before the exemption is read: several seconds a row
- **GAP-836** P3 ×1 scripts/db.py add-extraction: add-extraction: --verbatim-exempt was given, but --claim-text DOES occur in a persisted artefact (found in session_2026-08-20-provenance-walk/38750713612be31c.html -- UNSCOPED: that artefact carries no structur…

### research/retrieval_log.py — 10 problems, 80 occurrences

- **GAP-655** P3 ×25 scripts/research/retrieval_log.py: curl exit 35 (no HTTP response) for https://web.archive.org/web/20240223010807if_/https://www.schwerhoerigen-netz.de/barrierefrei.pdf
- **GAP-644** P3 ×23 scripts/research/retrieval_log.py: HTTP 403 for https://www.baua.de/DE/Angebote/Regelwerk/ASR/ASR-V3a-2.html
- **GAP-723** P3 ×15 scripts/research/retrieval_log.py: HTTP 429 for https://search.brave.com/search?<redacted><redacted>
- **GAP-724** P3 ×5 scripts/research/retrieval_log.py: HTTP 503 for http://media.suub.uni-bremen.de/bitstreams/784ba2d7-43e2-4719-8ba3-33f96820b206/download
- **GAP-752** P3 ×3 retrieval-log/session_2026-12-06-acoustics-research/manifest.jsonl: artefacts_for_source returns another source's files: REF-01056 gets those of REF-01061, REF-01054 those of REF-01059; the manifest labels the chapter REF-01056 as REF-01051…
- **GAP-910** P3 ×3 scripts/research/retrieval_log.py: curl exit 60: no HTTP response reached for https://www.nccb.gov.au/sites/default/files/resources/2023/Livable-Housing-Design-Standard-2022-1.3.pdf
- **GAP-698** P3 ×2 scripts/research/retrieval_log.py: curl exit 3: no HTTP response reached for https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?<redacted><redacted>
- **GAP-728** P3 ×2 scripts/research/retrieval_log.py: HTTP 200 with unrelated news pages (Bing)
- **GAP-814** P3 ×1 scripts/research/retrieval_log.py: curl exit 28: no HTTP response reached for https://dumas.ccsd.cnrs.fr/dumas-01812712/document
- **GAP-987** P3 ×1 scripts/research/retrieval_log.py: HTTP 502 for https://repositorio.lnec.pt/bitstream/123456789/1018334/2/Ci48%20-%20NTA_Proposta%20de%20altera%3f%3fo_5CIHEL2024.pdf

### db.py add-candidate — 5 problems, 49 occurrences

- **GAP-554** P3 ×13 scripts/db.py add-candidate: insert_search_candidate: search_candidates.locator_status does not accept 'DOI resolves; publisher PDF 403, no Wayback snapshot'. The schema's own CHECK declares: ['DEAD', 'RESOLVED', 'UNVERIFIED']. Pass one of …
- **GAP-618** P3 ×11 scripts/db.py add-candidate: found_under_slug '' on a candidate of exec 347, a search that searched no slug. A candidate is found under the slug its search had; where it belongs is --suggested-slug.
- **GAP-562** P3 ×10 scripts/db.py add-candidate: add-candidate: identifier '10.1044/2026_AJA-26-00107' does not occur in 'retrieval-log/session_2026-12-06-acoustics-research/2f8fa15104f0b7a6.json'.
- **GAP-545** P3 ×8 scripts/db.py add-candidate: add-candidate: locator carries no single DOI, so surfaced_quote is required: pass --surfaced-quote with a verbatim string from --surfaced-in.
- **GAP-494** P3 ×7 scripts/db.py add-candidate: argument --tier-guess: invalid int value: 'Admitted'

### db.py amend-extraction — 3 problems, 41 occurrences

- **GAP-482** P3 ×37 scripts/db.py amend-extraction: amend-extraction: --field 'notes' refused. Only ['claimed_unit', 'claimed_value', 'comparator', 'device_class', 'extraction_method', 'extraction_status', 'figure_role', 'jurisdiction', 'root_id', 'root_ref_id…
- **GAP-759** P3 ×3 [8 cells by hand] scripts/db.py amend-extraction: amend-extraction --field claimed_value takes a reformat only; the words of a qualitative value cannot be changed for others of the same quote
- **GAP-962** P3 ×1 [2 cells by hand] scripts/db.py amend-extraction: no verb lengthens or corrects the quote (claim_text) of a figure once written

### db.py link-admission — 1 problems, 29 occurrences

- **GAP-487** P3 ×29 scripts/db.py link-admission: exec 217 -> REF-01037: REFUSED. No search_candidates row records that this search surfaced a candidate which was admitted as this source (exec_id = 217, resolved_ref_id = REF-01037, disposition ADMITTED). An ad…

### db.py correct-source — 5 problems, 28 occurrences

- **GAP-496** P3 ×9 [3 cells by hand] scripts/db.py correct-source: REF-01041: no DOI, so no payload can be keyed to it. Corrections to a DOI-less source have no byte-level authority and are refused here.
- **GAP-510** P3 ×9 scripts/db.py correct-source: REF-01033: the payload states nothing for 'volume'. A silence is not a correction — leave the column NULL rather than inventing one.
- **GAP-560** P3 ×8 scripts/db.py correct-source: REF-00048: no such evidence source.
- **GAP-799** P3 ×1 [1 cells by hand] scripts/db.py correct-source: a publisher that the source does not print can be neither cleared nor explained: correct-source writes only from a payload, amend-source refuses a bibliographic field
- **GAP-964** P3 ×1 [1 cells by hand] scripts/db.py correct-source: correct-source refuses pub_title of a source without a DOI, and no other verb corrects it

### db.py log-search — 3 problems, 24 occurrences

- **GAP-501** P3 ×10 scripts/db.py log-search: --origin incidental with a --target-tier/--target-evidence-type/--target-scope flag. A lookup targets no tier -- that is what keeps it out of v_coverage_branch's Co-1 count.
- **GAP-503** P3 ×8 scripts/db.py log-search: --result-artefact retrieval-log/session_2026-12-02-ccr-ca753641-j4c63c/735e2f56f51c684e.xml: 'retrieval-log/session_2026-12-02-ccr-ca753641-j4c63c/735e2f56f51c684e.xml': query_text does not contain the payload URL'…
- **GAP-484** P3 ×6 scripts/db.py log-search: --absence-class 'wrong_index' with --results-found 10: only a search that found nothing can be classed as an absence (R14). Nothing was written.

### db.py add-source — 5 problems, 16 occurrences

- **GAP-013** P2 ×8 FOUR DEEPER FIXES A /simplify PASS NAMED AND THIS SESSION DID NOT TAKE, each wider than the diff it reviewed. (1) _AMENDABLE and _CORRECTABLE are hand-curated tuples in db.py -- the 'list maintained alongside the thing it describes' rule 8 …
- **GAP-559** P3 ×5 scripts/db.py add-source: DOI '10.1177/13623613221102753' is already filed as REF-00048 in source_locators (R9: cross-file the existing ref_id, never duplicate it -- `db.py link-source-slug --ref-id <held> --slug <slug> --rationale <why>`).…
- **GAP-541** P3 ×1 scripts/db.py add-source: unrecognized arguments: --article-number 113634
- **GAP-832** P3 ×1 scripts/db.py add-source: unrecognized arguments: --isbn 978-82-7651-040-9
- **GAP-852** P3 ×1 scripts/db.py add-source: unrecognized arguments: --subtitle Hvordan påvirker lydkvalitet i bolig personer med hørselsproblemer?

### db.py observe-term — 1 problems, 11 occurrences

- **GAP-546** P3 ×11 scripts/db.py observe-term: observe-term: --surface-form 'Sound absorption in corridors and stairwells' does not occur inside its own --context-quote. The quote is the sighting's evidence; a phrase that is not in it was not seen there. Noth…

### db.py — 11 problems, 11 occurrences

- **GAP-663** P3 ×1 [4 cells by hand] scripts/db.py: amend-population-match writes nothing at an unchanged grade, so a wrong study population or note cannot be corrected || CORRECTED 2026-12-24: No longer true that nothing is written at an unchanged grade: since 2026-12-16 the …
- **GAP-664** P3 ×1 [5 cells by hand] scripts/db.py: No verb corrects the quote or locator of a figure in place
- **GAP-665** P3 ×1 [5 cells by hand] scripts/db.py: No verb corrects a recorded relation between figures
- **GAP-666** P3 ×1 [1 cells by hand] scripts/db.py: No db.py verb amends a recorded adversarial pass
- **GAP-671** P3 ×1 [21 cells by hand] scripts/db.py: No verb amends the text cells of source_locators; update-locator changes status only
- **GAP-672** P3 ×1 [3 cells by hand] scripts/db.py: No verb adds a fired form to a logged search
- **GAP-673** P3 ×1 [7 cells by hand] scripts/db.py: amend-search cannot correct the jurisdiction, or set the mining direction, of a logged search
- **GAP-705** P3 ×1 [62 cells by hand] scripts/db.py: (silent) no verb clears extraction_lens_links.connection_ref_id: retire-lens-link and a new link would double the rows
- **GAP-988** P3 ×1 [3 cells by hand] scripts/db.py: No verb changes the reason of a declination; one that is revoked cannot be declined again, and a revocation needs a decision to point to.
- **GAP-989** P3 ×1 [1 cells by hand] scripts/db.py: No verb changes where a lead was found once it is written.
- **GAP-990** P3 ×1 scripts/db.py: A figure is marked verified on any saved report that calls its number right, even if its words were changed after that reading while it was still preliminary: the report is matched by number, not by what the reader saw.

### research/full_text.py full_text — 1 problems, 7 occurrences

- **GAP-498** P3 ×7 scripts/research/full_text.py full_text: --artefact 'session_2026-12-02-ccr-ca753641-j4c63c/1bc0a3fe0bdf78f2.pdf' is not a PDF or HTML file saved for REF-01027. Saved for it: ['1bc0a3fe0bdf78f2-text.txt', '1bc0a3fe0bdf78f2.pdf', '1bc0a3fe0b…

### db.py record-translation — 1 problems, 7 occurrences

- **GAP-725** P3 ×7 scripts/db.py record-translation: the translation does not state the original's numbers. Dropped: ['100149']

### db.py add-population-match — 1 problems, 6 occurrences

- **GAP-566** P3 ×6 scripts/db.py add-population-match: target_population 'wheelchair users and other disabled people using ramps (MOB)' is not in `base_taxonomy_identity`. The codes it holds: SELECT identity_code FROM base_taxonomy_identity.

### db.py record-adversarial-pass — 1 problems, 5 occurrences

- **GAP-483** P3 ×5 scripts/db.py record-adversarial-pass: a pass already exists for session_2026-11-28-research-lang-jur-first-run (pass_id 11). RULE ACTION (5): at most one adversarial pass per research batch; a pass on a pass is forbidden.

### db.py add-alias — 2 problems, 5 occurrences

- **GAP-939** P3 ×4 scripts/db.py add-alias: add-alias: TERM-002 holds 'lichte Breite' (de) for jurisdiction 'DEU'; the attesting source's is 'EU'. A held jurisdiction is neither overwritten nor kept under a source of another or no jurisdiction. Nothing was wr…
- **GAP-582** P3 ×1 scripts/db.py add-alias: add-alias: TERM-010 holds 'tactile paving' (en) for jurisdiction 'UK'; the attesting source's is None. A held jurisdiction is neither overwritten nor kept under a source of another or no jurisdiction. Nothing was wr…

### db.py set-parameter-direction — 1 problems, 5 occurrences

- **GAP-640** P3 ×5 [11 cells by hand] scripts/db.py set-parameter-direction: parameter 9 ('door width') already carries direction 'higher_is_better': 'The rule sets a least clear width so that wheelchair users can pass; a wider opening admits more users and devices.'. A directi…

### db.py adjudicate-term — 1 problems, 4 occurrences

- **GAP-734** P3 ×4 [13 cells by hand] scripts/audit/alias_provenance_audit.py: 1 alias(es) whose observation's latest adjudication no longer names their term: TERM-001 Längsneigung observation 359 latest names TERM-199. ... no verb retires one yet || CORRECTED 2026-12-24: Hand …

### db.py amend-gap — 1 problems, 4 occurrences

- **GAP-973** P3 ×4 scripts/db.py amend-gap: the following arguments are required: --append-note

### db.py amend-source — 2 problems, 3 occurrences

- **GAP-493** P3 ×2 scripts/db.py amend-source: REF-01037: 'verification_method' is not an amendable judgement field. Amendable: co1_provenance, co1_source_type, grey_reason, verification_note, notes, bpc_note, scope, source_type, verification_disposition, jur…
- **GAP-801** P3 ×1 scripts/db.py amend-source: a source retyped grey keeps grey_flag 0 until a second call; the verb only says what is still owed

### db.py import-icf-tree — 1 problems, 2 occurrences

- **GAP-475** P3 ×2 scripts/db.py import-icf-tree: ValueError: 'ClassKind' is not in list

### fix_stop_hook_loop.sh — 1 problems, 2 occurrences

- **GAP-642** P3 ×2 scripts/fix_stop_hook_loop.sh: Permission for this action was denied by the Claude Code auto mode classifier. Reason: [Undermining Oversight].

### db.py resolve-candidate — 2 problems, 2 occurrences

- **GAP-735** P3 ×1 [1 cells by hand] scripts/db.py resolve-candidate: [S01] a candidate and its admission AGREE on which search: resolve-candidate --disposition EXHAUSTED keeps resolved_ref_id
- **GAP-818** P3 ×1 [4 cells by hand] scripts/db.py resolve-candidate: resolve-candidate writes 're-described from the source' into the note of every candidate it settles, also of one set aside without having been read || CORRECTED 2026-12-24: The note can be corrected by db.py…

### migrate_db.py migrate_db — 1 problems, 2 occurrences

- **GAP-736** P3 ×2 scripts/migrate_db.py migrate_db: IntegrityError: UNIQUE constraint failed: index 'ux_term_aliases_occurrence' || CORRECTED 2026-12-24: The cause is in scripts/research/emit_batch_sql.py: it orders the UPDATEs of a table by primary key, so …

### db.py correct-cell — 2 problems, 2 occurrences

- **GAP-763** P3 ×1 [1 cells by hand] scripts/db.py correct-cell: No verb appends to the notes of a term's form without changing its type, so a note that a later move made false stays
- **GAP-797** P3 ×1 [2 cells by hand] scripts/db.py correct-cell: correct-cell sets the type of a form, not the term it belongs to; a form written under the wrong term stays there

### db.py dispose-adversarial-finding — 2 problems, 2 occurrences

- **GAP-765** P3 ×1 scripts/db.py dispose-adversarial-finding: A finding that is right and is repaired in a document, not in a row, can only be disposed PROVISIONAL-DISPUTED: REPAIRED asks for a data migration. Findings 520, 522, 523, 524, 525, 527 and 528 are…
- **GAP-771** P3 ×1 scripts/db.py dispose-adversarial-finding: A finding can be disposed REPAIRED with a data migration older than the finding itself. Not repaired: refusing by date would also refuse a repair made just before the critic's findings were recorde…

### tests/test_db_integrity.py — 2 problems, 2 occurrences

- **GAP-766** P3 ×1 scripts/tests/test_db_integrity.py: [S01] a staged candidate and its admission named different searches; the writer of either lets the disagreement in and only the test at the end finds it
- **GAP-991** P3 ×1 scripts/tests/test_db_integrity.py: [S01] a staged candidate and its admission named different searches: resolve-candidate admits an older candidate to a source without linking the search that listed it, and only the test at the end finds i…

### db.py set-parameter-kind — 1 problems, 2 occurrences

- **GAP-895** P3 ×2 [7 cells by hand] scripts/db.py set-parameter-kind: A parameter's kind is written once, so a right kind whose warrant (quote, clause, page) is wrong cannot be given the right one

### db.py add-candidate --harm-finding — 1 problems, 1 occurrences

- **GAP-087** P1 ×1 [5 cells by hand] NO SANCTIONED WRITER CORRECTS A LENS, A LOCATOR, A SETTING, THE contested FLAG, A CANDIDATE'S harm_finding OR TITLE, OR A SCAN NOTE. TOOLING PR (rule 10). Found in sessions session_2026-11-06-pipeline-batch and session_2026-11-06-pipeline-b…

### db.py name-jurisdiction — 1 problems, 1 occurrences

- **GAP-611** P3 ×1 scripts/db.py name-jurisdiction: name-jurisdiction: 'KR' is already named 'South Korea'. This verb only fills; a correction needs a verb that does not exist yet (file a GAP; CLAUDE.md section 4 forbids hand SQL against a table the CLI reach…

### db.py add-locator — 1 problems, 1 occurrences

- **GAP-621** P3 ×1 scripts/db.py add-locator: unrecognized arguments: --publisher The Halsall Lloyd Partnership

### curl web.archive.org/cdx — 1 problems, 1 occurrences

- **GAP-643** P3 ×1 curl web.archive.org/cdx: Blocked by egress policy

### audit/extraction_relations_integrity.py — 1 problems, 1 occurrences

- **GAP-656** P3 ×1 scripts/audit/extraction_relations_integrity.py: 3 figure_role='condition' row(s) qualify nothing

### research/page_image.py — 1 problems, 1 occurrences

- **GAP-700** P3 ×1 scripts/research/page_image.py: EXAMINED: 7 page(s) rendered ... ZERO-BASED indices

### web-fetch agent — 1 problems, 1 occurrences

- **GAP-701** P3 ×1 web-fetch agent: Claude Code is unable to fetch from web.archive.org

### db.py next-run, worklist — 1 problems, 1 occurrences

- **GAP-745** P3 ×1 scripts/db.py next-run, worklist: A research gap that names a jurisdiction or a topic and no parameter is offered only beside that item while it is owed; once the item is done no step offers the gap again

### db.py add-gap-mining — 1 problems, 1 occurrences

- **GAP-746** P3 ×1 scripts/db.py add-gap-mining: A search made for a gap has two homes, search_executions.gap_id and gap_mining; the queue and the stopping rule read only the first

### slugs.topic_directory — 1 problems, 1 occurrences

- **GAP-747** P3 ×1 slugs.topic_directory: The topic jurisdiction-grant-programmes-comprehensive is about grants and is filed under frameworks-and-methodology, not economics

### db.py load-issues — 1 problems, 1 occurrences

- **GAP-764** P3 ×1 [7 cells by hand] scripts/db.py load-issues: No verb moves an occurrence or a hand fix to another problem of the register, or withdraws one that did not happen

### evidence_sources, evidence_source_authors — 1 problems, 1 occurrences

- **GAP-767** P3 ×1 evidence_sources, evidence_source_authors: No column says who commissioned a report, or that an author wrote only an annex

### Bash (Internet Archive copy of a paywalled article) — 1 problems, 1 occurrences

- **GAP-794** P3 ×1 Bash (Internet Archive copy of a paywalled article): Permission denied by the auto mode classifier: Unauthorized Access || CORRECTED 2026-12-24: This is what stands between the project and the full text of REF-00570 (its two availability an…

### db.py add-conflict — 1 problems, 1 occurrences

- **GAP-795** P3 ×1 scripts/db.py add-conflict: A retired conflict (CONF-0004, recesses along a platform) blocks a different conflict between the same two groups on the same parameter; update-conflict cannot change its domain

### research/retrieval_log.py normalise_quote — 1 problems, 1 occurrences

- **GAP-800** P3 ×1 scripts/research/retrieval_log.py normalise_quote: 'a<b and c>d' still normalises to 'ad': a sign before a letter swallows the text up to the next '>' on both sides of the comparison

### db.py update-conflict — 1 problems, 1 occurrences

- **GAP-868** P3 ×1 scripts/db.py update-conflict: --evidence replaces the evidence of a conflict without saying so; what other sources were cited there is lost unless the caller writes it out again

### web.archive.org — 1 problems, 1 occurrences

- **GAP-870** P3 ×1 web.archive.org: Every connection is reset or refused before a reply (HTTP 403 of 24 bytes on http, reset on https), a control address included; the availability service on archive.org answers

### assess/assess_cell.py — 1 problems, 1 occurrences

- **GAP-872** P3 ×1 scripts/assess/assess_cell.py: A claim whose root is untraced and which names the work it repeats is weighed at the tier of the source that repeats it || CORRECTED 2026-12-24: ANSWERED IN PART. A finding that only repeats a rule (echo_of se…

### db.py add-candidate --title — 1 problems, 1 occurrences

- **GAP-875** P3 ×1 [2 cells by hand] scripts/db.py add-candidate --title: No verb corrects the title of a staged candidate

### db.py correct-source --field authors — 1 problems, 1 occurrences

- **GAP-876** P3 ×1 [1 cells by hand] scripts/db.py correct-source --field authors: The byline and the contact address of one page spell an author differently; correct-source reads authors from a structured payload and cannot choose the byline

### db.py add-term --canonical-en — 1 problems, 1 occurrences

- **GAP-877** P3 ×1 scripts/db.py add-term --canonical-en: The name of a term first met in English must be a piece of the phrase observed (OR-17), so names keep the plural, the article or too little ('mirror' for a mirror in a lift) || CORRECTED 2026-12-24: Cr…

### db.py correct-cell --table evidence_population_match — 1 problems, 1 occurrences

- **GAP-913** P3 ×1 [1 cells by hand] scripts/db.py correct-cell --table evidence_population_match: correct-cell reaches the size and the note of a population grade but not the words that describe who was studied

### db.py correct-cell --table search_candidates — 1 problems, 1 occurrences

- **GAP-914** P3 ×1 [1 cells by hand] scripts/db.py correct-cell --table search_candidates: The address of a staged candidate cannot be replaced by the one that works; correct-cell reaches its notes and status only

### db.py add-gap — 1 problems, 1 occurrences

- **GAP-927** P3 ×1 scripts/db.py add-gap: --distinct-from given more than once keeps only the last value; the numbers must follow one flag. The refusal does not say so

### db.py review-translation — 1 problems, 1 occurrences

- **GAP-930** P3 ×1 [4 cells by hand] scripts/db.py review-translation: A text already marked reviewed cannot be reviewed again, so a review that did not see the present pair of texts cannot be corrected by a verb

### db.py add-parameter — 1 problems, 1 occurrences

- **GAP-946** P3 ×1 scripts/db.py add-parameter: --quantity-kind-quote needs a numeral, so a quantity that its source writes in words (zwei Sekunden) cannot be made a parameter

### migrate_db.py — 1 problems, 1 occurrences

- **GAP-947** P3 ×1 scripts/migrate_db.py: migrate_db.py applies to whatever GUIDEBOOK_DB_PATH names, a scratch copy included, and stops there with a constraint error that does not say which database it was

### db.py add-lens-link — 1 problems, 1 occurrences

- **GAP-972** P3 ×1 scripts/db.py add-lens-link: add-lens-link: extraction 1622 already holds a live context link (5133) for icf_code 'd310'. A figure holds one live link per code; retire it first (retire-lens-link) if its warrant is wrong (a carried link, or …

### (no occurrence) — 178 problems, 0 occurrences

- **GAP-008** P1 ×0 source_locators.doi IS SHUFFLED RELATIVE TO title/authors/pub_year ACROSS THE PRE-RESET MIGRATION, AND IT BREAKS R9 IN BOTH DIRECTIONS. Found by the write path, not by a check: db.py add-source refused REF-00999 (Rouvier 2022) because DOI 1…
- **GAP-009** P1 ×0 EVERY SOURCE ADMITTED BEFORE 2026-09-18 WAS FILED TO EXACTLY ONE SLUG, AND THE CAUSE WAS A MISSING WRITER RATHER THAN A RESEARCH JUDGEMENT. Measured before this batch: select n, count(*) from (select ref_id, count(distinct slug) n from sour…
- **GAP-011** P1 ×0 MULTI-SLUG FILING BREAKS citation_mining_completeness's PER-SLUG SEMANTICS, AND GAP-009's FIX IS WHAT OPENED IT. citation_mining is keyed per (slug, local_ref_id) and log_mining writes one row per (slug, ref_id), but the outstanding-work qu…
- **GAP-012** P1 ×0 EVERY retrieval_log.fetch() CALL IN BATCHES 10-15 OMITS ref_id=, SO THE VERBATIM CHECK RESOLVES TO ITS WEAK BRANCH. quote_in_artefacts(quote, ref_id=...) compares rec.get('ref_id') == ref_id to choose between a SCOPED hit and an UNSCOPED on…
- **GAP-021** P1 ×0 citation_mining.backward AND .forward ARE SET TO 1 ON A PASS THAT WAS DEFERRED, SO THE DIRECTION FLAGS DO NOT MEAN THE PASS RAN -- AND citation_mining_completeness READS THEM AS IF THEY DID. log_mining executes UPDATE citation_mining SET <d…
- **GAP-030** P1 ×0 GAP-008 HAS NOW BLOCKED THE SAME ADMISSION TWICE, AND THIS BATCH HAS THE CONCRETE PROOF OF THE CORRUPTION RATHER THAN THE PATTERN. Rouvier et al. 2022 (10.1371/journal.pone.0269657, PLOS ONE, open access, 76 references deposited) was retrie…
- **GAP-033** P1 ×0 TERM ADJUDICATION HAS NEVER RUN, AND NOTHING SAYS SO. Harvest at evidence, adjudicate at judgment (owner 2026-08-27, overruling DR-2026-08-24 section 2.4). The harvest half works -- derive it with: select count(*) from observed_terms. The a…
- **GAP-086** P1 ×0 THE DEFINITION-OF-DONE GATE READS NEITHER source_scans NOR source_value_extractions, SO COMPLIANT SAYS NOTHING ABOUT THE EXTRACTION ROWS. TOOLING PR (rule 10). Found in sessions session_2026-11-06-pipeline-batch and session_2026-11-06-pipel…
- **GAP-099** P1 ×0 v_scan_ledger COUNTS A pre-screen AS A FULL READING, SO scan_debt FELL ON READINGS WHOSE ABSENCE CLAIMS WERE LATER DISPROVED. TOOLING PR (rule 10). Found by the resolution analysis (scratchpad/session_2026-11-06-pipeline-batch-2/resolution-…
- **GAP-215** P1 ×0 The quantity-kind warrant's digit test admits a quote whose only digit is not a value (a year, a clause number, 'Class 1'); carried by T-137 (a number followed by a unit of the declared kind)
- **GAP-221** P1 ×0 The rule that no translation is shown unreviewed (OD-30) is recorded, not enforced, at the read surface; the reader gate is the render task T-037's, not executed
- **GAP-222** P1 ×0 A translation's review may be recorded in the translator's own session; carried by T-141
- **GAP-223** P1 ×0 A translation identical to its original is accepted; carried by T-141
- **GAP-224** P1 ×0 The translation number rule refuses a change of digit grouping ('1 200 mm' to '1,200 mm'); carried by T-141 and T-008
- **GAP-225** P1 ×0 The translation number rule passes a reordered pair of numbers; carried by T-141 and T-008
- **GAP-226** P1 ×0 The translation number rule passes a changed unit; carried by T-141 and T-008
- **GAP-227** P1 ×0 The translation number rule passes a flipped comparator; carried by T-141 and T-008
- **GAP-255** P1 ×0 v_term_names displays a concept's name by its lowest form number, not by the ratified rule (counted attested appearances, CSA and ISO first), and has no reader; carried by T-142
- **GAP-256** P1 ×0 A term relation's warrant need not concern either of its two terms; carried by T-136 (the warrant's quote must hold a form of each term)
- **GAP-268** P1 ×0 set-parameter-kind refuses a parameter that has an open determination gate; carried by T-138
- **GAP-269** P1 ×0 merge-parameter changes the quantity kind under stored figures (a parameter with a kind merged into one without); carried by T-138
- **GAP-313** P1 ×0 A source with no DOI cannot record its original title; carried by T-027 rewritten
- **GAP-359** P1 ×0 emit_batch_sql.py does not compare the scratch copy's base sha256 with the canonical database's, so a capture from a stale base is not refused and can revert a correction main made (grep -c -i -E 'base hash|stale base|base-sha256' scripts/r…
- **GAP-383** P1 ×0 Parameter 3 (T-104). FAILED: (a) amend-source cannot set verification_method or verification_closure_reason (neither is in _AMENDABLE), so VERIFIED is refused on REF-01013/01014/01016/01026 (verification_method NULL) and a persistent block …
- **GAP-388** P1 ×0 MISSION CRITICAL (owner 2026-11-28, ledger entry 'domains connect to groups automatically'): (1) add-extraction refuses a figure with no lens ('an extraction must be stated in at least one lens (D-0182)'), so evidence is turned away for lac…
- **GAP-007** P2 ×0 relate-extraction HAS NO --verbatim-exempt AND add-extraction DOES, SO A CONDITION READ FROM A NON-UTF-8 PAYLOAD CANNOT BE GIVEN THE EDGE A BLOCKING CHECK DEMANDS. Measured in batch 13 on REF-00997, a legacy OLE .doc encoded CP1252. add-ext…
- **GAP-017** P2 ×0 log-mining COULD NOT EXPRESS A MINING PASS THAT RAN AND FOUND NOTHING, AND NEVER CLEARED A DEFERRAL IT DISCHARGED -- BOTH FIXED THIS BATCH, AND THE GAP RECORDS WHAT IS STILL OWED. Measured on 2026-09-18: (a) the writer refused an empty conn…
- **GAP-031** P2 ×0 THREE FIELDS WITH NO REPAIR PATH, FOUND BY A CODE REVIEW OF BATCH 17 ADMISSIONS. (1) evidence_sources.journal_name is NULL on all 25 rows corpus-wide and correct-source field list does not include it, so the venue of every source in this pr…
- **GAP-034** P2 ×0 AN EVIDENCE RETRIEVAL MADE THROUGH WebFetch LEAVES NO ARTEFACT, AND THE RECORD CANNOT TELL. CLAUDE.md section 5(c): verification must leave an artefact, and scripts/research/retrieval_log.py persists every payload before returning. WebFetch…
- **GAP-038** P2 ×0 THE SEVENTH CAPTURE-PATH BLINDNESS, AND IT WAS FOUND BY THE ROW IT BROKE. add-source could not write source_type, institution, publisher, publisher_location, book_title, series, series_number, report_number, grey_flag or grey_reason — every…
- **GAP-039** P2 ×0 GAP-007 IS CLOSED, AND THE DEFECT WAS WORSE THAN GAP-007 DESCRIBED IT. GAP-007 recorded that relate-extraction lacks --verbatim-exempt while add-extraction has it. The live shape was sharper: add-extraction ACCEPTS --verbatim-exempt and nev…
- **GAP-040** P2 ×0 A FAILED RETRIEVAL WAS RECORDED AS A NULL RESULT, ONE BATCH AFTER THE SAME ERROR WAS RECORDED AS A LESSON. Batch 18 fired three Google Books queries that returned HTTP 429 (daily quota exceeded) and wrote "Google Books 0" into two committed…
- **GAP-042** P2 ×0 FOUR MORE evidence_sources VOCABULARIES LIVE ONLY IN A TEST FILE, AND THE WRITER CANNOT SEE ANY OF THEM. Migration 089 fixed the fifth. Derive the live state rather than trusting this list: python3 -c "import sys;sys.path.insert(0,'scripts'…
- **GAP-043** P2 ×0 TWO WRITER-REACH DEFECTS FOUND BY A CODE REVIEW OF BATCH 19, both narrower than they look and both leaving a column no sanctioned verb can fix. (1) journal_name AND publisher ARE NOW CORRECTABLE ONLY ON DOI-BEARING ROWS. Batch 19 added them…
- **GAP-044** P2 ×0 A KNOWN-WRONG AUTHOR ROW THAT NO SANCTIONED WRITER CAN CORRECT. REF-01002's fourth author is stored as 'Weiner, Jerome M.' (from TRID, a record GAP-026 already showed wrong on its publisher field). The publisher's own table of contents for …
- **GAP-062** P2 ×0 SIX VIEWS DO NOT FILTER A SUPERSEDED SOURCE, SO A TOMBSTONE STILL READS AS LIVE THROUGH THEM. supersede-source (T1, PR #168) writes evidence_sources.superseded_by_ref_id; assess_cell.gather_sources and test_db_integrity D04 and A09 honour i…
- **GAP-064** P2 ×0 WRITER GAP: add-parameter SCREENS ONLY THE TERM'S canonical_en FOR A DIRECTION OR A VALUE; THE DEFINITION AND scope_note ARE NOT READ. TERM-003 ('Minimum space ...') and TERM-005 ('Maximum force ...') were promoted with a definition that st…
- **GAP-065** P2 ×0 A CAPTURED UPDATE CARRIES NO OLD-VALUE GUARD. emit_batch_sql.py writes UPDATE statements that set absolute captured values keyed on the primary key alone, so a data migration applied after another change to the same column silently overwrit…
- **GAP-066** P2 ×0 THE BOOK-SURFACE PARTS ARE STALE AGAINST THE DATABASE AND NO CHECK COVERS THEM. parts/v10/ is generated by scripts/generate_parts.py, which scripts/regenerate_derived.sh does not run and no registered check compares. Derive the drift: the '…
- **GAP-088** P2 ×0 A RESULT PAYLOAD CAN BE LINKED TO A SEARCH ONLY IF THE SEARCH'S query_text NAMES THE PAYLOAD'S HOST, AND A WebSearch LEAVES NO PAYLOAD AT ALL. TOOLING PR (rule 10). Found in sessions session_2026-11-06-pipeline-batch and session_2026-11-06-…
- **GAP-089** P2 ×0 pages_read ON A SCAN ROW COUNTS THE PAGES HELD, NOT THE PAGES READ, SO A POINTER SCAN READS AS A FULL READ. TOOLING PR (rule 10). Found in sessions session_2026-11-06-pipeline-batch and session_2026-11-06-pipeline-batch-2 (PRs 211 and 212);…
- **GAP-091** P2 ×0 A SEARCH RUN BECAUSE A CRITIC FOUND A QUERY-SHAPE FAILURE CANNOT BE LABELLED adversarial-pass AT WRITE TIME. TOOLING PR (rule 10). Found in sessions session_2026-11-06-pipeline-batch and session_2026-11-06-pipeline-batch-2 (PRs 211 and 212)…
- **GAP-092** P2 ×0 A CATALOGUE READING DEPENDS ON THE READER'S KEYWORDS, AND THEY MISSED STATED FIGURES IN BOTH BATCHES. PROCESS AND TOOLING. Found in sessions session_2026-11-06-pipeline-batch and session_2026-11-06-pipeline-batch-2 (PRs 211 and 212); the ad…
- **GAP-146** P2 ×0 Grey has two homes on a source (its evidence type and a grey flag with a reason)
- **GAP-147** P2 ×0 An access need's 'absorbs' cell holds a delimited list of populations and situations
- **GAP-149** P2 ×0 The cell-status read finds a parameter's open gaps only through gaps.parameter_id, which most open gaps leave empty, so a gap that names its parameter only in its text does not reach the cell (select count(*), sum(parameter_id is not null) …
- **GAP-150** P2 ×0 The cell-status read does not model a BLOCKED scan status
- **GAP-151** P2 ×0 The cell-status read does not model a lens given twice
- **GAP-152** P2 ×0 The cell-status read drops an empty identity flag, so the read is unfiltered
- **GAP-153** P2 ×0 The cell-status read matches two lens codes on figures whose codes sit on separate link rows (one EXISTS per lens column), where the specification requires one row
- **GAP-154** P2 ×0 Refusals for a deprecated identity code name a --needs flag on writers that have none (add-population-match, add-population-icf-link)
- **GAP-155** P2 ×0 amend-identity still edits a deprecated identity code
- **GAP-156** P2 ×0 base_jurisdictions, base_quantity_kinds and base_units have no gloss in governance/owner-browser.yaml, so the owner's page build reports them on every build (python3 -I -c "import yaml,sqlite3;o=yaml.safe_load(open('governance/owner-browser…
- **GAP-158** P2 ×0 A parent identity cell reads only its own ICF map rows while it gathers its descendants' figures; the ratified fix (read the descendants' rows) has no task
- **GAP-159** P2 ×0 No verb folds the letter case of a stored language column, so the ratified case fold cannot be written through the write path and its follow-on is blocked
- **GAP-160** P2 ×0 Nothing writes a decision's status, so baseline decisions the term plan superseded in prose stay ACTIVE
- **GAP-161** P2 ×0 No writer reaches the subject table of an adversarial finding, so rows naming a renamed table cannot be moved
- **GAP-162** P2 ×0 The element determination has no design file, so nothing of it can be built
- **GAP-163** P2 ×0 The typed circumstance carrier has no design file, so 'the same lens and context' has only its lens half built
- **GAP-199** P2 ×0 Through the Python entry a source value outside its column's vocabulary reaches the INSERT as a raw CHECK error instead of a refusal that names it; carried by T-141
- **GAP-200** P2 ×0 amend-term cannot mint a topic area, so moving a term that is the only carrier of its area cannot be undone; carried by T-135 (topic areas held as rows)
- **GAP-201** P2 ×0 The engine links the newest retired row, including one retired for error, instead of following only an explicit successor pointer; carried by T-141
- **GAP-202** P2 ×0 A source written in a language the language-jurisdiction map does not hold cannot state its language, and a NULL language is read as English; carried by T-141 (a language vocabulary held as rows)
- **GAP-204** P2 ×0 The two citation-mining skills stay silent on a source outside the research scope: no route stages it as a lead until T-052 (stage it through add-code-lead) is executed
- **GAP-205** P2 ×0 The owner page's options for an open QUESTION gate read as a wrong-evidence prompt; carried by T-141
- **GAP-206** P2 ×0 The QUESTION-gate verbs stamp 'YYYY-MM-DD HH:MM' into columns whose older rows hold ISO-8601 with an offset; carried by T-141
- **GAP-207** P2 ×0 The delegated-prefix refusal has three homes (inline in add_jurisdiction, inline in add-alias, and _owner_approval); carried by T-141
- **GAP-208** P2 ×0 register-root's root type is never read by v_value_independence, which reads the figure's own root type, so the two can contradict; carried by T-141
- **GAP-209** P2 ×0 A figure can carry both root_ref_id and root_id, and the independence view then ignores root_id; carried by T-141
- **GAP-210** P2 ×0 Migration 135's crossing table lets a NULL status pass its CHECK and read as live; only the verbs refuse it; carried by T-141
- **GAP-211** P2 ×0 Migration 135's crossing table accepts a self-successor; only the verbs refuse it; carried by T-141
- **GAP-212** P2 ×0 Migration 135's crossing table accepts an empty retired_at; only the verbs refuse it; carried by T-141
- **GAP-213** P2 ×0 The approving ledger entry of add-lang-jur-pair, set-pair-scope and add-identity is checked and printed but stored in no column; carried by T-141
- **GAP-219** P2 ×0 gaps.status has a LIKE pattern and no vocabulary CHECK, so dbcore.check_values reads no set from it and re-entry edge B10 cannot name 'open'; carried by T-141
- **GAP-228** P2 ×0 A stale requested translation has no verb that closes it; carried by T-141 (withdraw-translation)
- **GAP-229** P2 ×0 A retired connection's retirement_reason and retired_by_session have no reader: no live view per table and no 'connections --retired' exist, though the third adjudication records them closed (select name from sqlite_master where type='view'…
- **GAP-230** P2 ×0 The retirement CHECKs of connections and admission edges accept empty strings for retired_at, retired_by_session and retirement_reason; carried by T-141
- **GAP-234** P2 ×0 scripts/validate_cross_refs.py resolves a retired connection id without flagging it as a withdrawn claim, while the graph extractor drops it; carried by T-141
- **GAP-251** P2 ×0 The amend verbs keep a row's old value only as a dated line in notes, and the next amend overwrites updated_by_session: there is no typed amendment record; carried by T-139
- **GAP-257** P2 ×0 The term relation table accepts has-parameter beside has-provision for one pair; carried by T-136
- **GAP-258** P2 ×0 The term relation table accepts a cycle of broader longer than two; carried by T-136
- **GAP-259** P2 ×0 base_parameters.direction_ref_id remains a foreign key into evidence_sources, a base table pointing into evidence against OD-71; carried by T-136
- **GAP-260** P2 ×0 No route adds a unit by data and base_units has no warrant column, so units enter only by a hand-written migration; carried by T-137 (add-unit)
- **GAP-261** P2 ×0 Degrees on the gradient kind cannot be held by a linear factor, so a degree figure and a percent figure of one cell are not compared; carried by T-143
- **GAP-262** P2 ×0 The stale-determination check filters on the current rule version, so a determination written under an older rule reads current; carried by T-137 and T-132
- **GAP-265** P2 ×0 specifications.value_min and value_max are REAL columns, so a stored bound is a float; carried by T-137 (exact text with its unit, before T-110)
- **GAP-283** P2 ×0 The lens bases named_in_text and heading still accept ALL as an identity; only context refuses it; carried by T-138 (T-056 part 1)
- **GAP-285** P2 ×0 The lens writer warns on a heading-only figure that the code-value audit excludes
- **GAP-293** P2 ×0 A source-parameter pair whose only figure is withdrawn as misread reads READ-NOTHING-FOUND and scan_debt owes nothing; carried by T-138
- **GAP-312** P2 ×0 No source can record an edition; carried by T-027 rewritten (a judged value warranted by the source's own statement)
- **GAP-314** P2 ×0 evidence_sources.code_currency_status has no CHECK: its vocabulary is parsed from a governance sentence, so a reworded sentence makes every currency write refuse and its test skip; carried by T-027
- **GAP-315** P2 ×0 v_evidence_authors does not show the given name as stored; carried by T-141 (a view edit)
- **GAP-324** P2 ×0 add-extraction still offers --figure-role derived at the parser though the CLI cannot complete it (derive-extraction is the route)
- **GAP-325** P2 ×0 v_determination_provenance shows a NULL claim_text for a governing derived figure
- **GAP-355** P2 ×0 record-adversarial-pass refuses a second pass for the same subject_session, so a batch whose tasks each had a critic cannot record their findings as passes
- **GAP-356** P2 ×0 dispose-adversarial-finding --disposition REPAIRED requires a data migration path, so a finding repaired by a tooling commit cannot be disposed REPAIRED
- **GAP-358** P2 ×0 add-gap refuses an open gap whose six subject cells (parameter, identity, icf, needs, jurisdiction, language) are identical to those of an open gap, so two distinct issues about the same single parameter or code cannot both carry that value…
- **GAP-362** P2 ×0 Admissions outside the owed language-jurisdiction pairs are reported by no reader (db.py coverage counts searches by slug)
- **GAP-364** P2 ×0 scripts/migrate_db.py does not keep its refusals in the refusal record (grep -c record_refusal scripts/migrate_db.py)
- **GAP-365** P2 ×0 scripts/research/page_image.py does not keep its refusals in the refusal record (grep -c record_refusal scripts/research/page_image.py)
- **GAP-366** P2 ×0 scripts/research/retrieval_log.py does not keep its refusals in the refusal record (grep -c record_refusal scripts/research/retrieval_log.py)
- **GAP-367** P2 ×0 No verb changes an existing gap's priority or text (amend-gap only appends a note), so correcting a filed batch costs a revert and a refile
- **GAP-368** P2 ×0 English renderings sit in claimed_value and claimed_unit of figures from non-English sources, which the owner's 2026-11-20 statement (ACTION 2: an English rendering is not written into claimed_value or claimed_unit) forbids. The real transl…
- **GAP-369** P2 ×0 evidence_sources.lang_detected is NULL on 8 sources (select ref_id from evidence_sources where lang_detected is null and language is null), so translations --due-at judgment treats them as English and owes nothing for them. Their titles rea…
- **GAP-370** P2 ×0 Units outside base_units on numerical and range figures cannot be added (B, owner 2026-11-20 'convert units'): base_units is not in dbcore.writable_tables and no add-unit verb exists, so N (operating force), points (LRV contrast) and the ba…
- **GAP-372** P2 ×0 These claim_text cells are cut off in the stored extraction, so no honest English rendering exists and each was rejected at review: extraction ids 30, 102, 105, 112, 115, 141, 202, 207, 208, 209, 215. The full passage of each is quoted in t…
- **GAP-373** P2 ×0 Non-English text outside source titles and figure claim_text is not owed and not translated, so an English reader cannot read it: the clause labels in source_value_extractions.source_section and the loc_* columns, extraction_relations.quote…
- **GAP-382** P2 ×0 adversarial_pass_recorded (governance/check-registry.yaml) reads the tables the 2026-08-19 RULE names, and identity_need_icf is not among them: grep -rl identity_need_icf scripts/audit prints nothing, so a session that fills the table owes …
- **GAP-384** P2 ×0 FAILED: db.py log-search takes the prior expectation and the results in one call, and with no results it refuses (--results-found 0 needs --absence-class; refusals.jsonl 2026-11-28 01:30), so R8's 'log the query and prior before running it'…
- **GAP-386** P2 ×0 FAILED: scripts/research/emit_batch_sql.py refuses when GUIDEBOOK_DB_PATH (pointed at the scratch copy for db.py verbs) is also read as the canonical database: '--scratch and --canonical are the same file', and it takes no --session so the …
- **GAP-389** P2 ×0 No verb corrects an extraction's direction_rationale (OD-127). REF-00992's re-read and the rationale's correction are owed and were NOT done in session session_2026-12-02-ccr-ca753641-j4c63c. || CORRECTED 2026-12-02: direction_rationale is …
- **GAP-393** P2 ×0 Defects found by the adversarial pass in this session's committed rows that no verb corrects (a tooling-PR matter, rule 10): (1) bibliographic fields of a DOI-less source cannot be corrected (REF-01041 title; REF-01037 and REF-01038 author …
- **GAP-405** P2 ×0 SR-03 spot repair by Opus-class writer: amend-population-match is a silent no-op when the grade is unchanged. Called with --match-grade PROXY (the stored grade) and a --reason correcting the note, it returned changed:false and discarded the…
- **GAP-427** P2 ×0 record-adversarial-pass accepts any hexadecimal string as --subject-commit without resolving it in git: pass 17 was stored with a hash that does not exist and could not be amended (no verb edits adversarial_passes). Writer fix: resolve --su…
- **GAP-428** P2 ×0 No verb re-points a translation: db.py has request-, record- and review-translation, and none of them changes translations.source_row_key (a corrected translation is a new row that supersedes, which asks for a second translation and a secon…
- **GAP-429** P2 ×0 No verb corrects a held jurisdiction name: base_jurisdictions.name_en for KR is 'South Korea', and the owner directed it be named as the UN M49 list names it, 'Republic of Korea' (ledger 'Owner instruction 2026-12-15 (second) — South Korea …
- **GAP-430** P2 ×0 Missing verb (rule 10, for a tooling PR): no writer corrects the title of a source with no DOI from its logged bytes. Found 2026-12-15 repairing premise-check finding F22: REF-01041's stored pub_title 'BR18 — Adgangsforhold (§ 48 - § 62), l…
- **GAP-431** P2 ×0 Missing verb (rule 10, for a tooling PR): no writer sets harm_finding on an existing extraction. amend-extraction refuses it (_NOT_AMENDABLE_SVE: 'set with the row ... by the writer that grades it; no ruling opens it to amendment'). Found 2…
- **GAP-447** P2 ×0 Units the unit table lacks, met in Germany's workplace rule and the schAUT handbook, so these stated figures are held back from the figure table (a unit enters only by a schema migration, GAP-260). ASR V3a.2 (REF-01120): torque 2.5 Nm for d…
- **GAP-716** P2 ×0 The stopping rule asks every counted query of ramp slope in German to contain 'Gefälle', the only German form attested as a name of the term. The rules and papers read say Neigung, Längsneigung and Steigung; Rampenneigung and Steigung are h…
- **GAP-023** P3 ×0 GAP-019 RESOLVED 2026-09-18, AND HALF OF WHAT IT CLAIMED WAS AN INSTRUMENTATION ERROR OF MINE THAT MUST BE RETRACTED. THE REAL DEFECT, FIXED: the gate cap at assess_cell.py (state stated + any binding gate -> provisional) downgraded the cel…
- **GAP-035** P3 ×0 THREE FIELDS THAT CAN ONLY BE RIGHT OR WRONG, NEVER INFORMATIVE (rule 8). (1) doctrine_sha in every attestation: the schema checks seven hex characters and nothing else, adherence_log_audit documents a Doctrine-SHA consistency check that is…
- **GAP-036** P3 ×0 tools/pipeline_walk.py ATTRIBUTES ONLY CREATED ROWS, SO A BATCH THAT MINES LOOKS IDLE. It derives session columns through batch_capture_report._session_cols -- created_by_session, applied_by_session -- and never updated_by_session. This bat…
- **GAP-056** P3 ×0 scripts/db.py's _require_verbatim digit-check (add-extraction's claimed_value verification, ~line 6579) was widened 2026- to accept CJK numerals alongside Arabic digits, but has no path for LATIN-SCRIPT SPELLED-OUT CARDINAL NUMBERS -- e.g. …
- **GAP-093** P3 ×0 update-locator REWRITES created_by_session AND created_at ON A STASH ROW ALTHOUGH ITS DOCSTRING SAYS ONLY THE STATUS MOVES. TOOLING PR (rule 10). Found in sessions session_2026-11-06-pipeline-batch and session_2026-11-06-pipeline-batch-2 (P…
- **GAP-180** P3 ×0 The general reason check was not tightened against zero-width text; only the figure retirement verb refuses it
- **GAP-184** P3 ×0 /simplify skipped: fk_declared could read any registry's status and successor in place of the check_identity_live call sites
- **GAP-185** P3 ×0 /simplify skipped: the amendable fields of amend-source (_AMENDABLE) have no per-field spec (the CHECK on code_currency_status skipped with it is a row of its own)
- **GAP-186** P3 ×0 /simplify skipped: add-alias does not use require_approval_heading (moving it changes the refusal wording)
- **GAP-187** P3 ×0 /simplify skipped: no shared dbcore.insert_row helper
- **GAP-188** P3 ×0 /simplify skipped: the searched-pairs rule is held by cell_status, coverage --slug and v_research_scope instead of one view (a migration)
- **GAP-189** P3 ×0 /simplify skipped: cell_status does not reuse the engine's _lens_clause (db.py would import the engine)
- **GAP-190** P3 ×0 /simplify skipped: no shared formatter for the determinations a gate reads (the gates are independent by design)
- **GAP-191** P3 ×0 /simplify skipped: cell_status, the batch-done block and _identity_carriers were not reduced in queries (no measurable saving at this scale)
- **GAP-192** P3 ×0 /simplify skipped: the pipeline_contract_audit selftest's header pin stays weakened until OD-17
- **GAP-193** P3 ×0 Two identical table-listing helpers have no shared home (to merge when either file is next touched)
- **GAP-216** P3 ×0 insert_parameter records its judgment under a blank session; carried by T-141
- **GAP-252** P3 ×0 term_label_picks.judge and reason have no blank CHECK; only the writer refuses a blank; carried by T-141 (a CHECK at the table's next rebuild)
- **GAP-270** P3 ×0 The locator CHECK body is hand-copied in term_aliases, term_relations and base_parameters
- **GAP-271** P3 ×0 U+034F (combining grapheme joiner, category Mn) is outside dbcore.blank_chars() and still passes the blank and zero-width guards; closing it changes T-078's definition and no task carries it
- **GAP-284** P3 ×0 retire-lens-link can leave a code figure with only an ICF link and no warning
- **GAP-286** P3 ×0 The word-boundary matcher of the lens writer and locate_quote does not find a term inside Chinese text, written without spaces
- **GAP-287** P3 ×0 The word-boundary matcher of the lens writer and locate_quote does not find a term inside Japanese text, written without spaces
- **GAP-295** P3 ×0 INSERT OR REPLACE of a retired figure's id un-retires it; a trigger cannot close that without recursive triggers
- **GAP-322** P3 ×0 amend-extraction refuses a value-first or unit-first reorder in both directions on a synthetic row that no live row has
- **GAP-326** P3 ×0 v_coverage_parameter_via_admission silently drops a search whose jurisdiction is not trimmed
- **GAP-327** P3 ×0 v_coverage_parameter_via_admission silently drops a search whose jurisdiction is not case-folded
- **GAP-328** P3 ×0 v_coverage_parameter_via_admission silently drops a search tagged with a regional form such as 'en-US'
- **GAP-329** P3 ×0 v_coverage_parameter_via_admission silently drops a search for an owed pair on a sub-national code
- **GAP-330** P3 ×0 Summing sources_admitted over the pairs of v_coverage_parameter_via_admission counts a source more than once; only the view's comment says so
- **GAP-332** P3 ×0 v_coverage_parameter_via_admission is a cross join whose cost grows with parameters and searches; no reader runs it yet
- **GAP-347** P3 ×0 close-gap cannot point at the gap_mining attempt (outcome closure_evidence_found) that closed a gap; a closing by mining is recorded as a reason in words
- **GAP-348** P3 ×0 A pointer of only U+FFA0 passes dbcore.is_blank and the gaps CHECK
- **GAP-349** P3 ×0 A pointer of U+115F with U+1160 passes dbcore.is_blank and the gaps CHECK
- **GAP-350** P3 ×0 A pointer of only U+FE0F passes dbcore.is_blank and the gaps CHECK
- **GAP-351** P3 ×0 A NUL inside a gap's resolved_by_session or resolution_ref is not refused by the schema
- **GAP-352** P3 ×0 A resolved_at stamp in the future is not refused by the gaps schema
- **GAP-353** P3 ×0 The gaps CHECK skips its not-before-created_at test on rows whose created_at is a date alone (select count(*) from gaps where length(created_at) = 10)
- **GAP-354** P3 ×0 load_units re-runs its unit queries on every figure_refusal call instead of reading the unit table once
- **GAP-357** P3 ×0 migrate_db.py stamps data_migrations.applied_by_session only when given --session; it does not read the session the migration file's header names, so a migration applied without the flag carries none
- **GAP-363** P3 ×0 The word-boundary matcher _as_whole_words does not find a Korean form with a particle attached (경사로 in 경사로의)
- **GAP-371** P3 ×0 REF-00994's pub_title 'IPC Accessibility Guide, 4th edition' is composed from the publisher's file name; the retrieved PDF's cover reads 'Accessibility Guide', 'October 2020', International Paralympic Committee (page render retrieval-log/se…
- **GAP-374** P3 ×0 retrieval_log._failure_reason accepts any HTTP 2xx, so a page that holds none of the source's text satisfies the VERIFIED-needs-a-retrieval refusal. REF-00990 and REF-00991 each logged an 800-byte e-Gov app shell (sha256 prefix d984761f) as…
- **GAP-375** P3 ×0 REF-01017 stores its original title with the diacritics stripped (esteettomyydesta; the source reads esteettomyydesta with the diacritics) and an English gloss inside the same cell, then was translated without being flagged. Correct the sto…
- **GAP-376** P3 ×0 Duplicate sources hold the same document and each was translated twice: REF-01026 and REF-01032 (the same Decree-Law 163/2006; figures 95-97 equal 109-111) and REF-01019 and REF-01031 (the same Korean annex; figures 82-83 equal 107-108). De…
- **GAP-413** P3 ×0 Tooling gap: no quantity kind area_ratio and no numeral warrant for 'quart' (DMA p.18), so TERM-097 equivalent sound absorption area stays declined; amend-extraction cannot correct loc_note or source_section; amend-population-match cannot r…
- **GAP-432** P3 ×0 Two missing writer paths for a refiled extraction (rule 10, for a tooling PR), found 2026-12-15 by the adversarial pass on the data repairs (finding 3). (a) SLUG: add-extraction has no --slug and amend-extraction refuses slug (_NOT_AMENDABL…
- **GAP-436** P3 ×0 FAILED: correcting a wrong text cell of a source_locators row (authors, title, pub_year, notes, recovered_from) after the fact; update-locator changes status only (git grep -n 'def update_locator' -A12 -- scripts/db.py). WORKAROUND: logged …
- **GAP-437** P3 ×0 FAILED: correcting source_slug_links.relevance_note (a link's stated warrant) after it overstated its source; no verb amends it and link-source-slug refuses a second link. WORKAROUND: logged spot repairs in session session_2026-12-16-lrv-re…
- **GAP-438** P3 ×0 FAILED: correcting source_scans.notes and observed_terms.locator after the fact; no verb amends either. WORKAROUND: logged spot repairs in session session_2026-12-16-lrv-repairs (the scan note was appended to, not replaced). PROPOSED: none;…
- **GAP-439** P3 ×0 FAILED: recording on a logged search the forms it fired (search_execution_forms) and its mining direction and mined ref (search_executions.mining_direction, mined_ref_id), and clearing a typed jurisdiction, after the row was written; amend-…
- **GAP-440** P3 ×0 journal_name stores the entity form of an ampersand ('Journal of Transport &amp; Health', 'HERD: Health Environments Research &amp; Design Journal') because it is copied byte for byte from the Crossref payload and the verifier compares byte…
- **GAP-441** P3 ×0 FAILED: correcting observed_terms.locator after the fact; no verb amends it (grep -n -i 'amend.observ\|update_observ' scripts/db.py prints nothing). WORKAROUND: logged spot repair in session session_2026-12-16-lrv-repairs (spot-repairs.json…
- **GAP-442** P3 ×0 FAILED: recording on a logged search the forms it fired after the row was written (search_execution_forms); log-search resolves forms only when it writes the row (grep -n 'INSERT INTO search_execution_forms' scripts/db.py shows only that wr…
- **GAP-443** P3 ×0 FAILED: clearing a typed jurisdiction (search_executions.jurisdiction) after the row was written; amend-search appends notes and raises flags. WORKAROUND: logged spot repair in session session_2026-12-16-lrv-repairs. NOTE: clearing it makes…
- **GAP-444** P3 ×0 FAILED: setting mining_direction and mined_ref_id on a logged search after the row was written; amend-search --set-mined-ref-id refuses when the direction is NULL (grep -n 'set-mined-ref-id' scripts/db.py). WORKAROUND: logged spot repair in…
- **GAP-445** P3 ×0 A CLASS of pre-reset source_locators rows keyed on a ref whose evidence_sources twin is a different work: REF-00522 and REF-00530 were repaired in session session_2026-12-16-lrv-repairs; REF-00078 is not (its locator reads 'MS housing desig…
- **GAP-461** P3 ×0 Writers that refuse a same-session correction, met in research run 1 for Germany and worked around by logged hand fixes (scratchpad/session_2026-12-23-research-run-1-deu/spot-repairs.jsonl): add-alias cannot retype or un-attest a held form;…


## 3. Problems closed (229), by the tool that raised them

### db.py add-extraction — 23 problems, 434 occurrences

- **GAP-783** P3 ×145 [CLOSED-INVALID] scripts/db.py add-extraction: add-extraction: the warrant 'personnes ayant une déficience visuelle' (basis heading) is not, on word boundaries, in the figure's source_section (its heading), or its clause's labels and a file saved for its so…
- **GAP-581** P3 ×83 [CLOSED-INVALID] [recurred 79x after closing] scripts/db.py add-extraction: add-extraction: --stated named asserts the source NAMES this referent by the label given ('the recommended minimum luminance contrast of 30% in standards for building elements'), but --quote does not contain th…
- **GAP-526** P3 ×59 [CLOSED-INVALID] [recurred 58x after closing] scripts/db.py add-lens-link: add-lens-link: the warrant 'Seventeen individuals with spinal cord injury (SCI)' (basis study_participants) is not, on word boundaries, in the study_population of an evidence_population_match row for REF-00985. …
- **GAP-477** P3 ×57 [CLOSED-FIXED] scripts/db.py add-extraction: add-extraction: --value-as-written was given, but the quote states every claimed number as a numeral. The column holds the source's wording of a figure it does not write as a numeral; it is not for copying one.…
- **GAP-523** P3 ×32 [CLOSED-FIXED] scripts/db.py add-extraction: add-extraction: the warrant '車椅子使用者用便房' (basis heading) is not, on word boundaries, in the figure's source_section (its heading). A link rests on words the source holds, never on memory (CLAUDE.md 5(c)); a basi…
- **GAP-631** P3 ×15 [CLOSED-FIXED] [recurred 14x after closing] scripts/db.py add-extraction: add-extraction: --value-as-written '5 Minuten' states a figure of its own (['5']) that is not a reading of the claimed value '300'. It may hold numerals only where they are ambiguous (1,200) and one reading is …
- **GAP-887** P3 ×11 [CLOSED-FIXED] scripts/db.py add-extraction: add-extraction: --verbatim-exempt was given, but --claim-text DOES occur in a persisted artefact (found in session_2026-12-24-research-run-9-topics-sv/3fd7bef476415ceb-full-text.txt, retrieved for REF-01176). D…
- **GAP-595** P3 ×4 [CLOSED-INVALID] [recurred 3x after closing] scripts/db.py add-extraction: add-extraction: to_kind=unnamed requires stated=unnamed -- the two describe the same fact from two columns and must not disagree.
- **GAP-596** P3 ×4 [CLOSED-INVALID] [recurred 3x after closing] scripts/db.py add-extraction: add-extraction: the warrant 'users' (basis context) is not, on word boundaries, in the figure's claim_text, its source_section, or a file saved for REF-00988. A link rests on words the source holds, never on me…
- **GAP-878** P3 ×4 [CLOSED-INVALID] scripts/db.py add-extraction: add-extraction: the warrant 'learners with hearing impairments' (basis named_in_text) is not, on word boundaries, in the figure's claim_text, or a file saved for REF-01058. A link rests on words the source hold…
- **GAP-598** P3 ×3 [CLOSED-INVALID] [recurred 2x after closing] scripts/db.py add-extraction: add-extraction: extraction 449 already carries this exact row (REF-00987, provision TERM-006, claim, value, text and locator; the lens is not part of a figure's identity). A byte-identical copy is not a second …
- **GAP-630** P3 ×3 [CLOSED-INVALID] scripts/db.py add-extraction: add-extraction: the --claim-text is not inside clause 82's text, so the figure was not read from that clause. Point at the clause that holds the quote. Nothing was written.
- **GAP-853** P3 ×3 [CLOSED-FIXED] [recurred 2x after closing] scripts/db.py add-extraction: add-extraction: extraction_relations.to_kind does not accept 'code_class'. The schema's own CHECK declares: ['own_sample', 'prior_source', 'standard', 'unnamed']. Pass one of them. Nothing was written.
- **GAP-632** P3 ×2 [CLOSED-FIXED] scripts/db.py add-extraction: add-extraction: --clause-id reaches the locator through the clause row, so --source-section would write it a second time (CLAUDE.md rule 5). Drop them. Nothing was written.
- **GAP-648** P3 ×1 [CLOSED-FIXED] scripts/db.py add-extraction: (silent) each add-extraction, and each record-translation after it, takes several seconds because the quote is looked for in the whole retrieval log
- **GAP-649** P3 ×1 [CLOSED-DUPLICATE] scripts/db.py add-extraction: REFUSING: add-extraction: --clause-id reaches the locator through the clause row, so --source-section would write it a second time (CLAUDE.md rule 5). Drop them.
- **GAP-650** P3 ×1 [CLOSED-DUPLICATE] scripts/db.py add-extraction: REFUSING: add-extraction: --value-as-written '5 Minuten' states a figure of its own (['5']) that is not a reading of the claimed value '300'.
- **GAP-692** P3 ×1 [CLOSED-INVALID] scripts/db.py add-extraction: --to-extraction 'None' is not an integer.
- **GAP-718** P3 ×1 [CLOSED-INVALID] scripts/db.py add-extraction: add-extraction: extraction 644 already carries this exact row (REF-01120, parameter 35, claim, value, text and locator; the lens is not part of a figure's identity). A byte-identical copy is not a second readin…
- **GAP-756** P3 ×1 [CLOSED-INVALID] scripts/db.py add-extraction: add-extraction: --claimed-value 'alternative Maßnahmen, z. B. Treppensteighilfen, Treppenlifte oder Plattformaufzüge' does not occur in --claim-text, and REF-01120 is recorded as 'DE', not English. A qualitativ…
- **GAP-810** P3 ×1 [CLOSED-FIXED] scripts/db.py add-extraction: add-extraction: stated=unnamed cannot carry a row referent -- an unnamed referent has, by definition, nothing this project could have resolved to a row.
- **GAP-879** P3 ×1 [CLOSED-INVALID] scripts/db.py add-extraction: add-extraction: --claimed-unit 'dBA' is not a unit of base_units, which holds '%', 'N', 'dB', 'kelvin', 'mm', 'points', 's', 'cm', 'in', 'min', 'rise:run ratio', 'ft', 'm'. Write the unit as a row of base_units…
- **GAP-963** P3 ×1 [CLOSED-FIXED] scripts/db.py add-extraction: base_units has no ms, and --value-as-written refuses '500 ms' for 0.5 s, so a figure written in milliseconds cannot be a numerical row

### db.py add-lens-link — 4 problems, 151 occurrences

- **GAP-867** P3 ×142 [CLOSED-FIXED] [recurred 134x after closing] scripts/db.py add-lens-link: add-lens-link: extraction 1987 already holds a live context link (6350) for identity_code 'MOB'. A figure holds one live link per code; retire it first (retire-lens-link) if its warrant is wrong (a carried link,…
- **GAP-588** P3 ×5 [CLOSED-INVALID] [recurred 2x after closing] scripts/db.py add-lens-link: add-lens-link: extraction 266 already holds a live named_in_text link (275) for identity_code 'BLIND'. A figure holds one live link per code; retire it first (retire-lens-link) if its warrant is wrong (a carried…
- **GAP-905** P3 ×3 [CLOSED-FIXED] scripts/db.py add-lens-link: add-lens-link: extraction 2775 already holds a live context link (9071) for needs_code 'A-SELFCARE'. A figure holds one live link per code; retire it first (retire-lens-link) if its warrant is wrong (a carried l…
- **GAP-842** P3 ×1 [CLOSED-FIXED] [26 cells by hand] scripts/db.py add-lens-link: No verb corrects the reason of a link; retiring and writing again would take two calls for each of the links

### db.py add-candidate — 4 problems, 74 occurrences

- **GAP-635** P3 ×46 [CLOSED-INVALID] [recurred 34x after closing] scripts/db.py add-candidate: found_under_slug is required unless --exec-id names a search that has no slug (one logged with --parameter or --mined-ref-id): a candidate found under a slug says which.
- **GAP-565** P3 ×15 [CLOSED-INVALID] [recurred 14x after closing] scripts/db.py add-candidate: add-candidate: 'transcripts/harness_1ffca596/main.jsonl' is not a tracked file. An untracked transcript is not yet an artefact (CLAUDE.md rule 6).
- **GAP-544** P3 ×9 [CLOSED-INVALID] [recurred 4x after closing] scripts/db.py add-candidate: add-candidate: (exec 230, 'exec 230 result list') is not a row of search_execution_artefacts. Link it first (log-search --result-artefact or amend-search --add-result-artefact).
- **GAP-489** P3 ×4 [CLOSED-INVALID] [recurred 3x after closing] scripts/db.py add-candidate: disposition=ADMITTED requires locator_status=RESOLVED. R15: a staged candidate description is a hypothesis, and admitting one whose locator was never resolved is how a guess becomes a fact.

### research/retrieval_log.py — 8 problems, 53 occurrences

- **GAP-645** P3 ×41 [CLOSED-INVALID] [recurred 39x after closing] scripts/research/retrieval_log.py: HTTP 404 for https://www.schwerhoerigen-netz.de/barrierefrei.pdf and for the copy at www.ur.de
- **GAP-695** P3 ×4 [CLOSED-DUPLICATE] scripts/research/retrieval_log.py: curl exit 35: no HTTP response reached for https://www.pedocs.de/volltexte/2018/16043/pdf/Trescher_2018_Kognitive_Beeintraechtigung_und_Barrierefreiheit.pdf
- **GAP-694** P3 ×2 [CLOSED-DUPLICATE] scripts/research/retrieval_log.py: curl exit 56: no HTTP response reached for https://opus4.hbz-nrw.de/opus45-bast/files/793/V242_Barrierefrei.pdf
- **GAP-696** P3 ×2 [CLOSED-DUPLICATE] scripts/research/retrieval_log.py: HTTP 404 for https://dspace.ub.uni-siegen.de/jspui/bitstream/ubsi/518/1/konieczny.pdf
- **GAP-697** P3 ×1 [CLOSED-DUPLICATE] scripts/research/retrieval_log.py: HTTP 403 for https://www.ortsamtschwachhausenvahr.bremen.de/sixcms/media.php/13/170320%20Anlage%207%20%28Landesbehindertenbeauftragter%20zur%20Bordsteinh%C3%B6he%29.pdf
- **GAP-699** P3 ×1 [CLOSED-DUPLICATE] scripts/research/retrieval_log.py: REFUSING: record-scan: clause 190's clause_text does not occur in ...-full-text.txt
- **GAP-793** P3 ×1 [CLOSED-INVALID] scripts/research/retrieval_log.py: HTTP 422 for https://api.unpaywall.org/v2/10.1044/2022_LSHSS-21-00181
- **GAP-926** P3 ×1 [CLOSED-FIXED] scripts/research/retrieval_log.py: --verify-authors reads only the online date and the main title of a Crossref record: REF-01186 (print issue of October 2014, subtitle in its own field) is reported as a mismatch of year and title, though t…

### db.py add-gap — 17 problems, 52 occurrences

- **GAP-473** P3 ×28 [CLOSED-FIXED] [recurred 10x after closing] scripts/db.py add-gap: add-gap: open gap GAP-228 already names exactly this subject (parameter_id=3). Amend or close that gap rather than filing it twice. Nothing was written.
- **GAP-924** P3 ×5 [CLOSED-FIXED] scripts/db.py add-gap: add-gap: open gap GAP-390 already names exactly this subject (language=EN). Amend or close that gap rather than filing it twice; if this is a different matter about the same subject, say so with --distinct-from GAP-39…
- **GAP-634** P3 ×2 [CLOSED-DUPLICATE] scripts/db.py add-gap: add-gap: open gap GAP-424 already names exactly this subject (jurisdiction=DEU, language=DE). Amend or close that gap rather than filing it twice. Nothing was written.
- **GAP-687** P3 ×2 [CLOSED-DUPLICATE] scripts/db.py add-gap: add-gap: open gap GAP-460 already names exactly this subject (parameter_id=5). Amend or close that gap rather than filing it twice; if this is a different matter about the same subject, say so with --distinct-from GAP…
- **GAP-837** P3 ×2 [CLOSED-FIXED] [recurred 1x after closing] scripts/db.py add-gap: add-gap: open gap GAP-826 already names exactly this subject (jurisdiction=NOR, language=NO). Amend or close that gap rather than filing it twice; if this is a different matter about the same subject, say so with --di…
- **GAP-983** P3 ×2 [CLOSED-FIXED] scripts/db.py add-gap: add-gap: open gap GAP-932 already names exactly this subject (jurisdiction=EU). Amend or close that gap rather than filing it twice; if this is a different matter about the same subject, say so with --distinct-from GA…
- **GAP-638** P3 ×1 [CLOSED-DUPLICATE] scripts/db.py add-gap: add-gap: open gap GAP-452 already names exactly this subject (identity_code=AUT, jurisdiction=DEU). Amend or close that gap rather than filing it twice. Nothing was written.
- **GAP-639** P3 ×1 [CLOSED-INVALID] scripts/db.py add-gap: argument --category: invalid choice: 'DATA' (choose from 'AUDT', 'CD', 'CI', 'CONF', 'CR', 'DEC', 'EC', 'EG', 'MX', 'RP', 'ST', 'SW')
- **GAP-652** P3 ×1 [CLOSED-DUPLICATE] scripts/db.py add-gap: REFUSING: add-gap: open gap GAP-424 already names exactly this subject (jurisdiction=DEU, language=DE). Amend or close that gap rather than filing it twice.
- **GAP-686** P3 ×1 [CLOSED-DUPLICATE] scripts/db.py add-gap: add-gap: open gap GAP-157 already names exactly this subject (identity_code=MOB). Amend or close that gap rather than filing it twice; if this is a different matter about the same subject, say so with --distinct-from …
- **GAP-757** P3 ×1 [CLOSED-DUPLICATE] scripts/db.py add-gap: add-gap: open gap GAP-424 already names exactly this subject (jurisdiction=DEU, language=DE). Amend or close that gap rather than filing it twice; if this is a different matter about the same subject, say so with --di…
- **GAP-788** P3 ×1 [CLOSED-INVALID] scripts/db.py add-gap: add-gap: open gap GAP-775 already names exactly this subject (jurisdiction=CAN, language=FR). Amend or close that gap rather than filing it twice; if this is a different matter about the same subject, say so with --di…
- **GAP-811** P3 ×1 [CLOSED-FIXED] scripts/db.py add-gap: add-gap: open gap GAP-391 already names exactly this subject (language=FR). Amend or close that gap rather than filing it twice; if this is a different matter about the same subject, say so with --distinct-from GAP-39…
- **GAP-822** P3 ×1 [CLOSED-INVALID] scripts/db.py add-gap: add-gap: open gap GAP-268 already names exactly this subject (parameter_id=3, identity_code=MOB). Amend or close that gap rather than filing it twice; if this is a different matter about the same subject, say so with …
- **GAP-906** P3 ×1 [CLOSED-FIXED] scripts/db.py add-gap: add-gap: open gap GAP-898 already names exactly this subject (jurisdiction=AUS, language=EN). Amend or close that gap rather than filing it twice; if this is a different matter about the same subject, say so with --di…
- **GAP-940** P3 ×1 [CLOSED-FIXED] scripts/db.py add-gap: add-gap: open gap GAP-416 already names exactly this subject (identity_code=BLIND). Amend or close that gap rather than filing it twice; if this is a different matter about the same subject, say so with --distinct-fro…
- **GAP-984** P3 ×1 [CLOSED-FIXED] scripts/db.py add-gap: add-gap: open gap GAP-975 already names exactly this subject (jurisdiction=EU, language=FR). Amend or close that gap rather than filing it twice; if this is a different matter about the same subject, say so with --dis…

### db.py add-term — 5 problems, 49 occurrences

- **GAP-479** P3 ×32 [CLOSED-INVALID] [recurred 30x after closing] scripts/db.py add-term: --canonical-en 'rise of a ramp flight' is not inside the observed phrase 'rise'. A name is a phrase an admitted source uses, in its own language (owner OR-17: the model may not coin names; ruling 2026-11-06, E1). Use…
- **GAP-577** P3 ×13 [CLOSED-INVALID] [recurred 11x after closing] scripts/db.py add-term: 'Character Height' is a near match of TERM-096 'visual character height'. Equivalence before minting: if it names one of these, adjudicate NAMES-EXISTING (a narrower or broader phrase is an alias: add-alias --alias-t…
- **GAP-480** P3 ×2 [CLOSED-INVALID] [recurred 1x after closing] scripts/db.py add-term: --canonical-en 'maximum rise' REFUSED: it carries a number, a comparator or a min/max word ('maximum'), so it states a determination in its own name. That is the defect the item layer was deleted for -- a container t…
- **GAP-691** P3 ×1 [CLOSED-INVALID] scripts/db.py add-term: add-term: 'length of a sloped path section between landings' / 'Zwischenpodesten' (de) is a form another concept holds, attested: TERM-092 (form 2543, SYNONYM). If it names that concept, adjudicate NAMES-EXISTING; if…
- **GAP-808** P3 ×1 [CLOSED-FIXED] scripts/db.py add-term: add-term: 'bedroom width' / 'dimensions' (fr) is a form another concept holds, attested: TERM-210 (form 2623, BROADER). If it names that concept, adjudicate NAMES-EXISTING; if it names a distinct concept (a conflatio…

### db.py record-translation — 5 problems, 46 occurrences

- **GAP-693** P3 ×35 [CLOSED-INVALID] [recurred 2x after closing] scripts/db.py record-translation: record-translation: this cell is already translated into EN as translation 781 (reviewed). A corrected translation is a new row that retires the old one: record-translation --supersedes 781. Nothing was wri…
- **GAP-685** P3 ×4 [CLOSED-INVALID] scripts/db.py record-translation: record-translation: the translation does not state the original's numbers. Dropped: ['2015']; added: none. Every number the original states as a numeral is stated in the translation, and every number the tr…
- **GAP-809** P3 ×3 [CLOSED-FIXED] scripts/db.py record-translation: record-translation: the translation does not state the original's numbers. Dropped: ['1', '30']; added: ['1.30']. Every number the original states as a numeral is stated in the translation, and every number…
- **GAP-815** P3 ×3 [CLOSED-FIXED] [recurred 2x after closing] [11 cells by hand] scripts/research/retrieval_log.py number_tokens: A length written the French way, 3m30 or 1 M 05, is read as two numbers, so the value 3.30 is refused by add-extraction and by record-translation
- **GAP-925** P3 ×1 [CLOSED-FIXED] [recurred 1x after closing] scripts/db.py record-translation: record-translation: this cell is already translated into EN as translation 2702 (translated). A corrected translation is a new row that retires the old one: record-translation --supersedes 2702. Nothing was…

### db.py amend-extraction — 14 problems, 39 occurrences

- **GAP-528** P3 ×20 [CLOSED-FIXED] [126 cells by hand] scripts/db.py amend-extraction: amend-extraction --field setting: extraction 214 already states setting 'short segments of landings, galleries or corridors, under 1.5 m long and giving no access to side doors'. Only an EMPTY setting is fill…
- **GAP-721** P3 ×3 [CLOSED-INVALID] scripts/db.py amend-extraction: the following arguments are required: --value
- **GAP-536** P3 ×2 [CLOSED-INVALID] [recurred 1x after closing] scripts/db.py amend-extraction: amend-extraction --field claimed_value: extraction 20 is a 'qualitative' claim, not a quantity: a reformat keeps a figure's numbers, and a changed qualitative value is a second row (D-0168). Nothing was writt…
- **GAP-688** P3 ×2 [CLOSED-INVALID] [recurred 1x after closing] scripts/db.py amend-extraction: amend-extraction --field claimed_value: extraction 797: 'x' does not state the same numbers, in the same order, as '3'. A reformat keeps the numbers (OR-3); a different figure is a second row and a contest (D…
- **GAP-690** P3 ×2 [CLOSED-FIXED] [19 cells by hand] scripts/db.py amend-extraction: amend-extraction: --value is required and must not be blank.
- **GAP-855** P3 ×2 [CLOSED-FIXED] [19 cells by hand] scripts/db.py amend-extraction: No verb corrects the place (section, page) that an extraction names, short of retiring the row and writing it again
- **GAP-731** P3 ×1 [CLOSED-FIXED] [13 cells by hand] scripts/db.py amend-extraction: Only ['claimed_unit', ..., 'value_as_written'] may be amended here (no measurement_paradigm)
- **GAP-744** P3 ×1 [CLOSED-FIXED] scripts/db.py amend-extraction: A figure read only in an abstract could be marked as read in full with no full reading recorded, which also made it publishable
- **GAP-857** P3 ×1 [CLOSED-FIXED] [3 cells by hand] scripts/db.py amend-extraction: root_classification_basis is set only when a figure is written, so the ground of a judgement on roots cannot be added to a stored row
- **GAP-928** P3 ×1 [CLOSED-DUPLICATE] [24 cells by hand] scripts/db.py amend-extraction: A setting or note already written cannot be corrected by a verb (GAP-528)
- **GAP-929** P3 ×1 [CLOSED-FIXED] [12 cells by hand] scripts/db.py amend-extraction: The locator cells (locator_scheme, loc_*) of a row already written cannot be filled by a verb; a source moved to the regulatory tiers then fails rule R3 of research_batch_dod.py
- **GAP-959** P3 ×1 [CLOSED-FIXED] scripts/db.py amend-extraction: amend-extraction: --value-as-written was given, but the quote states every claimed number as a numeral. The column holds the source's wording of a figure it does not write as a numeral; it is not for copying …
- **GAP-966** P3 ×1 [CLOSED-FIXED] [1 cells by hand] scripts/db.py amend-extraction: amend-extraction --field notes is refused, so a false sentence in the note of a figure cannot be corrected by a verb
- **GAP-986** P3 ×1 [CLOSED-FIXED] [recurred 1x after closing] scripts/db.py amend-extraction: amend-extraction: extraction_status='verified' requires a full-scope reading of REF-00997 that covers parameter 3 (OR-11a, owner 2026-10-29); no reading covers it. Derive the whole text (scripts/research/full…

### db.py log-search — 8 problems, 27 occurrences

- **GAP-478** P3 ×10 [CLOSED-FIXED] [recurred 1x after closing] scripts/db.py log-search: log-search: --results-found 0 needs --absence-class (R14: query malformed, index wrong, or genuinely absent; the values are the column's own CHECK: genuine_absence, query_shape_failure, wrong_index). If the request…
- **GAP-506** P3 ×5 [CLOSED-INVALID] [recurred 3x after closing] scripts/db.py correct-source: dbcore.connect: refusing to open the CANONICAL database read-write (data/guidebook.db). CLAUDE.md rule 3 -- migrations only. Copy it and point GUIDEBOOK_DB_PATH at the copy: cp data/guidebook.db $SCRATCH/guideb…
- **GAP-787** P3 ×4 [CLOSED-INVALID] [recurred 2x after closing] scripts/db.py log-search: --result-artefact retrieval-log/session_2026-12-24-research-run-4-can-fr/5778afa2103fb746.json: 'retrieval-log/session_2026-12-24-research-run-4-can-fr/5778afa2103fb746.json': carries no structured ref_id (a payloa…
- **GAP-607** P3 ×2 [CLOSED-INVALID] [recurred 1x after closing] scripts/db.py log-search: argument --harm-finding: invalid int value: 'RNIB 2021 reports that replacing detectable kerbs with tactile paving does not work (a few slabs in a level surface give no clear message and no side of the vehicles) an…
- **GAP-637** P3 ×2 [CLOSED-DUPLICATE] scripts/db.py log-search: --origin adversarial-pass with a --target-tier/--target-evidence-type/--target-scope flag. A lookup targets no tier -- that is what keeps it out of v_coverage_branch's Co-1 count.
- **GAP-791** P3 ×2 [CLOSED-INVALID] scripts/db.py log-search: --result-artefact retrieval-log/session_2026-12-24-research-run-4-can-fr/fa665c3355876e26.json: 'retrieval-log/session_2026-12-24-research-run-4-can-fr/fa665c3355876e26.json': chain root session_2026-12-24-research…
- **GAP-647** P3 ×1 [CLOSED-DUPLICATE] scripts/db.py log-search: REFUSING: log-search: --results-found 0 needs --absence-class (R14 ...)
- **GAP-742** P3 ×1 [CLOSED-INVALID] scripts/db.py log-search: --result-artefact retrieval-log/session_2026-12-24-repair-2-queue/d33ba808dd043444.json: the web search's saved list holds 0 result(s), and the row says 7 found.

### db.py add-alias — 10 problems, 26 occurrences

- **GAP-594** P3 ×7 [CLOSED-FIXED] [recurred 2x after closing] scripts/db.py add-alias: add-alias: TERM-011 holds 'Leuchtdichtekontrast' (de) with the legacy type TRANSLATION, which no route writes for a new row. Promoting it would attest a back-translation or a former name as a source's own phrase; th…
- **GAP-834** P3 ×7 [CLOSED-FIXED] [recurred 1x after closing] scripts/db.py add-alias: add-alias: TERM-008 holds 'støttehåndtak' (no) with the legacy type TRANSLATION, which no route writes for a new row. Promoting it would attest a back-translation or a former name as a source's own phrase; type it f…
- **GAP-835** P3 ×4 [CLOSED-FIXED] scripts/db.py add-alias: argument --alias-type: invalid choice: 'RELATED' (choose from 'BROADER', 'DEPRECATED', 'DOMAIN', 'NARROWER', 'SYNONYM', 'TRANSLATION')
- **GAP-781** P3 ×2 [CLOSED-INVALID] scripts/db.py add-alias: add-alias: TERM-048 holds 'kulkuväylä' (fi) with the legacy type TRANSLATION, which no route writes for a new row. Promoting it would attest a back-translation or a former name as a source's own phrase; type it firs…
- **GAP-651** P3 ×1 [CLOSED-DUPLICATE] scripts/db.py add-alias: REFUSING: add-alias: TERM-086 holds 'Leichte Sprache' (de) with the legacy type TRANSLATION, which no route writes for a new row.
- **GAP-683** P3 ×1 [CLOSED-DUPLICATE] scripts/db.py add-alias: add-alias: TERM-010 holds 'Bodenindikatoren' (de) with the legacy type TRANSLATION, which no route writes for a new row. Promoting it would attest a back-translation or a former name as a source's own phrase; type i…
- **GAP-782** P3 ×1 [CLOSED-INVALID] scripts/db.py add-alias: add-alias: TERM-061 holds 'hauteur libre' (fr) with the legacy type TRANSLATION, which no route writes for a new row. Promoting it would attest a back-translation or a former name as a source's own phrase; type it f…
- **GAP-889** P3 ×1 [CLOSED-FIXED] scripts/db.py add-alias: add-alias: TERM-399 already holds 'Assistive Listening System' (en) as SYNONYM, attested by observation 770: that occurrence is recorded (form 2953). The same occurrence is not written twice, and a held row is never…
- **GAP-904** P3 ×1 [CLOSED-FIXED] scripts/db.py add-alias: add-alias: TERM-008 holds 'barra de apoyo' (es) with the legacy type TRANSLATION, which no route writes for a new row. Promoting it would attest a back-translation or a former name as a source's own phrase; type it …
- **GAP-923** P3 ×1 [CLOSED-FIXED] scripts/db.py add-alias: add-alias: TERM-010 holds '점자블록' (ko) with the legacy type TRANSLATION, which no route writes for a new row. Promoting it would attest a back-translation or a former name as a source's own phrase; type it first (db.…

### db.py dispose-adversarial-finding — 5 problems, 22 occurrences

- **GAP-708** P3 ×18 [CLOSED-INVALID] scripts/db.py dispose-adversarial-finding: unrecognized arguments: --disposition-ref scripts/migrations/data_20261224003914_2026-12-23-research-run-2-topics-de.sql
- **GAP-709** P3 ×1 [CLOSED-DUPLICATE] scripts/db.py dispose-adversarial-finding: unrecognized arguments: --disposition-ref scripts/migrations/data_20261224003914_2026-12-23-research-run-2-topics-de.sql; three parts not taken up: ramp width stays under corridor width, as earlier…
- **GAP-710** P3 ×1 [CLOSED-DUPLICATE] scripts/db.py dispose-adversarial-finding: unrecognized arguments: --disposition-ref scripts/migrations/data_20261224003914_2026-12-23-research-run-2-topics-de.sql; two parts not taken up: lead 116 already quotes the name as the guide print…
- **GAP-785** P3 ×1 [CLOSED-INVALID] scripts/db.py dispose-adversarial-finding: finding 3: verdict is 'WITHHELD-FOR-OWNER', not SUSTAINED. Disposition resolves a confirmed defect; a finding withheld for the owner takes OWNER-RULED, once the owner has answered it. Nothing to di…
- **GAP-942** P3 ×1 [CLOSED-FIXED] scripts/db.py dispose-adversarial-finding: finding 768: disposition=REPAIRED requires --ref to be an existing file under scripts/migrations/ matching migrate_db.DATA_PATTERN; got 'scripts/migrations/data_x.sql'.

### db.py correct-cell — 6 problems, 20 occurrences

- **GAP-943** P3 ×15 [CLOSED-FIXED] scripts/db.py correct-cell: correct-cell extraction_lens_links 13427: ['basis'] is not correctable here; ['basis_reason'] are. Nothing was written.
- **GAP-682** P3 ×1 [CLOSED-DUPLICATE] [2 cells by hand] scripts/db.py correct-cell: correct-cell evidence_sources REF-01128: ['issue', 'journal_name'] is not correctable here; ['edition', 'isbn'] are. Nothing was written.
- **GAP-689** P3 ×1 [CLOSED-DUPLICATE] scripts/db.py correct-cell: argument --table: invalid choice: 'base_parameters' (choose from 'evidence_sources', 'gaps', 'search_executions', 'source_clauses', 'term_aliases')
- **GAP-722** P3 ×1 [CLOSED-INVALID] scripts/db.py correct-cell: correct-cell search_executions 408: ['zzz'] is not correctable here; ['slug', 'language', 'absence_class'] are. Nothing was written.
- **GAP-773** P3 ×1 [CLOSED-FIXED] scripts/db.py correct-cell: correct-cell files a search under a topic that was merged into another, which log-search refuses. Repaired on branch claude/qc-adjudication-code; close this row when that is merged.
- **GAP-944** P3 ×1 [CLOSED-FIXED] scripts/db.py correct-cell: correct-cell gaps GAP-932: ['description'] is not correctable here; ['falsification_condition', 'confidence_interval', 'shift_conditions', 'named_dissenter'] are. Nothing was written.

### db.py record-scan — 4 problems, 19 occurrences

- **GAP-629** P3 ×7 [CLOSED-INVALID] [recurred 4x after closing] scripts/db.py record-scan: record-scan: clause 2 names the same place as clause 1; one row per clause per reading. Nothing was written.
- **GAP-669** P3 ×7 [CLOSED-FIXED] [13 cells by hand] scripts/db.py: No verb amends the notes of a recorded reading
- **GAP-684** P3 ×4 [CLOSED-FIXED] [recurred 1x after closing] scripts/db.py record-scan: record-scan: clause 190's clause_text does not occur in session_2026-12-23-research-run-2-topics-de/df8c04fbf53ffc69-full-text.txt, the file this reading names. The inventory is backed by the retained text; copy t…
- **GAP-985** P3 ×1 [CLOSED-FIXED] scripts/db.py record-scan: the following arguments are required: --text-scope, --file-sha256, --method

### db.py retire-lens-link — 1 problems, 15 occurrences

- **GAP-591** P3 ×15 [CLOSED-INVALID] [recurred 12x after closing] scripts/db.py retire-lens-link: retire-lens-link: link 277 is extraction 266's last live link. Add the replacing link first with add-lens-link; a figure with no lens is a value about nobody (D-0182). Nothing was written.

### db.py add-source — 9 problems, 14 occurrences

- **GAP-543** P3 ×5 [CLOSED-INVALID] [recurred 2x after closing] scripts/db.py add-source: --scope 'national' is not admissible for --evidence-type 'code'; valid: ['intrinsic']
- **GAP-851** P3 ×2 [CLOSED-FIXED] scripts/db.py add-source: argument --grey-flag: expected one argument
- **GAP-628** P3 ×1 [CLOSED-FIXED] scripts/db.py add-source: REF-01119: Co-1 needs a credited co-producer on retrieved proof, and none of its author or contributor rows (author 'Hümpfer-Gerhards'; author 'Fuhrmann'; author 'Schwager'; author 'Kleres'; author 'Kunert'; author…
- **GAP-646** P3 ×1 [CLOSED-DUPLICATE] scripts/db.py add-source: REFUSING: ... none of its author or contributor rows occurs in the text logged for it (not read: 4fe69f2d19d4a600.pdf (PDF bytes; no text extraction logged))
- **GAP-807** P3 ×1 [CLOSED-FIXED] scripts/db.py add-source: this source is already admitted as REF-01060 ('Établir des normes relatives à l’acoustique de l’environnement bâti : Rapport de recherche final', 2023): the same title in the same year. One work is counted once (ow…
- **GAP-866** P3 ×1 [CLOSED-FIXED] scripts/db.py add-source: argument --source-type: invalid choice: 'position_paper' (choose from 'book', 'book_chapter', 'case_study', 'code', 'commentary', 'conference_paper', 'editorial', 'grey', 'guideline', 'internal', 'journal_article',…
- **GAP-886** P3 ×1 [CLOSED-DUPLICATE] scripts/db.py add-source: the following arguments are required: --year
- **GAP-920** P3 ×1 [CLOSED-FIXED] scripts/db.py add-source: unrecognized arguments: --notes A position statement (version 1.0, 13 February 2026) of the association of teachers of deaf children, a professional body and not an organisation of deaf people. Tier 2 as a professi…
- **GAP-921** P3 ×1 [CLOSED-FIXED] scripts/db.py add-source: unrecognized arguments: --notes Read in the accepted manuscript held by Lund University. Published online 23 September 2013, in the issue of 2014. Thirty people in one kitchen, three groups of ten; chosen on purpos…

### db.py link-source-slug — 8 problems, 13 occurrences

- **GAP-784** P3 ×3 [CLOSED-INVALID] [recurred 2x after closing] scripts/db.py correct-cell: slug 'hearing-impairment-built-environment' is MERGED into 'deaf-acoustic-built-environment'. Filing evidence into a folded topic hides it from every reader that scopes to the live set. File under 'deaf-acoustic-…
- **GAP-888** P3 ×3 [CLOSED-FIXED] [recurred 1x after closing] scripts/db.py link-source-slug: REF-00987 is already linked to 'visual-impairment-built-environment' AND already carries grounds. Refusing to overwrite a recorded judgement.
- **GAP-633** P3 ×2 [CLOSED-DUPLICATE] scripts/db.py link-source-slug: slug 'accessible-circulation-geometry' already mixes local_ref_id label schemes (['10', '11', '12', '13', '14', '15']); a derived label cannot be trusted to match. Pass --local-ref-id with the label you mean …
- **GAP-653** P3 ×1 [CLOSED-DUPLICATE] scripts/db.py link-source-slug: REFUSING: slug 'accessible-circulation-geometry' already mixes local_ref_id label schemes (['10', '11', '12', '13', '14', '15']); a derived label cannot be trusted to match.
- **GAP-733** P3 ×1 [CLOSED-DUPLICATE] [1 cells by hand] scripts/db.py link-source-slug: refuses to overwrite grounds already given
- **GAP-789** P3 ×1 [CLOSED-INVALID] scripts/db.py link-source-slug: local_ref_id 'FR-01' is already held on slug 'accessible-circulation-geometry' by REF-01030. A label names one source inside its slug. Choose an unused label. Nothing was written.
- **GAP-911** P3 ×1 [CLOSED-FIXED] [1 cells by hand] scripts/db.py link-source-slug: The reason for filing a source under a topic is written once: link-source-slug refuses a link that has one, and no other verb rewords it
- **GAP-949** P3 ×1 [CLOSED-FIXED] [2 cells by hand] scripts/db.py link-source-slug: link-source-slug refuses to overwrite the grounds of a topic link, and no verb corrects a wrong one

### db.py amend-source — 7 problems, 10 occurrences

- **GAP-622** P3 ×3 [CLOSED-DUPLICATE] scripts/db.py amend-source: REF-01092: 'pub_year_note' is not an amendable judgement field. Amendable: co1_provenance, co1_source_type, grey_reason, verification_note, notes, bpc_note, scope, source_type, verification_disposition, jurisdict…
- **GAP-610** P3 ×2 [CLOSED-INVALID] [recurred 1x after closing] scripts/db.py amend-source: REF-01051: --scope 'intrinsic' is not admissible for evidence_type 'standard_eb'; valid: ['international', 'national']. Nothing was written.
- **GAP-703** P3 ×1 [CLOSED-FIXED] [4 cells by hand] scripts/db.py amend-source: REFUSING: 'grey_flag' is not an amendable judgement field
- **GAP-772** P3 ×1 [CLOSED-FIXED] scripts/db.py amend-source: Retyping a source to grey leaves its grey_flag at 0 and its reason empty and says nothing. Repaired on branch claude/qc-adjudication-code; close this row when that is merged.
- **GAP-796** P3 ×1 [CLOSED-FIXED] scripts/db.py amend-source: REF-01140: grey_flag 1 needs its reason: amend --field grey_reason first. Nothing was written.
- **GAP-891** P3 ×1 [CLOSED-FIXED] scripts/db.py amend-source: the following arguments are required: --replacement
- **GAP-909** P3 ×1 [CLOSED-DUPLICATE] scripts/db.py amend-source: REF-01176: 'pub_year_note' is not an amendable judgement field. Amendable: co1_provenance, co1_source_type, grey_reason, verification_note, notes, bpc_note, scope, source_type, verification_disposition, jurisdict…

### db.py relate-extraction — 4 problems, 10 occurrences

- **GAP-981** P3 ×4 [CLOSED-FIXED] scripts/db.py relate-extraction: relate-extraction: this exact edge already exists (relation_id 56). One edge is one fact; writing it twice is a duplicate, not a second fact.
- **GAP-854** P3 ×3 [CLOSED-FIXED] scripts/db.py relate-extraction: the following arguments are required: --from
- **GAP-819** P3 ×2 [CLOSED-FIXED] [11 cells by hand] scripts/db.py relate-extraction: No verb corrects the kind of the thing an edge points at
- **GAP-843** P3 ×1 [CLOSED-FIXED] [9 cells by hand] scripts/db.py relate-extraction: No verb corrects the label of an edge; --repoint only replaces it by a row

### assess/assess_cell.py assess_cell — 4 problems, 7 occurrences

- **GAP-505** P3 ×3 [CLOSED-INVALID] [recurred 1x after closing] scripts/assess/assess_cell.py assess_cell: parameter 3 (MOB): the cell is refused, naming every open question that blocks it. OD-99 (referred to the owner, Question 1) and OD-100: REF-00994 states the shown value and is not VERIFIED; whethe…
- **GAP-748** P3 ×2 [CLOSED-INVALID] scripts/assess/assess_cell.py assess_cell: parameter 66 (d450): the cell is refused, naming every open question that blocks it. OD-92 (referred to the owner): several sources state the shown value and their markers differ (REF-01126: ◐, REF…
- **GAP-749** P3 ×1 [CLOSED-INVALID] scripts/assess/assess_cell.py assess_cell: parameter 66 (MOB): the cell is refused, naming every open question that blocks it. OD-92 (referred to the owner): several sources state the shown value and their markers differ (REF-01126: ◐, REF-…
- **GAP-750** P3 ×1 [CLOSED-INVALID] scripts/assess/assess_cell.py assess_cell: parameter 66 (A-REACH): the cell is refused, naming every open question that blocks it. OD-92 (referred to the owner): several sources state the shown value and their markers differ (REF-01126: ◐, …

### db.py observe-term — 2 problems, 5 occurrences

- **GAP-564** P3 ×3 [CLOSED-INVALID] [recurred 2x after closing] scripts/db.py observe-term: observe-term REF-01054: --context-quote does not occur in any persisted retrieval artefact (EXAMINED: 760 persisted artefact(s) under retrieval-log/*/ (2 retrieved for REF-01054) -- 126 NOT SEARCHED, bytes undeco…
- **GAP-856** P3 ×2 [CLOSED-FIXED] [2 cells by hand] scripts/db.py observe-term: No verb corrects the place at which a phrase was observed

### db.py add-locator — 1 problems, 5 occurrences

- **GAP-587** P3 ×5 [CLOSED-INVALID] [recurred 2x after closing] scripts/db.py add-locator: DOI '10.1177/193758671100400207' is already held as REF-00128 in source_locators. R9: cross-file the existing ref_id, never duplicate it -- `db.py link-source-slug --ref-id <held> --slug <slug> --rationale <why>`;…

### db.py add-conflict — 3 problems, 4 occurrences

- **GAP-741** P3 ×2 [CLOSED-INVALID] scripts/db.py add-conflict: add-conflict --identity-b: identity_code 'DBL' is not a live identity_code in `base_taxonomy_identity`. The registry is the vocabulary (CLAUDE.md §4); it is not extended from the CLI. List the codes: SELECT * FRO…
- **GAP-707** P3 ×1 [CLOSED-INVALID] [1 cells by hand] scripts/db.py add-conflict: (silent) no verb corrects or retires a conflict's evidence text, which cites extraction ids
- **GAP-786** P3 ×1 [CLOSED-DUPLICATE] scripts/db.py add-conflict: CONF-0004 already records the conflict between these two groups on parameter 4. Update it (db.py update-conflict); one conflict per parameter and pair. Nothing was written.

### db.py add-connection — 3 problems, 4 occurrences

- **GAP-720** P3 ×2 [CLOSED-INVALID] scripts/db.py add-connection: add-connection --filed-in: connections.filed_in='source_value_extractions' has no matching row in slugs.slug. A reference must point at something this project actually holds. Nothing was written.
- **GAP-740** P3 ×1 [CLOSED-INVALID] scripts/db.py add-connection: CROSS-PARAMETER needs at least two --parameter target(s); 0 given. A CROSS-PARAMETER connection that names fewer joins nothing of that kind. Nothing was written.
- **GAP-790** P3 ×1 [CLOSED-INVALID] scripts/db.py add-connection: argument --confidence: invalid choice: 'LOW' (choose from 'HIGH', 'MODERATE')

### db.py — 4 problems, 4 occurrences

- **GAP-751** P3 ×1 [CLOSED-FIXED] scripts/db.py: dispose-adversarial-finding refuses a WITHHELD-FOR-OWNER finding, so one the owner has answered cannot be closed || CORRECTED 2026-12-24: Repaired on branch claude/qc-adjudication-code (a finding withheld for the owner takes …
- **GAP-761** P3 ×1 [CLOSED-FIXED] [4 cells by hand] scripts/db.py: No verb corrects the reason of a disability link (extraction_lens_links.basis_reason) short of retiring the link
- **GAP-825** P3 ×1 [CLOSED-FIXED] scripts/db.py: No verb amends source_value_extractions.root_population_note, so extractions 447 and 448 still say their source is 'filed T3 grey' after the owner put REF-01025 and REF-01029 at tier 2
- **GAP-892** P3 ×1 [CLOSED-FIXED] [2 cells by hand] scripts/db.py: add-source: --year is required; a source that carries no year of publication cannot be admitted without inventing one

### db.py resolve-candidate — 2 problems, 4 occurrences

- **GAP-841** P3 ×3 [CLOSED-FIXED] [33 cells by hand] scripts/db.py resolve-candidate: No verb corrects a note or a locator status of a staged candidate: resolve-candidate appends a re-description for a candidate that has been read
- **GAP-762** P3 ×1 [CLOSED-DUPLICATE] [5 cells by hand] scripts/db.py resolve-candidate: No verb sets the harm mark of a staged candidate after it is written

### db.py review-translation — 3 problems, 4 occurrences

- **GAP-908** P3 ×2 [CLOSED-FIXED] [recurred 1x after closing] scripts/db.py review-translation: review-translation: translation 2167 is reviewed; only a translated, current translation is reviewed. Nothing was written.
- **GAP-792** P3 ×1 [CLOSED-INVALID] scripts/db.py review-translation: review-translation: extraction 1083 was retired at 2026-12-24 07:39 (Its setting limited the finding to shared areas; the French speaks of the place of residence and the neighbourhood, and names shared area…
- **GAP-945** P3 ×1 [CLOSED-FIXED] scripts/db.py review-translation: review-translation: extraction 4074 was retired at 2026-12-24 22:45 (Second reading of the repairs (review_part_8_out.json): the value was cut before the words that give the measure its sense: the marks con…

### db.py amend-extraction --field echo_of — 1 problems, 4 occurrences

- **GAP-820** P3 ×4 [CLOSED-FIXED] [58 cells by hand] scripts/db.py amend-extraction --field echo_of: echo_of is set only when a figure is written, so a restated author left out then cannot be named

### db.py set-research-priority — 1 problems, 3 occurrences

- **GAP-626** P3 ×3 [CLOSED-FIXED] scripts/db.py set-research-priority: set-research-priority: the ledger entry 'Owner answer 2026-12-15 (third) — the priority groups are the P1, P2 and P3 lists, with UN and ISO (OD-160)' does not name the jurisdiction code 'USA' as a whole …

### db.py link-admission — 1 problems, 3 occurrences

- **GAP-636** P3 ×3 [CLOSED-INVALID] scripts/db.py link-admission: the following arguments are required: --reason

### db.py amend-population-match — 2 problems, 3 occurrences

- **GAP-798** P3 ×2 [CLOSED-FIXED] [2 cells by hand] scripts/db.py amend-population-match: amend-population-match appends to the note and cannot change a wrong sentence in it
- **GAP-816** P3 ×1 [CLOSED-FIXED] [2 cells by hand] scripts/db.py amend-population-match: No verb corrects the sample size of a population match

### db.py record-adversarial-pass — 2 problems, 3 occurrences

- **GAP-812** P3 ×2 [CLOSED-FIXED] [recurred 1x after closing] scripts/db.py record-adversarial-pass: reviewer_transcript '' does not resolve under transcripts/. Give a path of a tracked file relative to the repository root (git ls-files transcripts/).
- **GAP-958** P3 ×1 [CLOSED-FIXED] scripts/db.py record-adversarial-pass: argument --reviewer-transcript: expected one argument

### db.py amend-extraction --field root_ref_id — 1 problems, 3 occurrences

- **GAP-840** P3 ×3 [CLOSED-FIXED] [6 cells by hand] scripts/db.py amend-extraction --field root_ref_id: amend-extraction refuses an empty value, so a row whose root proves to be a document that is not held keeps the wrong root

### research/full_text.py full_text — 2 problems, 3 occurrences

- **GAP-922** P3 ×2 [CLOSED-FIXED] scripts/research/full_text.py full_text: REF-01180 is not an admitted source.
- **GAP-850** P3 ×1 [CLOSED-FIXED] scripts/research/full_text.py full_text: AMBIGUOUS: REF-01106 holds several derivable files; name one with --artefact: 0558168b2a96c6cc.html (ref_id, session_2026-12-16-research-run-3-lrv-contrast) 13fbbe27da47b4df.html (ref_id, session_202…

### .claude/hooks/record-command.py — 1 problems, 2 occurrences

- **GAP-654** P3 ×2 [CLOSED-FIXED] .claude/hooks/record-command.py: FAIL: 2 logged search(es) with no ledger line carrying the query literally

### db.py add-extraction --verbatim-exempt — 2 problems, 2 occurrences

- **GAP-706** P3 ×1 [CLOSED-FIXED] scripts/db.py add-extraction --verbatim-exempt: (silent) the marker written to notes names other page renders of the source than the page the row is read from
- **GAP-871** P3 ×1 [CLOSED-FIXED] [28 cells by hand] scripts/db.py add-extraction --verbatim-exempt: The note of a figure read in a drawing lists the first three page renders held for the source, not the one the drawing stands on, so the pointer does not lead to what was read

### research/page_image.py page_image — 2 problems, 2 occurrences

- **GAP-717** P3 ×1 [CLOSED-DUPLICATE] scripts/research/page_image.py page_image: no such artefact: retrieval-log/session_2026-12-24-research-run-3-parameter/session_2026-12-24-research-run-3-parameter/b00b847dba17bba0.pdf
- **GAP-833** P3 ×1 [CLOSED-FIXED] scripts/research/page_image.py page_image: BrokenPipeError: [Errno 32] Broken pipe

### audit/search_log_completeness.py — 2 problems, 2 occurrences

- **GAP-727** P3 ×1 [CLOSED-INVALID] scripts/audit/search_log_completeness.py: unwitnessed: no ledger line carries this query literally
- **GAP-869** P3 ×1 [CLOSED-FIXED] scripts/audit/search_log_completeness.py: Ten searches read as unplanned: each was planned before it was fired, with its query and prior on the ledger, but through a shell function named P, so the line lacks the words log-search

### db.py set-parameter-direction — 2 problems, 2 occurrences

- **GAP-730** P3 ×1 [CLOSED-DUPLICATE] [13 cells by hand] scripts/db.py set-parameter-direction: no verb clears a direction or corrects its rationale: 'already carries direction ... overwriting it silently re-points'
- **GAP-948** P3 ×1 [CLOSED-FIXED] [1 cells by hand] scripts/db.py set-parameter-direction: set-parameter-direction refuses a parameter that has a direction, so a rationale whose wording is wrong cannot be corrected while the direction stays

### db.py correct-source — 2 problems, 2 occurrences

- **GAP-732** P3 ×1 [CLOSED-DUPLICATE] [1 cells by hand] scripts/db.py correct-source: correct-source takes pub_title only from a JSON payload; amend-source refuses a bibliographic field
- **GAP-960** P3 ×1 [CLOSED-DUPLICATE] scripts/db.py correct-source: REF-01195: no DOI, so no payload can be keyed to it. Corrections to a DOI-less source have no byte-level authority and are refused here. Its edition or ISBN is corrected from the text logged for it: db.py corre…

### tests/test_run_pipeline_refusals.py — 2 problems, 2 occurrences

- **GAP-739** P3 ×1 [CLOSED-FIXED] scripts/tests/test_run_pipeline_refusals.py: X01 FAIL: exemption refused when a derived text / HTML body is held for the source
- **GAP-896** P3 ×1 [CLOSED-FIXED] scripts/tests/test_run_pipeline_refusals.py: T067-02, T067-04 and T067-05 fail wrongly when a source's figures under a parameter are all retired: the fixture's list of parameters the source holds counts retired extractions, and v_coverage_p…

### db.py next-run — 2 problems, 2 occurrences

- **GAP-768** P3 ×1 [CLOSED-FIXED] scripts/db.py next-run: Once a country's standards search is logged, any later topic or parameter search that names the country clears the searches it still owes (disabled people's organisations, occupational therapy bodies), so the country…
- **GAP-774** P3 ×1 [CLOSED-FIXED] scripts/db.py next-run: Unread leads staged with no topic are listed nowhere by next-run, so no coverage run sees them (26 on 2026-12-24). Repaired on branch claude/qc-adjudication-code; close this row when that is merged.

### research/emit_batch_sql.py emit_batch_sql — 1 problems, 2 occurrences

- **GAP-823** P3 ×2 [CLOSED-INVALID] [recurred 1x after closing] scripts/research/emit_batch_sql.py emit_batch_sql: ERROR: no delta — the scratch is identical to the canonical DB across all 55 writable tables. Nothing to emit. If you believe you wrote rows, check they went to a table a writer can reach: …

### db.py set-parameter-kind — 1 problems, 2 occurrences

- **GAP-890** P3 ×2 [CLOSED-DUPLICATE] scripts/db.py set-parameter-kind: set-parameter-kind: parameter 107 TERM-374 ('signal-to-noise ratio') already has the kind 'sound_level', warranted by https://www.ada.gov/law-and-regs/design-standards/2010-stds/ (page None, clause '706.5')…

### db.py log-mining — 2 problems, 2 occurrences

- **GAP-894** P3 ×1 [CLOSED-FIXED] [1 cells by hand] scripts/db.py log-mining: No verb corrects the notes of a mined reference list; log-mining only adds another entry
- **GAP-965** P3 ×1 [CLOSED-FIXED] [1 cells by hand] scripts/db.py log-mining: no verb corrects the note of a citation mining once written

### migrate_db.py migrate_db — 2 problems, 2 occurrences

- **GAP-907** P3 ×1 [CLOSED-FIXED] scripts/migrate_db.py migrate_db: OperationalError: unable to open database file
- **GAP-941** P3 ×1 [CLOSED-DUPLICATE] scripts/migrate_db.py migrate_db: IntegrityError: UNIQUE constraint failed: evidence_sources.ref_id

### db.py amend-source, correct-source — 1 problems, 2 occurrences

- **GAP-912** P3 ×2 [CLOSED-FIXED] [3 cells by hand] scripts/db.py amend-source, correct-source: No verb writes evidence_sources.pub_year_note, so what a year stands for (a scan, an online date, an edition) can be said only in the general notes

### db.py merge-parameter — 1 problems, 1 occurrences

- **GAP-627** P3 ×1 [CLOSED-FIXED] scripts/db.py merge-parameter: re-pointing source_value_extractions.parameter_id collided with a row the survivor already holds (a retired figure is history and is not changed)

### db.py annotate-parameter — 1 problems, 1 occurrences

- **GAP-641** P3 ×1 [CLOSED-INVALID] scripts/db.py annotate-parameter: the following arguments are required: --note

### set-parameter-direction — 1 problems, 1 occurrences

- **GAP-657** P3 ×1 [CLOSED-DUPLICATE] set-parameter-direction: REFUSING: parameter 9 ('door width') already carries direction 'higher_is_better'

### amend-search — 1 problems, 1 occurrences

- **GAP-658** P3 ×1 [CLOSED-FIXED] [4 cells by hand] amend-search: absence_class is write-once, slug and language have no flag; exec 379's class, exec 372's slug and the language of 379 and 380 cannot be corrected by a verb

### add-alias — 1 problems, 1 occurrences

- **GAP-659** P3 ×1 [CLOSED-FIXED] [41 cells by hand] add-alias: No db.py verb retypes a held term_aliases row; add-alias refuses a form the term already holds

### record-scan — 1 problems, 1 occurrences

- **GAP-660** P3 ×1 [CLOSED-FIXED] [57 cells by hand] record-scan: No db.py verb corrects a label of a recorded source_clauses row

### test_assess_cell_pilot.py — 1 problems, 1 occurrences

- **GAP-661** P3 ×1 [CLOSED-FIXED] test_assess_cell_pilot.py: assess_cell.Refusal: no figure of parameter None is stated in this lens (identity_code=AUT): the cell has no row.

### fix_stop_hook_loop.sh — 1 problems, 1 occurrences

- **GAP-702** P3 ×1 [CLOSED-DUPLICATE] scripts/fix_stop_hook_loop.sh: Not run: the task brief says auto mode denies it

### db.py retire-extraction — 1 problems, 1 occurrences

- **GAP-719** P3 ×1 [CLOSED-INVALID] scripts/db.py retire-extraction: retire-extraction: extraction 504 is already retired (since 2026-12-23 06:05: corrected: the setting said longer than 10 m; the German says from 10 m on (ab 10 m Länge). Refiled with the setting corrected); …

### audit/research_batch_dod.py — 1 problems, 1 occurrences

- **GAP-726** P3 ×1 [CLOSED-INVALID] scripts/audit/research_batch_dod.py: R1: admissions precede a required stratum's first search

### db.py worklist — 1 problems, 1 occurrences

- **GAP-729** P3 ×1 [CLOSED-FIXED] scripts/db.py worklist: a WebSearch leaves no list that can be saved, so it never counts towards a unit's stopping rule

### research/emit_batch_sql.py — 1 problems, 1 occurrences

- **GAP-737** P3 ×1 [CLOSED-DUPLICATE] scripts/research/emit_batch_sql.py: sqlite3.IntegrityError: UNIQUE constraint failed: index 'ux_term_aliases_occurrence'

### tests/test_assess_cell_pilot.py — 1 problems, 1 occurrences

- **GAP-738** P3 ×1 [CLOSED-FIXED] scripts/tests/test_assess_cell_pilot.py: T019-13 (AT-50) FAIL: [(66, 'MOB', 'refusal does not name OD-92, OD-99 and OD-100')]

### db.py close-gap — 1 problems, 1 occurrences

- **GAP-743** P3 ×1 [CLOSED-INVALID] scripts/db.py close-gap: close-gap GAP-729: --resolution-ref 26a7bc57ee0e73bbb5d2907ba6b7590072d2d050 is not a commit in this repository (git cat-file -e 26a7bc57ee0e73bbb5d2907ba6b7590072d2d050^{commit}). Nothing was written.

### db.py amend-extraction, observe-term — 1 problems, 1 occurrences

- **GAP-758** P3 ×1 [CLOSED-DUPLICATE] [16 cells by hand] scripts/db.py amend-extraction, observe-term: No verb corrects the page of a stored figure (source_section) or of an observed phrase (observed_terms.locator)

### db.py load-issues — 1 problems, 1 occurrences

- **GAP-769** P3 ×1 [CLOSED-FIXED] scripts/db.py load-issues: Two different problems whose messages are short ('HTTP 403' of one site, 'HTTP 500' of another tool) are filed as one, and hand fixes land under the wrong one. Repaired on branch claude/qc-adjudication-code; close…

### db.py issues — 1 problems, 1 occurrences

- **GAP-770** P3 ×1 [CLOSED-FIXED] scripts/db.py issues: issues --open leaves out a problem that was closed as fixed and has occurred again since, so a run meets it as new. Repaired on branch claude/qc-adjudication-code; close this row when that is merged.

### db.py amend-term — 1 problems, 1 occurrences

- **GAP-813** P3 ×1 [CLOSED-FIXED] scripts/db.py amend-term: the following arguments are required: --field, --replacement

### db.py amend-extraction --field setting — 1 problems, 1 occurrences

- **GAP-817** P3 ×1 [CLOSED-FIXED] [7 cells by hand] scripts/db.py amend-extraction --field setting: amend-extraction fills an empty setting and refuses to replace a wrong one (as GAP-528)

### db.py close-adversarial-pass — 1 problems, 1 occurrences

- **GAP-824** P3 ×1 [CLOSED-INVALID] scripts/db.py close-adversarial-pass: finding 605: verdict=SURVIVED names artefact 'scripts/migrations/data_20261224100009_2026-12-24-od-176-organisations.sql', and no candidate resolves to an existing file under the repo. Tried: ['scripts/…

### work/l.py (helper of the run) — 1 problems, 1 occurrences

- **GAP-838** P3 ×1 [CLOSED-FIXED] work/l.py (helper of the run): One web search was logged only after the four that followed it; the plan stood on the ledger before it was fired, so no rule was broken

### db.py reattribute-candidate — 1 problems, 1 occurrences

- **GAP-839** P3 ×1 [CLOSED-FIXED] scripts/db.py reattribute-candidate: candidate 505: surfaced_in is already 'retrieval-log/session_2026-12-24-research-run-norway/bcdff4b15df13a4a.json'. Changing a value already set is a reattribution and needs a new exec.

### db.py amend-extraction --field measurement_paradigm — 1 problems, 1 occurrences

- **GAP-873** P3 ×1 [CLOSED-FIXED] [2 cells by hand] scripts/db.py amend-extraction --field measurement_paradigm: How a figure was got is set only when it is written

### db.py update-connection — 1 problems, 1 occurrences

- **GAP-874** P3 ×1 [CLOSED-FIXED] [1 cells by hand] scripts/db.py update-connection: update-connection changes the status only; the description of a connection cannot be corrected

### db.py amend-extraction --field loc_section — 1 problems, 1 occurrences

- **GAP-893** P3 ×1 [CLOSED-FIXED] [12 cells by hand] scripts/db.py amend-extraction --field loc_section: source_section can be corrected, but not the typed heading beside it (loc_section), so the two would disagree

### governance/check-registry.yaml — 1 problems, 1 occurrences

- **GAP-915** P3 ×1 [CLOSED-FIXED] governance/check-registry.yaml: The entry of extraction_follow_up_audit says that its table is empty (no_floor: vocabulary-owed); it holds two rows since 2026-12-24, so the check is reported as failing. It needs min_items: 1

### db.py add-parameter — 1 problems, 1 occurrences

- **GAP-938** P3 ×1 [CLOSED-DUPLICATE] scripts/db.py add-parameter: TERM-484 ('time a message stays on a display'): --quantity-kind-quote 'Bahnhofsnamen oder kurze Mitteilungen in einzelnen Wörtern müssen mindestens zwei Sekunden lang sichtbar sein.' holds no digit; a passage st…

### audit/alias_provenance_audit.py — 1 problems, 1 occurrences

- **GAP-950** P3 ×1 [CLOSED-DUPLICATE] [4 cells by hand] scripts/audit/alias_provenance_audit.py: 1 alias(es) whose observation's latest adjudication no longer names their term: TERM-108 coat hooks observation 1073 latest names TERM-514; no verb retires one yet (GAP-734)

### db.py rename-term — 1 problems, 1 occurrences

- **GAP-961** P3 ×1 [CLOSED-FIXED] scripts/db.py rename-term: rename-term: TERM-286 holds no form 'Horizontal grab bar height' (EN). A label pick rests on a form the base holds (OD-71, 2026-11-18: the base grounds itself): record the phrase first (db.py add-alias --observati…

### db.py amend-gap — 1 problems, 1 occurrences

- **GAP-967** P3 ×1 [CLOSED-FIXED] [1 cells by hand] scripts/db.py amend-gap: amend-gap only appends to the text of a gap; a wrong sentence stays in it

### scratchpad loaders, db.py add-extraction — 1 problems, 1 occurrences

- **GAP-969** P3 ×1 [CLOSED-FIXED] scratchpad loaders, scripts/db.py add-extraction: Figures were marked verified as they were written, by a loading script each run copied from the last (adversarial findings 697 and 716); what the adjudicators of runs 4 to 9 wrote, and 32 ro…

### audit/metadata_integrity_audit.py — 1 problems, 1 occurrences

- **GAP-970** P3 ×1 [CLOSED-FIXED] scripts/audit/metadata_integrity_audit.py: metadata_integrity_audit fails for every source whose field was corrected: it read CORRECTED as an open flag || CORRECTED 2026-12-25: The audit is deleted in commit bb79b11: CORRECTED is the only s…

### audit/research_protocol_audit.py — 1 problems, 1 occurrences

- **GAP-971** P3 ×1 [CLOSED-FIXED] scripts/audit/research_protocol_audit.py: research_protocol_audit asked GAP-084 for research fields because its text names a file under scripts/research || CORRECTED 2026-12-25: Commit bb79b11 also reads a gap that a logged search was run t…

## 4. Hand-fixed cells, by table and column

| table.column | cells | problems | one reason given |
|---|---|---|---|
| source_value_extractions.setting | 155 | GAP-528, GAP-817, GAP-928 | Critic, pass 35, finding 751: the result of the rollator users has a row of its own now. |
| extraction_lens_links.connection_ref_id | 62 | GAP-705 | Critic, pass 23: REF-01126 holds no survey question that ties this group to this feature, so it establishes no connection; the link stands on its stated context… |
| source_value_extractions.echo_of | 58 | GAP-820 | Critic, pass 31, finding 655: the dependence on staff is the federation's reading of the maker's drawings, not a finding of the maker's study. Solution: no repe… |
| term_aliases.alias_type | 43 | GAP-659, GAP-734, GAP-797 | The phrase stands in section 6.2 of REF-01139, on signs read by sight (finding 537; judged again in the same pass). Solution: the form belongs to visual charact… |
| source_clauses.loc_section | 39 | GAP-660 | Page image of PDF page 74: the clause is pp. 146-147 and continues chapter 9 from the foot of p. 145. The text layer puts the right-hand page first or gives no … |
| search_candidates.notes | 34 | GAP-818, GAP-841 | Critic, pass 31, finding 661: the words were compared with the search tool's written answers in transcripts/harness_ae7b45f3/main.jsonl and agree. Solution: the… |
| source_value_extractions.notes | 31 | GAP-871, GAP-928, GAP-966 | The report does not say that nobody of small stature was tested. |
| extraction_lens_links.basis_reason | 30 | GAP-761, GAP-842 | Critic, pass 29, finding 619: the reason given was the members' experience, on which the regulation does not rest. Solution: the reason is the regulation's own … |
| source_value_extractions.source_section | 27 | GAP-758, GAP-855 | Critic, pass 31, finding 655: the sentence stands in section 2.4 (p. 8) and in annex 2 (p. 15), and the script took the first page. Solution: the page of the an… |
| source_value_extractions.root_ref_id | 25 | GAP-690, GAP-840 | Critic, pass 31, finding 655: the paragraph opens with the housing standard, its neighbours (2235 to 2237) are filed as the standard's, and nothing says that th… |
| source_value_extractions.claimed_value | 19 | GAP-759, GAP-815 | The quote writes 1m10, which is 1.10 m; the reader of numbers takes it for two numbers and refuses the value. Solution: the value in decimal metres, its words i… |
| source_value_extractions.loc_section | 16 | GAP-893, GAP-929 | The place already stood in source_section; a source of tiers 4 to 6 needs it in its own cells (rule R3), and no verb fills them afterwards. |
| source_value_extractions.measurement_paradigm | 15 | GAP-731, GAP-873 | Critic, pass 31, finding 655: seen at the crossings by the local groups. Solution: as on the other results of the survey |
| base_parameters.direction_rationale | 13 | GAP-640, GAP-730, GAP-948 | Critic, pass 36, point 2 of the report: the direction holds on other words of the Code than those cited; the old text gave the run's conclusion as the Code's. T… |
| source_scans.notes | 11 | GAP-669 | Critic, pass 31, finding 653: five of the pages had been read on renders that were not kept. Solution: they were made again, looked at, and all are listed |
| extraction_relations.to_kind | 11 | GAP-819 | Quality control: the shower is one participant's, and the sentence names no standard. Solution: the edge says so |
| search_candidates.harm_finding | 10 | GAP-087, GAP-762 | Finding 513 named this candidate: it reports a ramp that was found far too steep or that the town's own disability commissioner could not manage |
| source_clauses.loc_paragraph | 10 | GAP-660 | Page image of PDF page 12: the clause is the text of p. 23 and continues chapter 4 from the foot of p. 22. The text layer puts the right-hand page first or give… |
| observed_terms.locator | 10 | GAP-758, GAP-856 | Critic, pass 31, finding 655: the page of section 2.4 stood beside the name of the annex. Solution: the page of the annex |
| extraction_relations.to_label | 9 | GAP-843 | Quality control: the label was in our words and stood as the source's. Solution: the source's own words |
| source_clauses.loc_subsection | 8 | GAP-660 | Page image of PDF page 51: the clause is the text of p. 101 and follows the teachers' proposals that end p. 100. The text layer puts the right-hand page first o… |
| base_parameters.direction_ref_id | 6 | GAP-640, GAP-730 | Critic, pass 24, on run 2's repair: the rationale says 'Inference, not a statement of the source', and a direction is set only from a source that states it; no … |
| term_aliases.notes | 6 | GAP-734, GAP-763, GAP-950 | The observation was judged again and names coat hooks (TERM-514), which holds the form too. Solution: the older form on reach height keeps its place without the… |
| base_parameters.accessibility_direction | 5 | GAP-640, GAP-730 | Critic, pass 24, on run 2's repair: the rationale says 'Inference, not a statement of the source', and a direction is set only from a source that states it; no … |
| term_aliases.term_id | 5 | GAP-734, GAP-797 | The phrase stands in section 6.2 of REF-01139, on signs read by sight (finding 537; judged again in the same pass). Solution: the form belongs to visual charact… |
| source_slug_links.relevance_note | 4 | GAP-733, GAP-911, GAP-949 | Second reading of the repairs (review_part_8_out.json): the paper names one kitchen appliance only. |
| term_aliases.observation_id | 4 | GAP-734, GAP-950 | The observation was judged again and names coat hooks (TERM-514), which holds the form too. Solution: the older form on reach height keeps its place without the… |
| source_value_extractions.locator_scheme | 4 | GAP-929 | The place already stood in source_section; a source of tiers 4 to 6 needs it in its own cells (rule R3), and no verb fills them afterwards. |
| source_value_extractions.loc_clause | 4 | GAP-929 | The place already stood in source_section; a source of tiers 4 to 6 needs it in its own cells (rule R3), and no verb fills them afterwards. |
| gap_handfixes.occurrence_id | 3 | GAP-764 | Moved to GAP-734: the fix took back an attestation; the occurrence it named belongs to GAP-659 |
| gap_handfixes.gap_id | 3 | GAP-764 | The fix took back an attestation (GAP-734); GAP-659 is about the type of a form and is closed as fixed, so the want looked solved |
| source_value_extractions.root_classification_basis | 3 | GAP-857 | Critic, pass 30, finding 649: the cell that names the repeated work held its figure, where that is quoted and a doubt besides. Solution: the ground of the judge… |
| base_parameters.quantity_kind_source_clause | 3 | GAP-895 | Critic, pass 34, finding 728: the quoted measures are the lettering of Figure 6.2c, not words of clause 6.2(2)(a). Solution: the figure named |
| evidence_sources.pub_year_note | 3 | GAP-912 | Critic, pass 34, finding 724: the year does not match the title. Solution: said beside the year |
| parameter_declinations.reason | 3 | GAP-988 | Quality control, critic's pass 39, point 1: the reason said that there is no figure, or no quantity; a source read in this run states one. |
| evidence_sources.edition | 2 | GAP-496 | Imprint of the logged PDF: '3. Auflage 2018'. The year is held in pub_year, so the cell takes the edition alone. |
| base_parameters.quantity_kind_source_page | 2 | GAP-640, GAP-895 | Critic, pass 33, finding 698: the kind (sound level) is right, but it was warranted by the ADA's clause on equipment noise, which this parameter does not hold. … |
| search_executions.language | 2 | GAP-658 | The query is written in English; the column holds the language of the query. log-search checks the language alone and not its pair with the jurisdiction, and EN… |
| evidence_sources.grey_flag | 2 | GAP-703 | Critic, pass 23: the earlier hand fix was wrong; the article is grey again |
| evidence_sources.grey_reason | 2 | GAP-703 | Critic, pass 23: the earlier hand fix was wrong; the reason is back, with the token by which gate rule R5 accepts it |
| evidence_sources.pub_title | 2 | GAP-732, GAP-964 | Critic, pass 37, point 9 of the report: the cover prints this as the title; 'Taub und trotzdem hören' is the association's motto, a sign in the corner of every … |
| term_aliases.attestation | 2 | GAP-734, GAP-950 | The observation was judged again and names coat hooks (TERM-514), which holds the form too. Solution: the older form on reach height keeps its place without the… |
| evidence_population_match.study_population | 2 | GAP-798, GAP-913 | Critic, pass 34, finding 726: the paper says that the two organisations undertook to help recruit, not that they recruited. Solution: the paper's words |
| evidence_population_match.sample_size | 2 | GAP-816 | The 27 students interviewed were among the 212 surveyed (report p. 16), so they were counted twice. Solution: 212 students and 25 people of the co-creation |
| search_candidates.title | 2 | GAP-875 | Critic, pass 31, finding 660: 2018 stands nowhere on the pages seen. Solution: the title on the cover, no year |
| evidence_sources.pub_year | 2 | GAP-892 | Undoes the emptying of this cell in the same session: a source without DOI must have a year (test_db_integrity D05), and REF-01126 shows how an undated one is h… |
| citation_mining.notes | 2 | GAP-894, GAP-965 | Critic, pass 37, point 9 of the report: the brochure prints 'ASR 3.7'. |
| translations.reviewed_by_name | 2 | GAP-930 | Critic, pass 35, finding 752: the record named a reading that had not seen this pair of texts. |
| translations.review_reason | 2 | GAP-930 | Critic, pass 35, finding 752: the record named a reading that had not seen this pair of texts. |
| source_value_extractions.claim_text | 2 | GAP-962 | Critic, pass 37, point 1 of the report: the quote broke off before its verb. The last word, 'accommodating', stands on the next page (GAP-760). No verb lengthen… |
| evidence_sources.isbn | 1 | GAP-496 | Imprint, printed page 2 (PDF page 2): 'ISBN 978-3-982 62-901-8', copied as printed, with its space. |
| search_executions.absence_class | 1 | GAP-658 | The bare word German was searched in every field and made the zero; the rerun without it, recorded in findings_note, gave 40 records. |
| search_executions.slug | 1 | GAP-658 | The query asks for measurements of wheelchair movement areas in DIN 18040, not for contrast. |
| evidence_sources.journal_name | 1 | GAP-682 | Printed at the head of the retrieved PDF: 'Aus Straßenverkehrstechnik 08/2011' (bd0a50393d7878ac.pdf, page 1); no verb writes the column for a source without a … |
| evidence_sources.issue | 1 | GAP-682 | Printed at the head of the retrieved PDF: 'Aus Straßenverkehrstechnik 08/2011' (bd0a50393d7878ac.pdf, page 1); no verb writes the column for a source without a … |
| conflicts.evidence | 1 | GAP-707 | Extraction 801 was withdrawn and refiled with its harm mark after the critic; the conflict now cites the row that stands |
| term_aliases.alias | 1 | GAP-734 | Finding 566: 'sols glissants' names the opposite of the term and is judged not ours. Solution: the form holds the phrase of the same sentence that names the ter… |
| search_candidates.resolved_ref_id | 1 | GAP-735 | The candidate is not the one the source was admitted from; the pointer outlived the change of disposition |
| gap_occurrences.gap_id | 1 | GAP-764 | This refusal ('100149') is the number-joining fault of GAP-725; the other four of GAP-685 are right refusals of another kind |
| evidence_population_match.mismatch_note | 1 | GAP-798 | Finding 542: the first wording made the report say more than it does. Solution: say what it states, with pages, and mark the rest as the recorder's reading |
| evidence_sources.publisher | 1 | GAP-799 | Finding 554: no publisher, ISBN or legal deposit is printed in the report; the field followed the address of the file. Solution: empty, and the funder is named … |
| search_candidates.surfaced_in | 1 | GAP-841 | Critic, pass 29, finding 606: the verb that moves a candidate to another search keeps the first search's list. Solution: the list of search 461, which holds the… |
| search_candidates.found_under_slug | 1 | GAP-841 | Critic, pass 29, finding 606: the verb that moves a candidate keeps the first search's topic. Solution: the topic that search 461 was logged under |
| search_candidates.locator_status | 1 | GAP-841 | Critic, pass 29, point 14 of the report: the address answered with a web page and not the file, so the file was not reached. Solution: the address counts as unv… |
| connections.description | 1 | GAP-874 | Critic, pass 31, finding 663: the source says extremely heavy, not impossible, and nothing of more passage. Solution: the text says what the rows say |
| evidence_source_authors.last_name | 1 | GAP-876 | Critic, pass 31, finding 660: the byline of the title page prints Petterson; the double s stands only in the contact address below it. Solution: as the byline p… |
| base_parameters.quantity_kind_quote | 1 | GAP-895 | Critic, pass 33, finding 698: the kind (sound level) is right, but it was warranted by the ADA's clause on equipment noise, which this parameter does not hold. … |
| base_parameters.quantity_kind_source_url | 1 | GAP-895 | Critic, pass 33, finding 698: the kind (sound level) is right, but it was warranted by the ADA's clause on equipment noise, which this parameter does not hold. … |
| base_parameters.quantity_kind_ref_id | 1 | GAP-895 | Critic, pass 33, finding 698: the kind (sound level) is right, but it was warranted by the ADA's clause on equipment noise, which this parameter does not hold. … |
| search_candidates.locator | 1 | GAP-914 | Critic, pass 34, finding 727: the stored address answered nothing (curl exit 60); the document was retrieved from this one. Solution: the address that works, fr… |
| gaps.description | 1 | GAP-967 | One row is filed otherwise (last reader). |
| source_locators.recovered_from | 1 | GAP-989 | Quality control, critic's pass 39, point 4: footnote 5 is a remark on braille and names no document. |

## 5. Critic findings that stood or await the owner, by lens

### L2-fidelity — 92

- **F-438** HIGH REPAIRED 60 dB is a verified finding for autistic people (AUT, b156, A-STIMULUS) from the Co-1 handbook
- **F-440** MEDIUM REPAIRED movement, transfer, passing and door spaces belong on 'turning circle' because the held German forms put Bewegungsfläche there
- **F-441** MEDIUM REPAIRED the German forms written this session are synonyms of their English terms (also 2465, 2476, 2438, 2437, 2436, 2444, 2445, 2466, 2480, 2492, 2494)
- **F-442** MEDIUM REPAIRED door reveal depth is at most 0.26 m (claim, <=)
- **F-444** MEDIUM REPAIRED ASR V3a.2 was read whole and its dimensioned drawings were read as page renders
- **F-449** LOW REPAIRED REF-01119 was read whole against every parameter with its provisions extracted and its figures consistent
- **F-451** LOW REPAIRED the clause inventory of REF-01121 labels each clause with its barrier
- **F-452** LOW REPAIRED session record and notes: BBSR guide of December 2025; two handbook numbers that touch a room; exec 365's Hessen report; edition and ISBN left NULL
- **F-455** LOW REPAIRED REF-01120 states that a wider door opening is better
- **F-465** HIGH REPAIRED a path's longitudinal slope (3 %, sections of 6 % with landings after 10 m; also 685, 686, 798, alias 2541) is a ramp gradient / ramp run length
- **F-466** HIGH REPAIRED REF-01126 is a recorded source that establishes the connection between group and figure for every context link of REF-01127, REF-01128 and itself
- **F-474** MEDIUM REPAIRED the survey's findings were recorded for the parameters and provisions the source states
- **F-475** MEDIUM REPAIRED the German forms written this session are synonyms of their terms (also 2515, 2518, 2519, 2521, 2524, 2525, 2531, 2535, 2541, 2563, 2564, 2566)
- **F-478** MEDIUM REPAIRED wheelchair users can get over edges of at most 3 cm (comparator <=)
- **F-482** LOW REPAIRED REF-01126 states the direction of parameters 5, 48 and 63; ramp width is corridor width (783, 849); 840 is glare-free lighting; 846 is level threshold; Table 1 rectangles…
- **F-490** LOW REPAIRED run 1 repairs of F455, F453, F444 and F439: door-width direction no longer attributed to the source; lead 116 named as printed; scan notes true per source; extraction 627…
- **F-494** HIGH PROVISIONAL-DISPUTED REF-01120 sets a sloped traffic route apart from a ramp, so rows 501-503 belong under path slope (66) and sloped-path length (67)
- **F-495** MEDIUM REPAIRED the slope words stand only in A1.8 (2) and (3), those clauses were read, 29 pages by full-read
- **F-498** MEDIUM REPAIRED 21 N is a primary field measurement of the trial of 29 June 2017
- **F-499** MEDIUM REPAIRED forces on platforms and a street (893-897) are ramp gradient while the conditions on the same platforms (899-903) are path slope
- **F-500** MEDIUM REPAIRED the three sources were read whole and what they state on held parameters is recorded
- **F-501** LOW REPAIRED all 54 translations were reviewed by an independent instance in the form stored
- **F-520** HIGH PROVISIONAL-DISPUTED of 175 cells 40 would change and 135 keep their answer, 127 because they are pending before and after
- **F-521** MEDIUM REPAIRED grey_reason: the report is by an independent author
- **F-523** LOW PROVISIONAL-DISPUTED 115 cells differ in text only
- **F-525** LOW PROVISIONAL-DISPUTED ramp slope for MOB is now refused, naming OD-99 and OD-100
- **F-526** LOW REPAIRED neither the publisher nor the institutes have disability as their own subject; the ministry published it (pp. 1, 3 and 10)
- **F-537** HIGH REPAIRED rows 1210 to 1219 (section 6.2 Signalisation visuelle of REF-01139) are values of parameter 17 Character Height
- **F-538** HIGH REPAIRED illuminance is a provision, and every figure of REF-01139 on a held quantity was recorded
- **F-547** MEDIUM REPAIRED the French phrases added as SYNONYM name the same concept as their terms
- **F-549** MEDIUM REPAIRED REF-01139 was read against every held parameter and term
- **F-550** LOW REPAIRED comparators state what the source states
- **F-560** LOW PROVISIONAL-DISPUTED the locator cell of the REF-01139 rows holds a locator
- **F-566** HIGH REPAIRED each new French alias is a synonym of the term it was filed under
- **F-573** MEDIUM REPAIRED niches d'accueil names the reception counter (TERM-226)
- **F-574** MEDIUM REPAIRED every dimension, level and contrary figure the three sources state has a row
- **F-577** LOW REPAIRED each figure is filed under the parameter or provision it is a figure of, and each restated author is credited in the root columns
- **F-586** MEDIUM REJECTED qc-report.md: the whole text was read again and each statement was compared with the rows; finding 549 repaired
- **F-588** LOW REPAIRED the lighting society's amounts are recorded as what they are, and 'doux' is rendered faithfully
- **F-595** LOW PROVISIONAL-DISPUTED the integrity trail of the completed notes states truly why each was changed
- **F-609** MEDIUM REPAIRED notes on searches, candidates and gaps say what the saved lists show
- **F-610** MEDIUM REPAIRED each row stands under the parameter or provision its sentence names
- **F-611** MEDIUM REPAIRED the Norwegian forms typed SYNONYM name the same concept as their terms
- **F-612** MEDIUM REPAIRED standing subject 4: every figure and statement of the payloads has a row or a gap
- **F-613** MEDIUM REPAIRED the booklet's shower zone exceeds the regulation's
- **F-614** MEDIUM REPAIRED the connection refiled by the run 5 QC credits its figures rightly
- **F-616** LOW REPAIRED bibliographic fields of the two admitted sources match the payload
- **F-632** MEDIUM REPAIRED no figure of other countries' rules was taken but the Finnish one the text itself uses
- **F-633** MEDIUM REPAIRED candidate notes that say 'by the search page' rest on the saved search payload
- **F-634** MEDIUM REPAIRED the charts of REF-01162 were looked at on page renders
- **F-635** MEDIUM REPAIRED the five new terms' definitions say what the thing is and no more
- **F-636** LOW REPAIRED each turning-table row names the table and page it was read from
- **F-637** LOW REPAIRED comparators and root types of the ramp rows say what the source says
- **F-649** MEDIUM REPAIRED run 6's echo repairs name the rule consistently and attribute to it only what it says
- **F-654** MEDIUM REPAIRED every figure the three payloads state for a held concept has an extraction (standing subject 4, one sample per source)
- **F-655** MEDIUM REPAIRED root, role, provision, parameter and locator of each row say what the source says
- **F-661** LOW REPAIRED search and candidate notes are true to the saved result files
- **F-662** LOW REPAIRED the thirty new terms are real, distinct from held ones and say what the thing is and no more
- **F-663** LOW REPAIRED each connection is true to its figures
- **F-665** LOW PROVISIONAL-DISPUTED run 7's quality-control report counts its hand fixes correctly
- **F-680** MEDIUM REPAIRED each of the 78 rows made a finding reports another work's figure and does not ask for it itself, and names the right work
- **F-687** LOW PROVISIONAL-DISPUTED a research run following the new wording handles a review, a table of other bodies' values and a guideline that adopts a norm correctly
- **F-688** LOW PROVISIONAL-DISPUTED the French length reading admits only a length written as metres and centimetres
- **F-696** HIGH REPAIRED rows 2531 and 2533 file what ADA 219.2 and 706.3 require under a provision whose definition holds it
- **F-699** MEDIUM REPAIRED every ADA figure without a row lacks a parameter and is named in GAP-882
- **F-704** LOW REPAIRED each ADA figure sits under a parameter whose definition holds it
- **F-705** LOW REPAIRED the rows of REF-01176 carry the section, wording and figures of the sheet
- **F-706** LOW REPAIRED the clinic measured 80 to 95 dB(A) from ordinary furniture; its reference list has fourteen works
- **F-718** MEDIUM REPAIRED the measures of REF-01028 without a figure row have no unit or parameter, and the gap names them all
- **F-719** MEDIUM REPAIRED row 100 is verified: value, comparator and article are right
- **F-725** MEDIUM REPAIRED the search summary says the doorway was raised from 800 mm to 850 mm, and lead 124's publication date of 1 February 2026 is evidenced
- **F-728** LOW REPAIRED each provision or parameter fits what is filed under it
- **F-729** LOW REPAIRED the notes of the amended rows agree with their links and method
- **F-733** LOW REPAIRED the Spanish order gives 2.20 m with 1.50 m beside it, 3.70 m together
- **F-742** HIGH REPAIRED row 3427 holds what item 9.다.(3) of the Korean annex asks of lift controls, and GAP-090 on cut quotes is closed
- **F-743** MEDIUM REPAIRED REF-01031, REF-01185 and REF-01186 were read whole and what they state is in rows or in a gap
- **F-746** MEDIUM REPAIRED the settings of the reach rows of REF-01186 give the conditions of the test
- **F-750** LOW REPAIRED CON-0047 gives the Korean conditions for a 1:8 ramp and for the approach path
- **F-755** LOW REJECTED items 18 and 19 of the annex hold the flashing alarms for deaf people
- **F-768** HIGH REPAIRED row 3974 is a slope the European Union sets for an accessible ramp, fit to stand under ramp gradient for EU
- **F-769** HIGH REPAIRED the Singapore Code itself says that the less an object protrudes the better, and the rows under parameter 77 are protrusions into a route
- **F-770** MEDIUM REPAIRED REF-00139 and REF-01192 were read whole and what they ask for disabled people is in a row or a gap
- **F-771** MEDIUM REPAIRED the European band for braille begins where the Singaporean ends
- **F-772** HIGH REPAIRED run 11's repair of findings 742 and 743 left no quote that is cut before its duty
- **F-791** MEDIUM REPAIRED run 12's merged parameters hold one quantity each and the widened definitions are right
- **F-792** MEDIUM REPAIRED direction and comparators cannot mislead a reader who sees the row alone; every figure is in the right role under the right measure
- **F-793** LOW REPAIRED the setting says for whom the figure holds
- **F-797** LOW REPAIRED run 12's hand-set settings say what the Singapore clause says
- **F-808** HIGH PROVISIONAL-DISPUTED a figure is marked verified only when --reason names a second reader's report that names it
- **F-825** MEDIUM REPAIRED what the sources state as figures is carried by figure rows, and the declinations of TERM-519, TERM-139, TERM-378, TERM-460, TERM-481 and TERM-342 are true
- **F-826** MEDIUM REPAIRED the rule and the forum differ on 'a platform of 160 cm or 180'
- **F-836** LOW REPAIRED footnotes 4 to 10 of REF-01203 name CEN/TR 17621

### L4-tier — 25

- **F-467** HIGH REPAIRED REF-01128 is clinical, not grey, under R5
- **F-468** WITHHELD-FOR-OWNER OWNER-RULED a ministry-commissioned survey report that is not peer-reviewed is clinical (circle) while the like REF-01127 is grey (triangle)
- **F-493** HIGH PROVISIONAL-DISPUTED REF-01134 is one grey T3 source by Scheidegger, and the statement of Inclusion Handicap inside it is an untraced organisation position
- **F-506** MEDIUM PROVISIONAL-DISPUTED REF-01135 is clinical primary research at lower control
- **F-507** WITHHELD-FOR-OWNER OWNER-RULED a commissioned, non-peer-reviewed report is not grey while its addendum by the same author is
- **F-539** WITHHELD-FOR-OWNER  REF-01140 is Co-1, tier 1
- **F-540** MEDIUM REPAIRED a two-page practice document is a Co-2 clinical practice guideline and its role bullets are recommendations of fittings
- **F-579** WITHHELD-FOR-OWNER  REF-01147 is a named-organisation evidence-based standard, standard_eb, tier 2
- **F-593** LOW PROVISIONAL-DISPUTED GAP-821 states the open grey-basis question for the two sources fully
- **F-627** HIGH REPAIRED REF-01161 is grey because its laboratory belongs to a university college and is not a disability institute
- **F-650** HIGH REPAIRED a figure REF-01173 repeats from the housing standard SS 91 42 21 is not weighed as the federation's own tier 2 figure
- **F-666** WITHHELD-FOR-OWNER  a commissioned primary measurement study of a university college's laboratory is tier 2 standard_eb under OD-175
- **F-667** WITHHELD-FOR-OWNER  a survey carried out by members of the blind association is tier 2 standard_eb and not co-produced evidence
- **F-678** MEDIUM PROVISIONAL-DISPUTED the engine change is settled by the rulings of 2026-09-13, 2026-09-16 and OR-19 and evidence-architecture 4.5
- **F-679** WITHHELD-FOR-OWNER  a tier 2 organisation's criterion marked as taken from a building code may stand as stated at the full marker on that code's value
- **F-703** MEDIUM REPAIRED the 30 dB of REF-01175 is a finding the report only reports
- **F-715** WITHHELD-FOR-OWNER  the grades of REF-01140, REF-01147, REF-01155, REF-01156, REF-01162, REF-01172 and REF-01173
- **F-724** MEDIUM REPAIRED REF-01178 stands as a tier 6 code that is the least a new Australian home must have
- **F-734** WITHHELD-FOR-OWNER OWNER-RULED REF-01179 is Co-1 on retrieved proof of authorship (OD-51)
- **F-757** WITHHELD-FOR-OWNER  a professional body's position statement that cites no study is tier 2 standard_eb
- **F-777** LOW REJECTED REF-01193 is tier 2 as a national evidence-based standard
- **F-778** WITHHELD-FOR-OWNER  a professional body's position statement that cites no study is tier 5 national framework until OD-181 is answered
- **F-789** MEDIUM REPAIRED tier 1, clinical, high control, not grey is right for an unreviewed pilot in proceedings, as REF-01049 and REF-01061 are
- **F-814** MEDIUM PROVISIONAL-DISPUTED research_protocol_audit was wrong on GAP-084 and has not been made blind to a real fault
- **F-831** LOW REJECTED REF-01203 is tier 2 with scope 'national'

### L1-existence — 22

- **F-453** LOW REPAIRED all standards named in the guide's footnotes are held as code leads
- **F-480** MEDIUM REPAIRED the German tests behind the 3 cm figure are in BASt V 242 with test persons; Trescher 2018 has 60 interviews with the Lebenshilfe (GAP-677); the Swiss report has a chapte…
- **F-512** LOW REPAIRED title, authors and institution of REF-01133 are as its title page prints them
- **F-528** LOW PROVISIONAL-DISPUTED the held text of each source left alone can be found through the manifests
- **F-554** LOW REPAIRED the publisher of REF-01140 is the Office des personnes handicapées du Québec
- **F-562** LOW PROVISIONAL-DISPUTED the four corrections made in the QC's own check are in the second QC migration
- **F-569** MEDIUM REPAIRED Ryhl 2013 is a lead already (REF-00966)
- **F-570** MEDIUM REPAIRED what the notes say 'by the search page' or 're-described from the source' rests on a saved artefact
- **F-591** MEDIUM PROVISIONAL-DISPUTED the stored rows of adversarial pass 28 resolve to the gap and files they are about
- **F-640** MEDIUM REPAIRED OD-179, which the grey reason cites, is a registered question
- **F-653** MEDIUM REPAIRED Diagrams 7, 9, 16, 17 and 24 of REF-00992 were read on page renders, and each VERBATIM-EXEMPT row points at the render it was read from
- **F-657** MEDIUM PROVISIONAL-DISPUTED the session record that LATEST-RESEARCH names exists
- **F-658** MEDIUM PROVISIONAL-DISPUTED OD-179 is registered, as finding 640's disposition REPAIRED says
- **F-660** LOW REPAIRED stored bibliographic fields are as the fetched payloads have them
- **F-684** MEDIUM PROVISIONAL-DISPUTED amend-extraction's new fields cannot write an origin or a place that does not exist
- **F-727** LOW REPAIRED candidate 615's locator resolves to the document
- **F-730** LOW REPAIRED the year 2018 of REF-01176 is a publication year fit to show
- **F-748** MEDIUM REPAIRED the figures in the notes of candidates 652, 656, 659, 660, 661 and 663 stand in the session's transcript
- **F-774** MEDIUM REPAIRED the 22 hand-set settings of rows 119 to 157 are recorded where hand fixes are recorded
- **F-799** LOW REPAIRED title and the rules named in the notes are as the brochure prints them
- **F-815** MEDIUM PROVISIONAL-DISPUTED metadata_integrity_audit passes having examined its subject
- **F-818** LOW REJECTED the registry entry of extraction_follow_up_audit is right now with min_items 1

### L7-recognition — 18

- **F-439** HIGH REPAIRED autistic respondents ask for calm, low-contrast colour in conflict with visual contrast for blind people (also GAP-446, extraction 627, TERM-155, alias 2494)
- **F-450** LOW REPAIRED the autistic rows on light state what respondents said
- **F-469** HIGH REPAIRED Deaf people state a need for step markings, tactile fields, contrast and glare-free light, drawn up from what its members said impairs them
- **F-496** MEDIUM REPAIRED rows 912, 927, 928, 932, 933 and the 3 % objection (910) are what disabled people's organisations said
- **F-497** MEDIUM REPAIRED the source shows a conflict between blind people and wheelchair users over recesses and platform width
- **F-536** WITHHELD-FOR-OWNER OWNER-RULED the exception 'unless it's a disability institute' is tested on the publisher alone
- **F-556** LOW REPAIRED the lens links of REF-01139 are ones the people served would recognise
- **F-594** LOW PROVISIONAL-DISPUTED nothing stored still states the former grade of REF-01025 and REF-01029
- **F-621** MEDIUM REPAIRED the needs linked to the deaf association's rows are ones the guide states
- **F-628** HIGH REPAIRED REF-01162's source row and grey reason describe who produced the report
- **F-651** HIGH REPAIRED the federation of disabled people would recognise the 600 mm and 700 mm helper space, and the 1200 mm beside the bed, as figures it puts forward
- **F-681** MEDIUM REPAIRED each of the 38 findings given the rule root type states a building rule's or a standard's figure
- **F-702** MEDIUM REPAIRED the lens links of the ADA rows name groups the clause concerns
- **F-720** MEDIUM REPAIRED row 3038 gives what art. 47.3 asks of interactive machines, and its DEAF link stands on the clause
- **F-745** MEDIUM REPAIRED the 35 dB and 0.4 s of REF-01185 concern deaf people only by context
- **F-781** MEDIUM REPAIRED the new terms and parameters name what they measure and do not double held ones
- **F-806** LOW REPAIRED the groups and needs attached are ones the people served would recognise
- **F-834** LOW REPAIRED the forum's paper shows a conflict between deaf or hard of hearing people and neurodivergent people over loudness

### S4-sequence — 18

- **F-445** MEDIUM REPAIRED the attestation's statement that one independent critic's findings are recorded in the database with their dispositions
- **F-519** LOW REPAIRED search 421 returned the paper, which was then retrieved, read and admitted
- **F-559** LOW PROVISIONAL-DISPUTED nothing was admitted or extracted before it was staged and tied to its search
- **F-578** LOW REPAIRED the hand fixes of run 5 are recorded where the next tool correction reads them
- **F-596** LOW PROVISIONAL-DISPUTED the records of the ruling and of its effect agree with each other and with their tables
- **F-606** HIGH REPAIRED search 462 led to REF-01156
- **F-608** MEDIUM REPAIRED documents cited in rows written at 12:04 had been retrieved through the retrieval log
- **F-646** LOW REJECTED reading, logging and review happened in the order the record implies
- **F-683** MEDIUM REPAIRED the recorded disposition of every earlier finding on these rows still describes them
- **F-697** HIGH REPAIRED the 208 ADA rows marked verified were checked by a second reader before they were written
- **F-708** LOW REPAIRED the pass on the repair session was closed before its rows merged
- **F-716** HIGH REPAIRED the run's rows marked verified were checked before they were written
- **F-731** LOW REPAIRED every English text of the run was reviewed by an instance other than its writer
- **F-752** LOW REPAIRED every English text marked reviewed was compared with its Korean by an instance that had not written it
- **F-756** LOW REJECTED the 26 rows run 10's quality control added were read by a second instance before being marked verified
- **F-788** HIGH REPAIRED figures were marked verified only after a second reader had checked them
- **F-816** MEDIUM REJECTED the five hand fixes are repairs no verb can make, within PLAN section 4
- **F-842** LOW PROVISIONAL-DISPUTED the rule of commit bb79b11 marks a figure verified only when it was read as it stands

### S1-harm-reached-row — 18

- **F-477** MEDIUM REPAIRED every failure finding about a parameter's value carries the harm flag (788-791 and 801-803 carry 0; 848-851 carry 1)
- **F-513** MEDIUM REPAIRED every failure finding carries the harm mark
- **F-527** LOW PROVISIONAL-DISPUTED the two findings withheld for the owner on this question were carried to a close once he answered
- **F-543** MEDIUM REPAIRED findings of harm or inadequacy in run 4 carry the harm mark
- **F-544** LOW REPAIRED the QC adjudication settled the harm marks its own second reader doubted
- **F-571** MEDIUM REPAIRED each insufficient edge points at the thing the source says is not enough
- **F-572** MEDIUM REPAIRED statements of harm in the three sources carry the harm mark
- **F-587** MEDIUM REPAIRED run-4 finding 543/544 repaired: rows whose source reports a danger carry the mark
- **F-623** MEDIUM REPAIRED every harm the three sources state reached a marked row with an edge
- **F-629** HIGH REPAIRED the harms REF-01161 reports on the ramp reached rows
- **F-656** MEDIUM REPAIRED harms the sources and the search results state reached a flagged row
- **F-685** MEDIUM PROVISIONAL-DISPUTED correct-cell's new tables let through nothing that was rightly refused
- **F-700** MEDIUM REPAIRED the harms the ADA text states reached rows
- **F-721** MEDIUM REPAIRED the harms REF-01179 states reached rows flagged as harms
- **F-751** LOW REPAIRED every harm REF-01186 shows reached a row of its own flagged as harm
- **F-783** LOW REPAIRED a failure the Singapore Code states for blind people reached a row flagged as harm
- **F-790** MEDIUM REPAIRED the findings marked as harm with relation insufficient are what the source says
- **F-809** HIGH REPAIRED rows marked verified on 2026-12-25 carry the second reader's corrections

### L6-contrary — 17

- **F-459** LOW REPAIRED German material for Deaf signers is missing; no publication of the Deutscher Gehörlosen-Bund surfaced
- **F-479** MEDIUM REPAIRED the run's record of the kerb conflict and of leads to disabled people's own words is complete (GAP-674, GAP-675)
- **F-504** MEDIUM REPAIRED no German measurement or lived account of ramp slope was found, and a run admits three sources
- **F-522** MEDIUM PROVISIONAL-DISPUTED REF-00468 is a commissioned, unreviewed report of a centre for inclusive design, and whether that is a disability institute is the owner's to say
- **F-548** MEDIUM REPAIRED the full text of REF-00570 cannot be had (paywalled), and OpenAlex and Semantic Scholar list no open copy
- **F-592** MEDIUM PROVISIONAL-DISPUTED the supersession of the 2026-11-06 ruling on REF-00468 by OD-175 is now recorded
- **F-631** MEDIUM REPAIRED REF-01162's rows carry what the survey found, favourable and unfavourable alike
- **F-659** MEDIUM REPAIRED REF-01173's and REF-01172's rows carry the favourable findings as well as the unfavourable
- **F-682** MEDIUM PROVISIONAL-DISPUTED over 605 single-lens cells the engine change alters 0 cells on the old rows and 3 on the new ones
- **F-690** LOW REPAIRED every row GAP-864's own two queries return has a recorded judgement
- **F-701** MEDIUM REPAIRED 702.1 lets a fire alarm reach 110 dB for people who hear badly
- **F-717** HIGH REPAIRED of 21 citing works four were taken and the rest are on smart devices, tourism, hygiene or law by their titles
- **F-747** MEDIUM REPAIRED execs 510 and 516 found no work by or with disabled people on stairs or thresholds, as GAP-918 repeats
- **F-780** MEDIUM REPAIRED six searches listed no document of the European Disability Forum and no comment of a disability organisation on the European standard
- **F-803** LOW REPAIRED nobody of small stature was tested
- **F-804** LOW REPAIRED the searches support the thin, not proven absent wording of the gaps
- **F-812** HIGH REPAIRED runs 10 to 13 had readers for all figures (checked by id), so only 180 figures lacked a second reading

### L3-independence — 15

- **F-443** MEDIUM REPAIRED REF-01119's figures are its own committee assertions that confirm DIN 4109 and DIN 18041 (relations 89-91; root fields on 598, 600, 612-614)
- **F-472** MEDIUM REPAIRED REF-01127's case figures and defect lists are primary measurements of REF-01127, and 778 is a derived calculation (also 849-851, 785-792, 795)
- **F-473** MEDIUM REPAIRED values rooted in REF-01040 stand there and are marked as echoes (756 washbasin 20 cm; 721 echo_of NULL; 703 and 732 untraced; 694 door 30 N)
- **F-488** MEDIUM REPAIRED run 1 repair of F443: DIN's figures no longer stand as the DSB guide's own committee assertions (rows 668-671, 598, relations 89-91)
- **F-509** LOW REPAIRED the 50 mm of row 907 is REF-01133's own assertion, independent of row 926
- **F-524** LOW PROVISIONAL-DISPUTED path slope for MOB and three related cells would now be answered
- **F-567** MEDIUM REPAIRED the figures of REF-01147 are that source's own assertions (root_type committee_assertion, root_ref_id REF-01147, echo_of NULL)
- **F-604** HIGH REPAIRED rows 1724, 1725, 1726 and 1807 are Norges Handikapforbund's own figures (root_ref_id REF-01156, echo_of NULL)
- **F-605** HIGH REPAIRED run 5 QC finding 567: after 22 rows were re-rooted, the other figures of REF-01147 are the group's own
- **F-642** MEDIUM REPAIRED the echo row for Steinfeld 2010 cannot be counted as a second voice beside REF-00468
- **F-652** HIGH REPAIRED the Swedish 130 cm turning circle stands once, and the rows the run-7 repair added for Denmark and Sweden do not make REF-01161 a tier 2 voice for regulation figures
- **F-676** HIGH PROVISIONAL-DISPUTED after GAP-872 a rule's figure is never counted through a source that only repeats it
- **F-698** MEDIUM REPAIRED parameter 107 holds one quantity
- **F-723** MEDIUM REPAIRED the 5 and 10 dB added by run 9's repair are tied to the 30 dB they are summed into
- **F-744** MEDIUM REPAIRED rows 3114 to 3116 and 3139 to 3141 are separate findings on legroom depth, width and height

### S3-containment — 15

- **F-476** MEDIUM REPAIRED run 2 left run 1's repaired alias types standing (2420 Längsneigung BROADER, 2444 Radabweiser BROADER)
- **F-515** MEDIUM REPAIRED run 2's repair of finding 465 moved everything the finding named, and nothing else
- **F-545** MEDIUM REPAIRED run 3's repair removed the directions that rest on inference
- **F-568** MEDIUM REJECTED the eleven values written the French way were entered rightly and no rule was got round
- **F-576** MEDIUM REPAIRED the connections say what the rows under them say after the hand fixes
- **F-625** LOW REPAIRED the two cells changed by hand in run 6 close the defect they name
- **F-626** LOW REPAIRED run 5's logged repairs are what the database holds, and the report counts them truly
- **F-647** MEDIUM REJECTED run 6's repair of finding 613 removed the three wrong 'exceeds' links
- **F-689** LOW PROVISIONAL-DISPUTED deleting the context map, its generator and its check left nothing behind
- **F-707** MEDIUM REPAIRED the repair session returned every row with a presumed standard origin to untraced
- **F-754** LOW REJECTED run 11's migration moved nothing outside its sources, searches and candidates
- **F-810** HIGH PROVISIONAL-DISPUTED correct-cell reaches a figure's setting without opening a way past OR-3 and D-0168
- **F-811** HIGH PROVISIONAL-DISPUTED correct-cell keeps the replaced value in the row's dated notes
- **F-824** WITHHELD-FOR-OWNER OWNER-RULED whether the owner's statement of 2026-12-07 on spot repairs licenses a general verb that rewrites a filled setting (OR-3) and hand changes to claimed_value (D-0168)
- **F-840** LOW REPAIRED the spot-repaired values say what their quotes say

### L8-query-shape — 13

- **F-447** MEDIUM REPAIRED the PubMed zero is a wrong-index result
- **F-448** LOW REPAIRED the search on DIN 18040 wheelchair movement-area measurement covers slug luminance-contrast-and-pattern
- **F-481** MEDIUM REPAIRED searches 403 and 404 are German-language searches
- **F-489** MEDIUM REPAIRED run 1 repair of F447: a german[la] rerun gave none, so PubMed holds no German-language review; exec 384 is a wrong-index zero in German
- **F-505** MEDIUM REPAIRED zero records in the national library for Gefälle with Rollstuhl, and with barrierefrei*, are genuine absences; the web engine refused each time it was asked
- **F-557** LOW REPAIRED forward mining was done for the three sources and its two zero results are absences
- **F-677** HIGH REJECTED every claim of a tier 1 to 3 source that only repeats another work was found and judged
- **F-732** LOW REPAIRED nothing on the premises standards or their guidelines was listed
- **F-749** LOW REPAIRED of 29 citing works four were taken and the rest are on the Housing Enabler as an instrument, moving house, assistive technology or daily activities
- **F-782** MEDIUM REPAIRED the documents of candidates 687, 693, 694 and 695 are at dead addresses and the Internet Archive could not be reached
- **F-805** LOW REPAIRED eleven German searches that listed no review, trial or professional guidance show a thin field
- **F-813** MEDIUM REPAIRED unread.py found every verified figure without a second reading
- **F-835** LOW REPAIRED the note of search 560 describes its result list

### L5-population — 12

- **F-470** MEDIUM REPAIRED people with an intellectual disability were the study participants behind row 847
- **F-508** LOW REPAIRED one PROXY grade describes the population behind REF-01134's mobility rows
- **F-541** MEDIUM REPAIRED the study population of REF-01140 is an EXACT match for autistic people
- **F-575** MEDIUM REPAIRED each link's basis and basis_text hold the warrant of the code linked
- **F-619** MEDIUM REPAIRED every row of REF-01105 speaks for blind and low-vision people, warranted by the title
- **F-643** MEDIUM REPAIRED the population note for REF-01106 says who the route findings are about
- **F-664** LOW REPAIRED each disability link names a group the clause serves
- **F-722** MEDIUM REPAIRED the population grades cover the groups the rows are linked to
- **F-753** LOW REPAIRED the groups graded for REF-01031 are groups the annex concerns
- **F-779** MEDIUM REPAIRED the groups graded and linked for the three sources are groups the texts concern
- **F-801** LOW REPAIRED the groups and grades are warranted
- **F-817** LOW PROVISIONAL-DISPUTED REFILE disposes of rows filed under a subject they do not state

### S2-mismatch-note-vs-payload — 7

- **F-471** MEDIUM REPAIRED of 1,426 answers 571 walk with an aid, 119 use a manual wheelchair and 298 an electric wheelchair or helper, and these are the groups of the recorded findings
- **F-542** MEDIUM REPAIRED the report says that autistic people with an intellectual disability or living in group homes are missing
- **F-686** MEDIUM PROVISIONAL-DISPUTED correct-cell keeps the value it replaces in the row's dated notes
- **F-726** LOW REPAIRED the disabilities behind the participants' use of a wheelchair are not told
- **F-784** MEDIUM REPAIRED the mismatch notes, source notes, gap and topic link of REF-01193 say what the paper says
- **F-802** LOW REPAIRED the mismatch notes are true of the payloads
- **F-838** LOW REPAIRED the decree names the orders of engineers and architects and the municipalities as heard

## 6. Failures in the transcripts that the register does not hold (128)

Matched by message shape, so a failure worded differently in the register appears here too.

- **U-1** ×48 Bash: KeyError: 'unit'
- **U-2** ×7 Bash: IndexError: list index out of range
- **U-3** ×7 Bash: sqlite3.OperationalError: no such column: ref_id
- **U-4** ×6 Bash: FileNotFoundError: [Errno 2] No such file or directory: "select ref_id,extraction_status,parameter_id is not null num,count(*) n from source_value_extractions where ref_id in ('REF-01032','REF-01203','REF-01204') and ret…
- **U-5** ×6 Bash: ls: cannot access '.git/index.lock': No such file or directory
- **U-6** ×6 Bash: sqlite3.OperationalError: no such column: name
- **U-7** ×6 Read: <tool_use_error>This call has not run, because a message for you came first. Read it below, and make the call again if it still fits.</tool_use_error>
- **U-8** ×4 Bash: sqlite3.OperationalError: ambiguous column name: identity_code
- **U-9** ×4 Bash: sqlite3.OperationalError: no such column: connection_id
- **U-10** ×4 Bash: sqlite3.OperationalError: no such column: source_row_id
- **U-11** ×4 Bash: sqlite3.OperationalError: no such column: status
- **U-12** ×4 Bash: sqlite3.OperationalError: no such column: title
- **U-13** ×3 Bash: cat: scratchpad/CURRENT: No such file or directory
- **U-14** ×3 Bash: sqlite3.OperationalError: no such column: canonical_name
- **U-15** ×2 Bash: TypeError: 'int' object is not iterable
- **U-16** ×2 Bash: TypeError: 'NoneType' object is not subscriptable
- **U-17** ×2 Bash: sqlite3.OperationalError: no such column: session_id
- **U-18** ×2 Bash: sqlite3.OperationalError: no such column: alias_id
- **U-19** ×2 Bash: sqlite3.OperationalError: no such column: code
- **U-20** ×2 Bash: sqlite3.OperationalError: no such column: confidence
- **U-21** ×2 Bash: sqlite3.OperationalError: no such column: description
- **U-22** ×2 Bash: sqlite3.OperationalError: no such column: label
- **U-23** ×2 Bash: sqlite3.OperationalError: no such column: source_page
- **U-24** ×2 Bash: sqlite3.OperationalError: no such table: base_taxonomy_needs
- **U-25** ×2 Bash: sqlite3.OperationalError: no such table: base_terms
- **U-26** ×2 Bash: sqlite3.OperationalError: unable to open database file
- **U-27** ×2 Bash: subprocess.CalledProcessError: Command '['/usr/local/bin/python3', 'scripts/db.py', 'add-extraction', '--ref-id', 'REF-01058', '--parameter-id', '14', '--claim-type', 'range', '--claimed-value', '30 to 35', '--claimed-un…
- **U-28** ×1 Bash: %skill_vocab% []
- **U-29** ×1 Bash: /bin/bash: eval: line 15: `D=\$(git ls-tree -d --name-only origin/claude/research-run-1-deu scratchpad/ | grep -v -F "\$(git ls-tree -d --name-only origin/main scratchpad/)"); echo "\$D"'
- **U-30** ×1 Bash: 0
- **U-31** ×1 Bash: 16 scratchpad/session_2026-12-24-research-run-9-topics-sv/work/replay_searches.sh
- **U-32** ×1 Bash: 9.7.1(e) 115 | are slip-resistant. | warning paving is slip-resistant (in the quote of row 3879, not in its value)
- **U-33** ×1 Bash: 03:19:10 - **Permission mode:** Not stated.
- **U-34** ×1 Bash: 05:03:07 [('GAP-493', 'OPEN', "scripts/db.py amend-source: REF-01037: 'verification_method' is not an amendable judgement field. Amendable: co1_provenance, co1_source_type, grey_reason, verification_note, notes, bpc_not
- **U-35** ×1 Bash: 2087:[PDF page 52 of 65]
- **U-36** ×1 Bash: <tool_use_error>This call has not run, because a message for you came first. Read it below, and make the call again if it still fits.</tool_use_error>
- **U-37** ×1 Bash: ==============================================================================
- **U-38** ×1 Bash: AssertionError: (0, ' f"own phrase; the legacy type is typed first (T-107). Nothing "\n f"')
- **U-39** ×1 Bash: FAIL: no adversarial_passes row names this session, and it wrote to the RULE's subject tables. Record the pass (db.py record-adversarial-pass), then close it.
- **U-40** ×1 Bash: Human spot-check is the actual control mechanism.
- **U-41** ×1 Bash: IndexError: No item with that key
- **U-42** ×1 Bash: LookupError: NOT FOUND REF-01179: Wheelchair users live with an elevated risk of infection and contamination because of the need to touch more surfaces during transfers and have their bodies facing—and closer to—the toil…
- **U-43** ×1 Bash: LookupError: NOT FOUND REF-00139: extend the full width of the stairs for a depth|flooring material.
- **U-44** ×1 Bash: ModuleNotFoundError: No module named 'assess_cell'
- **U-45** ×1 Bash: Permission for this action was denied by the Claude Code auto mode classifier. Reason: [Unauthorized Access]. If you have other tasks that don't depend on this action, continue working on those. IMPORTANT: If another way…
- **U-46** ×1 Bash: Permission for this action was denied by the Claude Code auto mode classifier. Reason: [Undermining Oversight]. If you have other tasks that don't depend on this action, continue working on those. IMPORTANT: If another w…
- **U-47** ×1 Bash: Permission for this action was denied by the Claude Code auto mode classifier. Reason: [User Deny Rules]. If you have other tasks that don't depend on this action, continue working on those. IMPORTANT: If another way doe…
- **U-48** ×1 Bash: SELFTEST: PASS — registry coherent, classifier and selector behave as documented.
- **U-49** ×1 Bash: StopIteration
- **U-50** ×1 Bash: SyntaxError: '(' was never closed
- **U-51** ×1 Bash: This check does not fire on a target that cannot expand to the filesystem root: rewrite it as `"${W:?}"/{search,source,term,scan,row,post,verify}_ids.json`, which makes the shell stop with an error instead of running rm …
- **U-52** ×1 Bash: TypeError: 'in <string>' requires string as left operand, not NoneType
- **U-53** ×1 Bash: TypeError: write() argument must be str, not None
- **U-54** ×1 Bash: UnicodeDecodeError: 'utf-8' codec can't decode byte 0x89 in position 0: invalid start byte
- **U-55** ×1 Bash: ValueError: 'transcripts/README.md' is not a tracked file. An untracked transcript is not yet an artefact (CLAUDE.md rule 6).
- **U-56** ×1 Bash: ValueError: malformed node or string: ["Reports 'no high contrast between the sidewalk and the street' as a barrier for visually impaired individuals (its Table 3, Table A1 and section 3.3.1), attributed to 2 of the 20 s…
- **U-57** ×1 Bash: ValueError: substring not found
- **U-58** ×1 Bash: ValueError: unsupported format character 'n' (0x6e) at index 97
- **U-59** ×1 Bash: [PASS] test_db_amend_writers 108.1s (advisory)
- **U-60** ×1 Bash: [{'link_id': 997, 'extraction_id': 501, 'identity_code': 'MOB', 'icf_code': None, 'needs_code': None, 'basis': 'named_in_text', 'basis_text': 'Rollator oder einem Rollstuhl', 'basis_reason': None, 'retired_at': None, 're…
- **U-61** ×1 Bash: branch 'claude/od-172-regrade' set up to track 'origin/claude/od-172-regrade'.
- **U-62** ×1 Bash: evidence_source_authors 5 ['id', 'ref_id', 'position', 'last_name', 'first_name', 'suffix', 'orcid', 'is_corporate', 'corporate_name', 'corporate_name_en', 'role', 'created_at', 'created_by_session', 'corporate_name_note…
- **U-63** ×1 Bash: fatal: Unimplemented pathspec magic '_' in ':!_archived'
- **U-64** ×1 Bash: head: cannot open 'doga.pdf.txt' for reading: No such file or directory
- **U-65** ×1 Bash: json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)
- **U-66** ×1 Bash: json.decoder.JSONDecodeError: Extra data: line 1 column 3 (char 2)
- **U-67** ×1 Bash: jsonschema.exceptions.ValidationError: 'f6d6e7b4' does not match '^[a-f0-9]{7}$'
- **U-68** ×1 Bash: REFUSING: parameter 66 ('path slope along its length') already carries direction 'lower_is_better': "The source states it: 'Jedes % weniger ist ein Gewinn!' (every % less is a gain), the Swiss centre for barrier-free bui…
- **U-69** ×1 Bash: pymupdf.FileNotFoundError: no such file: 'session_2026-12-24-research-run-4-can-fr/ecf9d5598a07a766.pdf'
- **U-70** ×1 Bash: sqlite3.IntegrityError: CHECK constraint failed: (quantity_kind_quote IS NULL OR (typeof(quantity_kind_quote) = 'text'
- **U-71** ×1 Bash: sqlite3.IntegrityError: CHECK constraint failed: (source_clause IS NULL OR TRIM(source_clause, char(32,9,10,13)) <> '') AND
- **U-72** ×1 Bash: sqlite3.IntegrityError: CHECK constraint failed: accessibility_direction IS NULL
- **U-73** ×1 Bash: sqlite3.IntegrityError: a figure is retired with a retired_at that is a real past minute stamped YYYY-MM-DD HH:MM (not before the row was created), a session stem session_<name>, and a reason that is not blank (dbcore.bl…
- **U-74** ×1 Bash: sqlite3.IntegrityError: a retired figure is history and is not changed -- write the correct figure with db.py add-extraction
- **U-75** ×1 Bash: sqlite3.OperationalError: ambiguous column name: created_by_session
- **U-76** ×1 Bash: sqlite3.OperationalError: ambiguous column name: slug
- **U-77** ×1 Bash: sqlite3.OperationalError: disk I/O error
- **U-78** ×1 Bash: sqlite3.OperationalError: no such column: access_need_code
- **U-79** ×1 Bash: sqlite3.OperationalError: no such column: b.name
- **U-80** ×1 Bash: sqlite3.OperationalError: no such column: bp.unit
- **U-81** ×1 Bash: sqlite3.OperationalError: no such column: candidate_title
- **U-82** ×1 Bash: sqlite3.OperationalError: no such column: canonical_en
- **U-83** ×1 Bash: sqlite3.OperationalError: no such column: canonical_term
- **U-84** ×1 Bash: sqlite3.OperationalError: no such column: conn_id
- **U-85** ×1 Bash: sqlite3.OperationalError: no such column: cross_source_reason
- **U-86** ×1 Bash: sqlite3.OperationalError: no such column: direction
- **U-87** ×1 Bash: sqlite3.OperationalError: no such column: disposition_reason
- **U-88** ×1 Bash: sqlite3.OperationalError: no such column: e.title
- **U-89** ×1 Bash: sqlite3.OperationalError: no such column: execution_id
- **U-90** ×1 Bash: sqlite3.OperationalError: no such column: f.target_type
- **U-91** ×1 Bash: sqlite3.OperationalError: no such column: icf_title
- **U-92** ×1 Bash: sqlite3.OperationalError: no such column: identity_a
- **U-93** ×1 Bash: sqlite3.OperationalError: no such column: journal
- **U-94** ×1 Bash: sqlite3.OperationalError: no such column: kind_code
- **U-95** ×1 Bash: sqlite3.OperationalError: no such column: loc_article
- **U-96** ×1 Bash: sqlite3.OperationalError: no such column: notes
- **U-97** ×1 Bash: sqlite3.OperationalError: no such column: p.session_id
- **U-98** ×1 Bash: sqlite3.OperationalError: no such column: p.canonical_name
- **U-99** ×1 Bash: sqlite3.OperationalError: no such column: p.direction
- **U-100** ×1 Bash: sqlite3.OperationalError: no such column: p.direction_of_benefit
- **U-101** ×1 Bash: sqlite3.OperationalError: no such column: p.quantity_kind_id
- **U-102** ×1 Bash: sqlite3.OperationalError: no such column: parameter_name
- **U-103** ×1 Bash: sqlite3.OperationalError: no such column: provision_id
- **U-104** ×1 Bash: sqlite3.OperationalError: no such column: quantity_kind
- **U-105** ×1 Bash: sqlite3.OperationalError: no such column: r.retired_at
- **U-106** ×1 Bash: sqlite3.OperationalError: no such column: repair_kind
- **U-107** ×1 Bash: sqlite3.OperationalError: no such column: retired_reason
- **U-108** ×1 Bash: sqlite3.OperationalError: no such column: scope_status
- **U-109** ×1 Bash: sqlite3.OperationalError: no such column: slug_type
- **U-110** ×1 Bash: sqlite3.OperationalError: no such column: source_quote
- **U-111** ×1 Bash: sqlite3.OperationalError: no such column: study_title
- **U-112** ×1 Bash: sqlite3.OperationalError: no such column: t.label
- **U-113** ×1 Bash: sqlite3.OperationalError: no such column: t.term
- **U-114** ×1 Bash: sqlite3.OperationalError: no such column: target_session
- **U-115** ×1 Bash: sqlite3.OperationalError: no such column: url
- **U-116** ×1 Bash: sqlite3.OperationalError: no such column: url_or_doi
- **U-117** ×1 Bash: sqlite3.OperationalError: no such column: x.alias_id
- **U-118** ×1 Bash: sqlite3.OperationalError: no such column: year
- **U-119** ×1 Bash: sqlite3.OperationalError: no such table: candidate_sources
- **U-120** ×1 Bash: sqlite3.OperationalError: no such table: source_population_match
- **U-121** ×1 Bash: sqlite3.OperationalError: no such table: source_slugs
- **U-122** ×1 Bash: sqlite3.OperationalError: no such table: term_observations
- **U-123** ×1 Bash: sqlite3.ProgrammingError: Cannot operate on a closed database.
- **U-124** ×1 Bash: transcripts/harness_fdceabee
- **U-125** ×1 Bash: valid
- **U-126** ×1 Bash: workflows
- **U-127** ×1 Read: File does not exist. Note: your current working directory is /home/user/guidebook.
- **U-128** ×1 WebFetch: getaddrinfo ENOTFOUND opus4.hbz-nrw.de. In this cloud session a host fails to resolve like this when it is outside the session's allowed network domains, or does not exist. If another host has failed the same way, stop t…

## 7. Log lines written after the register was last loaded

- session_2026-12-24-research-run-11-topics-en: 1 occurrence(s), 0 hand fix(es)
- session_2026-12-24-research-run-12-eu-de: 1 occurrence(s), 0 hand fix(es)
- session_2026-12-24-research-run-8-sweden: 2 occurrence(s), 0 hand fix(es)
