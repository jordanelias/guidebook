"""The items under "After the critic" at the end of workplan/2026-12-26-answers-into-tools/PLAN.md, one register line each."""
import subprocess, sys, os
P = "workplan/2026-12-26-answers-into-tools/PLAN.md, After the critic: "
I = [("derived-hides-rule-input", "scripts/assess/assess_cell.py", "A derived figure does not look through its inputs for one taken from a rule, so it can show its source's mark where the figure it is computed from carries the rule's (OD-180).", "The mark of a derived figure with a rule-taken input"),
("equal-evidence-split-marks", "scripts/assess/assess_cell.py", "Equal evidence gives different marks when it is split across two sources and when it stands in one.", "The mark of cells whose evidence is one source"),
("direction-ref-only-a-limit", "scripts/db.py set-parameter-direction", "--ref-id accepts a source that only sets a limit and states no direction, and `contested` from one source.", "Nothing; the run's reader checks the sentence"),
("direction-rationale-one-character", "scripts/db.py set-parameter-direction", "--our-judgment accepts a reason of one character.", "Nothing; the run writes the reason"),
("study-type-names-other-work-confirms", "scripts/assess/assess_cell.py", "A row typed as a study's own that names another work (echo_of) could confirm a rule-taken figure if a confirms edge were filed from it. Row 218 was such a row until run 21 retyped it.", "Nothing yet: no such edge is filed"),
("unsettled-origin-note-missing", "scripts/assess/assess_cell.py", "Rows 5279, 5937 and 5938 name another work, are typed as a study's own, and get no note that their origin is not settled.", "The note on answers that use those rows"),
("verified-reads-only-named-reports", "scripts/db.py amend-extraction", "The check before the verified mark reads only the reports named in --reason; a fault in a report left unnamed is not seen.", "Nothing; run 21 read every report of runs 17 to 20 before marking"),
("judged-direction-reason-copied", "scripts/assess/assess_cell.py", "The reason of a judged direction is copied into specifications.value_note, a second home for it (CLAUDE.md rule 5).", "Nothing"),
("refusal-tests-leave-copies-in-tmp", "scripts/tests/test_run_pipeline_refusals.py", "The refusal tests keep their database copies in /tmp when they fail; they filled the disk once.", "Nothing")]
for k, t, m, h in I: subprocess.run([sys.executable, os.path.dirname(__file__) + "/issue.py", k, t, P + m, "read in the plan, not met by a command", h], check=True)
