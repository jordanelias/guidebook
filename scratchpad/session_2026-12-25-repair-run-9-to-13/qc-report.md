# Adjudication of the critic's findings, repair session of 25 December 2026

Written by an Opus instance that wrote none of the work it judges. Of the critic's twelve findings, seven are accepted, two accepted in part, two
disputed, and one is true but already on the list of open work. No question for the owner comes out of it. The code repairs are commit bb79b11; the row repairs are made by `work/adjudicate.py` and
reach the database with the session's next migration.

| Finding | Decision | What was done |
|---|---|---|
| 1. A figure could be marked "verified" by naming any file that held its number | Accepted | The file must now be a reader's report that says this figure is right. A report that says it is wrong no longer counts. |
| 2. Figures the second reader called wrong stood as verified | Accepted | Six figures are now recorded as something the source asks for itself, as the reader said (18, 26, 29, 33, 35, 458). Three harms are marked (39, 43, 456). Every other faulted figure that was verified was read again against its source. |
| 3. The new command can rewrite the setting of a figure (where and when it holds) | Accepted in part | The command stays. The owner settled this on 20 November 2026: "Yes, you can correct in place" (GAP-368), later than the ruling the critic relies on. What was missing is added: a verified figure whose setting changes must be read again. |
| 4. Rewriting a note could erase its history | Accepted | The command refuses a new note that leaves out a dated line of the old one. |
| 5 and 6. 138 figures were missing from the list of unread ones | Accepted | Two more readers read them. The session puts their corrections in. The wrong statements in the register and in the script are corrected. |
| 7. A check on closed research questions looked at one kind only | Accepted in part | It now also covers any question that a recorded search was run to close. The example the critic gives was closed by reading a source already held, so it owes no search record. |
| 8. A check on corrected titles could no longer fail | Accepted | Deleted. Nothing in the project writes a state it could catch. |
| 9. Five texts were changed by hand | Disputed | They were our own wording and said more than the quotes beside them. The owner's answer under 3 covers this. All five were compared with their quotes again and are right. |
| 10. Eight figures still stand under a subject they do not state | Not changed | True and already on the list of open work (GAP-968). None supplies a value to the book meanwhile. |
| 11. A check passes on rows that cannot fail | Disputed | It says itself that its second half has nothing to examine yet. An outdated paragraph in it is removed. |
| 12. Counts typed by hand | Accepted | Taken out of the register entry. |

## What I checked myself

- 51 figures against the source texts, two drawings and one page picture: all verified figures a reader had faulted and the fourteen similar ones the session had
  changed with them. 48 of these answers rest on the row as the session left it; for 18, 26 and 458 I first put in the second reader's own correction.
  The list with pages is `work/read_G_out.json`. All 51 are right as they now stand.
- Two more (2714 and 2715, floor space before a shower) left out an exception that neither the writer nor the reader had named: a washbasin may stand on one
  side of that space. I added it. Because the words are mine, both are preliminary until another reader confirms them.
- One correction of a reader is not taken: 2727 says how much more children need "up to"; written as an upper limit it would read as a level not to be passed.
- The six added links to groups of people: each rests on words that name or bear out the group. The six harm marks: each source says that the thing hurts or fails people.
- The gaps closed as solved: each named fault is dealt with. The two on notes (GAP-966, GAP-967) are solved for the note itself; a dated line in it is never changed, only
  followed by a correction.
- Migration 181 (milliseconds): the factor is right, and a figure in milliseconds is accepted.
- The later test of titles and years was tried on the source that had failed wrongly (REF-01186): it passes, on the years and subtitle its record gives.

## What is left

- The answers of readers E and F, for the session to apply. A figure corrected from a reader's answer goes back to preliminary. It becomes verified when a reader who did
  not write the correction has read it as it stands: E can read the ones F corrected, and F the ones E corrected.
- 2714 and 2715 belong in that same round.
- Figures marked "reviewed" were corrected in the readers' own words and were not read a second time; the mark claims no more than that.
- A report stays valid after a figure changes, so a careless session could name an old one. Nothing stops that but the instruction in `research-run.md`.
