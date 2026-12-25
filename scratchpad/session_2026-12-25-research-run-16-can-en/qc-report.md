# Quality control of research run 16 (Canada, in English)

**Verdict: fit to merge after one more reading.** Another instance must read the 17 rows in `work/qc_rows.json`. No false figure was found. What was wrong is attribution, and what the rows let deafblind people be thought to have been given.

All corrections are in `work/qc_apply.py` and were made on the scratch copy only; the last run had no failures. Two cells were changed by hand (`spot-repairs.jsonl`).

## The critic's points

| Point | Finding | Decision | What was done |
|---|---|---|---|
| 1. Year of the lead REF-01217 | 863 | Accepted | The British guidance gives no year for Inclusive Mobility. The year is emptied, by hand, since no verb reaches it. |
| 2. Figures at second hand | 868, 869 | Accepted for 5278 and 5282; disputed for 5279, 5280, 5281, 5263 | The 50 dB is a level that a study advises, not one it measured: 5278 is now untraced, like 5282, and its setting says so. Rows 5278, 5279 and 5282 name the same three works. The other rows report results of studies, and by the project's rule such a row keeps the study's own type; they now name our leads. None of them counts as an independent origin. |
| 3a. The French order is not in the repository | 862 | Disputed | Such files are left out on purpose; the log holds address, size and checksum. Two instances of run 15 read the order and agree. I could not fetch it again. |
| 3b. Row 5053 contradicts itself | 877 | Accepted | The order is taken out of the row: the sheet names no rule, and the order's clause is about slopes, not stairs. |
| 4. Reference list of REF-01070 | 879 | Accepted | I read the list (10 entries) and recorded it. |
| 5. Row 5152 | 864 | In part | The depth of 2400 mm has its own row (5333). Row 5152 stands: drawing 27 confirms it, and the misprint is already told in its setting and in GAP-1007. |
| 6. Figures with no cell of their own | 865 | In part | GAP-1006 now names the 33 mm and the 50 mm of figure 2. The others already stood in words or in a gap. The 25 mm is the width of the stud at its foot, not at its top as the critic says. |
| 7. Row 5205 without its speaker | 866 | Accepted | Written again as 5329. |
| 8. Count of candidates | none | Nothing to correct | The brief's wording only. |

## What I found besides

1. **Touch, for deafblind people (the gravest).** Thirteen rows of REF-01214 on light alarms, screens, text messages, wireless networks and signing in public were tied to the need for touch. The report says nothing of touch there. A reader could have taken a light alarm as an answer for a deafblind person who relies on touch. The thirteen ties are withdrawn; deafblind people stay named as a group. GAP-1011 now says that some of them were interviewed by tactile signing, yet that the report asks for no alarm or message that can be felt.
2. **Two accounts of emergencies had no row:** a lockdown at the House of Commons with no information for a deaf person (5334), and police orders given by voice alone at a shooting (5335).
3. **Three more quotes broke off before the number of the participant** (5202, 5248, 5317). Written again as 5330, 5331, 5332.
4. **Three rows on layout, corners and ceilings** (5287 to 5289) said in their setting, but not in the cell for it, that they come from guidelines for autistic people. Filled in.
5. **CON-0069 and CONF-0009 each left out a depth of 400 mm** that the British guidance allows: at steps that people must turn to meet, and at a crossing set back into a side street. Added.

## What I checked

- **Rows against the texts:** the rows on 15 pages of REF-01070, all rows of REF-01214 (pages 25 to 33), and the rows of REF-01215 from sections 5.2, 5.3 and 6. Well over 30. The tables of participants' words in REF-01215 I read as rows only; for them I rely on the two readers and on the critic's comparison of every quote.
- **Grades.** REF-01214 as co-produced (Co-1) holds: the report calls itself Deaf-led and Deaf-produced, deaf interviewers held the interviews, and the team is credited by name. REF-01215 at tier 3, clinical, lower control holds: five people, no measurement, no participant among the authors.
- **CONF-0003, the other connections, the new gaps, terms and other names:** nothing further to correct.
- **The readers' lists of what was missing:** the items that matter are held. Video interpreting in all federal places (REF-01214, p. 32) and trained staff at reception (REF-01215, p. 16) are services, not buildings, and are left out; the scan note says so for REF-01214 only.
- **The search for deafblind people (584):** I read its ten titles. None is by or about them; "thin, not absent" is fair.

## Left open

- **For the owner:** nothing.
- **For the tooling:** no verb corrects the year or note of a lead (`lead-year-has-no-verb` in `issues.jsonl`).
- **Rows on a provision stay preliminary** whatever is done, as no verb can mark them read.
- **Not read by anyone here:** the noise studies behind the 50 and 69 dB. Until they are, neither level should carry a determination.
- **Three refusals in the log** (04:28) are my own trials of what the verbs allow; nothing hangs on them.
