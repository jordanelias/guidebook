# Spot repairs: visual aids and wayfinding, batches 1 to 4

**Session stem:** `session_2026-12-07-visual-aids-wayfinding-spot-repair`
**Reviewer and repairer:** claude-opus-5-5. This model did not write the batches.
**Scratch database:** `/tmp/claude-0/s/212761998410/scratchpad/scratch/g10.db`, copied from `data/guidebook.db`. The canonical database was not written; its sha256 was the same before and after.
**Ledger:** `spot-repairs.jsonl`, in this folder. It holds one line per writer call, including refusals and dry-run probes. Recount the outcomes from the ledger rather than relying on a number written here.
**Not done here:** emit, migrate and commit are left to the parent.

## Repairs, by id

| id | defect (one line) | outcome |
|---|---|---|
| SR-001 | Extraction 311's locator says p.1, but the passage is on PDF page 3. A probe found that amend-extraction cannot edit locators. | REFUSED (probe); repaired by SR-006/007 |
| SR-002 | Probe with an invalid field, to read the list of fields amend-extraction allows. | NOT-REPAIRED (probe only) |
| SR-003 | REF-01051 author roles are wrong: Redaktion is stored as author, and the Swiss authors Schmidt and Buser are not credited. correct-source refuses a source with no DOI. | REFUSED-PARKED -> GAP-404 |
| SR-004 | REF-01065 has the wrong corporate author. correct-source refuses (no DOI). | REFUSED-PARKED -> existing GAP-403 |
| SR-005 | Gap filed for SR-003. | GAP-404 |
| SR-006/007 | Extraction 311 (FI, 1 mm relief) had locator p.1. It was retired and refiled as 328 at PDF page 3. | REPAIRED |
| SR-008 | English translation 273 added for row 328. | REPAIRED |
| SR-009/010 | Extraction 314 (FI, sign centre 140 cm) had locator p.5. It was retired and refiled as 329 at PDF page 13. | REPAIRED |
| SR-011 | English translation 274 added for row 329. | REPAIRED |
| SR-012..015 | Batch 4 rows 309, 310, 312 and 313 were marked full-read, but their scans are partial pre-screens. Changed to skim. | REPAIRED |
| SR-016..034 | Batch 1 rows 255-261, 264-270, 272, 273 and 275-277 had the same defect, which the pass-15 F5 repair did not reach. Changed to skim. | REPAIRED |
| SR-035..037 | REF-01067 (code), REF-01052 and REF-01054 (national frameworks) have no participants but were graded EXACT. R13 says such sources are PROXY. Added a PROXY dissent row for each; the EXACT rows still stand, so the two grades are on record as a contest. | REPAIRED (dissent) |
| SR-038 | Search 268: the Q7 prior was written in the same turn as the query, not before it, and it restates results. A note was appended. | REPAIRED (note) |
| SR-039/040 | Searches 262 and 265 were logged after the admissions and extractions that depend on them. A note was appended to each. | REPAIRED (note) |
| SR-041 | Search 250: the stored query_text dropped the double quotes that were in the query as run. A note was appended. | REPAIRED (note) |
| SR-042..049 | Batch 4 had concepts with figures but no observation: 6 in the NCC (letter spacing, word spacing, stroke thickness, lower case height, braille offset, sign edge from the architrave) and 2 in the FI brochure (670 mm knee clearance, 27 mm handrail strip). Observations 139-146 added. | REPAIRED |
| SR-050..057 | Observations 139-146 adjudicated DEFERRED, so no judgment is made here. | REPAIRED |
| SR-058 | REF-01066 problems that no writer can repair: the locators of observations 136 and 137; the lens basis of 328 and 329, which rests on page-2 words; a citation_mining_status of mined although forward mining was never done. | PARKED -> GAP-405 |
| SR-059 | The three Co-1 sources are graded EXACT although none has participants. This turns on the withheld DPO and Co-1 question. | PARKED -> GAP-406 |

## Left unrepaired, and why

- **Statements in committed records that are false:**
  - The batch-4 record says "Four parameters minted"; only three were (20 to 22).
  - The batch-4 record says the Q7 prior came "before its query", and the attestation says "the priors file preceded every query". Both are false; see SR-038.
  - The batch-4 manifest labels its retrievals "wayfinding batch 3".
  - Scans 90 to 97 store pages_read equal to pages_total under `partial`.

  Committed records, manifests and scans are immutable, so these stay as they are.
- **Order of writes in all batches:** search rows were logged after the admissions that depend on them. This cannot be undone. Notes were appended for batch 4.
- **Wrong `results_found` on searches 234 and 238 to 240:** corrections are already in the notes, and no writer sets the column.
- **Rows 286 and 288:** their claim_text has hyphens ("Leseent- fernung") that are not in the committed derived text. Fixing them means retire, refile, re-link and re-translate for a typographic difference, and the stored figure is right. Not done; flagged for the parent.
- **Parameter grain, alias grain, Co-1 tier of DPO documents, and the Danish working group:** withheld by instruction. GAP-400, GAP-398, GAP-402 and GAP-406 hold them.
- **DfT corduroy, lozenge and ladder heights, and the TEK17 contrast figures outside 12-6:** these were left out on purpose, pending grain or a fuller reading. GAP-401 and GAP-403 already record them.
- **Translation review:** none of the translations in scope is reviewed. Reviewing them was not part of this repair.
