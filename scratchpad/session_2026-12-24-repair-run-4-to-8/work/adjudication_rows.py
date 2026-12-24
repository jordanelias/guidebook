"""The adjudicator's row decisions on the critic's findings about dd18cb7; db.py does the writing. Run on a scratch copy:
GUIDEBOOK_DB_PATH=/tmp/adj.db python3 scratchpad/session_2026-12-24-repair-run-4-to-8/work/adjudication_rows.py

One test for every row: does the source ask for the figure itself (claim), or say what another work gives, or describe
what is done (finding)? A name in brackets behind the sentence does not settle it; what the source does with it does."""
import os, subprocess, sys
assert os.environ.get("GUIDEBOOK_DB_PATH", "").startswith("/tmp/")
S = "session_2026-12-24-repair-run-4-to-8"
CLEAR = object()
IES = ("adjudicated again after pass 27, finding 588, had made this a claim because the source did not find it itself: that is not the "
       "test. PDF p. 40 suggests doubling the amounts of the IES standard, and the table (PDF p. 42) glosses the next column, not this one, "
       "as set for the needs of people with a visual impairment; the source reports this amount and does not ask for it")
CHANGES = [  # (rows, field, value, reason)
 ((907,), "figure_role", "claim", "section 14 of the report demands the 50 mm in its own words and credits nobody. That the figure is "
  "presumed to repeat the European rule (OR-19) bears on its root, which echo_of and root_type keep, not on who asks"),
 ((906,), "figure_role", "finding", "section 8.1 describes how platforms are built ('werden ... ausgeführt'); it asks for nothing"),
 ((794,), "echo_of", "the approved plan of the case described (Fallbeispiel 3)", "the text says 'gemäß freigegebener Planung' and stands in "
  "the column of what the contract agreed; DIN 18040-2 is named for the bathroom as a whole, not for this figure"),
 ((794,), "root_type", "untraced", "the plan's own basis is not stated"),
 ((794,), "root_ref_id", CLEAR, "the text does not give the figure as DIN 18040-2's"),
 ((2238, 2248), "root_type", "untraced", "back to the state run 8's adjudication left: the sentence states a need, in a paragraph "
  "that begins with the standard but does not credit this figure to it, so that it is a rule's figure is presumed, not read"),
 ((688, 852), "echo_of", CLEAR, "root_ref_id names the norm already, as on the other criteria of this catalogue; the name was a second "
  "copy in place of an extraction number"),
 ((598,), "echo_of", "DIN 4109", "PDF p. 8 says that protection against noise of building services is regulated in DIN 4109; the figure "
  "stands without a name in the guide's own table of what to provide (PDF p. 18), so it stays the guide's claim"),
 (tuple(range(1286, 1315, 2)), "figure_role", "finding", IES),
]
# REF-01058's own figures, in its conclusion: 365 and 366 were made findings (the review reports them) and nothing held these.
Q = "The ideal ambient level is 30 dBA – 35 dBA, allowing the achievement of an ideal SNR of +15 dB and the ideal reverberation time is 0.4 s – 0.6 s."
OWN = [(14, "30 to 35", "dB"), (7, "0.4 to 0.6", "s")]
def db(*a):
    r = subprocess.run([sys.executable, "scripts/db.py", *map(str, a), "--session", S], capture_output=True, text=True)
    print((r.stdout + r.stderr).strip()[-300:])
    if r.returncode: sys.exit("refused: " + " ".join(map(str, a[:6])))
for rows, field, value, why in CHANGES:
    for i in rows:
        db("amend-extraction", "--extraction-id", i, "--field", field, *(("--clear",) if value is CLEAR else ("--value", value)),
           "--reason", f"Adjudication of the critic's report, repair session: {why}")
for p, v, u in OWN:
    db("add-extraction", "--ref-id", "REF-01058", "--parameter-id", p, "--claim-type", "range", "--claimed-value", v, "--claimed-unit", u,
       "--comparator", "between", "--claim-text", Q, "--source-section", "Conclusion", "--loc-note", "PDF p.7", "--locator-scheme", "page",
       "--jurisdiction", "ZAF", "--setting", "classrooms, unoccupied" if p == 14 else "classrooms", "--extraction-method", "full-read",
       "--figure-role", "claim", "--root-type", "untraced", "--measurement-paradigm", "stated_unmeasured", "--relation", "none", "--identity", "DEAF",
       "--lens-basis", "named_in_text", "--lens-basis-text", "learners with hearing impairments",
       "--notes", "The review's own conclusion; the ambient level is A-weighted (dBA). It puts these forward as ideal for children, particularly those with sensory, language or "
       "learning impairments, and says of the guidelines it draws on that they suit learners with hearing impairments (PDF p. 5). "
       "The figures come from the reviewed guidelines and studies, not from a measurement of its own.")
