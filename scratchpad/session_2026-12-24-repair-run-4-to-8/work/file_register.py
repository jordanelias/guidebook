"""Record the critic's pass, dispose of each finding as the adjudicator decided (qc-report.md), and file the register. Scratch copy only."""
import os, sys, sqlite3
sys.path.insert(0, "scripts")
assert os.environ.get("GUIDEBOOK_DB_PATH", "").startswith("/tmp/")
import db
S = "session_2026-12-24-repair-run-4-to-8"; TOOL = sys.argv[1]; MIG = sys.argv[2]
T = "transcripts/harness_1a8664df/"
ids = db.record_adversarial_pass(S, "dd18cb7", T + "subagents/2026-12-24T15-56-41_other_aeea93a7.jsonl", T + "main.jsonl", S)["finding_ids"]
CODE = f"Right in whole or part, and answered in code or a document, not in a row (commit {TOOL[:7]}): "
D = {1: "Right that parameter 66 now rests on a study whose 3 percent is DIN's. The engine always weighed a taken-over norm at the source's tier; which grade it should show is the owner's (OD-180). The skill's wording is corrected.",
 3: CODE + "a reported rule gives no direction, at any tier; the half that stopped it from confirming is taken out, as no ruling settles it.",
 7: "Right: the count held only for the fields compared. The full comparison is in qc-report.md of the session folder.",
 9: CODE + "a blank value is refused. The rest is no weaker than add-extraction, which does not check either field against the text.",
 10: CODE + "a harm flag can only be raised.", 11: CODE + "the old value of every other cell is kept in a rewritten note.",
 12: CODE + "the paragraph on reported figures is rewritten.", 13: CODE + "only the two forms held rows use are read as one length.",
 14: CODE + "the empty battery and the CI job are removed; the specification of 2026-09-10 is a dated record."}
for n, why in D.items(): db.dispose_adversarial_finding(ids[n - 1], "PROVISIONAL-DISPUTED", None, S, reason=why)
db.dispose_adversarial_finding(ids[1], "REJECTED", None, S, reason="The authors ask for these figures themselves: section 6.2 (PDF p. 90) says the criteria are to be met. The IES column of REF-01139 is one its authors do not ask for (PDF p. 40).")
for n in (5, 6, 8, 15): db.dispose_adversarial_finding(ids[n - 1], "REPAIRED", MIG, S)
print(db.load_issues(f"scratchpad/{S}", S))
for g in "477 690 731 761 798 815 820 840 841 842 843 855 856 857 669 670 706 816 819 825 869 871 873 874".split():
    db.close_gap(f"GAP-{g}", "CLOSED-FIXED", TOOL, S, resolution_kind="commit")
db.close_gap("GAP-864", "CLOSED-FIXED", "Every claim of a tier 1 to 3 source that named another work, pointed at one or named no origin was held against the saved text. Those that only report were made findings naming the work; those the source asks for itself stay claims, with the norm named. Row by row: work/repair_repeats.py and work/adjudication_rows.py in this session's folder.", S, resolution_kind="reason")
for g, n in (("GAP-872", "ANSWERED IN PART. A finding that only repeats a rule (echo_of set, root_type committee_assertion) no longer gives direction (rule version pilot-10). OPEN: a claim that takes a rule's figure over as the source's own demand is weighed at the source's tier; no ruling says which grade it shows. OD-180, drafted in scratchpad/session_2026-12-24-repair-run-4-to-8/qc-report.md. Until answered nothing is changed."),
 ("GAP-522", "The lengths written the French way (1m30, 1 M 05), about half of these refusals, are read as one number now. The rest are right refusals."),
 ("GAP-818", "The note can be corrected by db.py correct-cell --table search_candidates; the verb still writes the sentence for a candidate not read."),
 ("GAP-087", "Now correctable: a figure's section, a candidate's harm flag (raising only), locator status and note, a reading's note, a link's reason. Not: a filled setting (OR-3), the numbered locator fields, a candidate's title."),
 ("GAP-528", "Left open on purpose: OR-3 lets only an empty setting be filled in place, so a verb that corrects a filled one would go past the ruling."),
 ("GAP-752", "REF-01058's text (64733e84e350ad6d) is registered under its own number since 2026-12-24. Seven other sources of that session are not.")):
    db.amend_gap(g, n, S)
db.close_gap("GAP-878", "CLOSED-INVALID", "Not a fault of the writer: the held text was logged under another source's number (GAP-752), so the words could not be found for this one.", S, resolution_kind="reason")
db.close_gap("GAP-879", "CLOSED-INVALID", "Not a fault: the refusal was right and the call was corrected.", S, resolution_kind="reason")
