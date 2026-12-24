"""What was done with each sustained finding of pass 24. Resumable: finding_ids.json."""
from lib import *
r = Run("finding_ids"); M = "scripts/migrations/data_20261224014147_2026-12-24-research-run-3-parameter.sql"
D = {493: "The facts are sustained and corrected where a row can hold them: each setting names the speaker, Inclusion Handicap is credited as a contributor, GAP-712 gives the authors and drops the wrong test. That the annexed statement be admitted as a source of its own, and judged for Co-1 there, is left to a later run: this one was told to admit at most three.",
     494: "The German carries both readings, and the critic of run 2 with this run's instructions had asked for the refiling. It stands until the curation of the two parameters; the objection is set out in a gap of its own.",
     506: "The paper is peer-reviewed and tested nothing with people; no held evidence type describes that, and what makes a source grey is with the owner. The type stands, and the source's notes say what the paper is."}
P = {500: "Ten statements were added. Not taken up, as they concern operation or vehicles and no parameter or provision held: the longer stop of 30 to 40 seconds, tram stops at 70 per mille, and the tolerances of sliding steps.",
     504: "The limit of three sources came from this run's instructions, and GAP-711 now says so; the German leads are named there in order. Two candidates of other countries were moved from out of scope to rehome.",
     505: "The two absences are classed as the wrong index, and the note on the refusals tells how they came about. That each query hangs on one word is the stopping rule's own demand; it is filed as a gap about the tool.",
     512: "The title is complete. That Muser wrote the annex and that the office commissioned the report cannot be told apart in the held columns; the session record says it.",
     513: "Harm marks were added to 913, 914 and 937 to 939 in their new form. Row 901 states a limit set by the office, not a failure, and stays unmarked.",
     515: "The word's observation in REF-01126 now names path slope; four directions that no source states were unset, and thirteen recollections are no longer called observations."}
for f in (495, 496, 497, 498, 499, 500, 501, 504, 505, 508, 509, 512, 513, 515, 519): r(str(f), "dispose-adversarial-finding", "--finding-id", f, "--disposition", "REPAIRED", "--ref", M, *(["--reason", P[f]] if f in P else []))
for f, why in D.items(): r(str(f), "dispose-adversarial-finding", "--finding-id", f, "--disposition", "PROVISIONAL-DISPUTED", "--reason", why)
r("close", "close-adversarial-pass", "--pass-id", 24)
r.end()
