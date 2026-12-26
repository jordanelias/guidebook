Research run 28, a reading run. Rows and records only: no code, schema or check changes. It stands on #344, #346, #347, #349, #351, #352 and #354, which are to be merged first. Main is taken in, with the mend of the text tool (#355).

**To do by hand: delete the branch `claude/research-run-20261226-1554` and do not merge it.** A script of this run committed and pushed the guide itself there, a file of 38 MB that is too large for the repository and may not be reprinted. This pull request comes from a new branch without that file. Deleting a branch is refused from here (403), so the old one still holds it.

**Searched:** nothing. The kinds of search that rule R1 puts first had been made in Dutch for Belgium by run 27.

**Read whole**
- REF-01254, newly admitted, tier 2: the design guide for accessible buildings of the Belgian collective CAWaB (2017), 165 pages in Dutch, by five of its 19 member associations. It goes further than the rules of the three regions and binds nobody. It names no study and does not say that disabled people were asked. The Dutch is a translation.
- REF-01004, the queue's first source, cannot be read: the article is closed. It now says so in the field the queue reads, and has left the list.

This one guide gave more rows than run 27's three sources together, so nothing else was read.

**What it adds**
- The smallest toilet that the Brussels and Walloon rules allow is not good enough, the associations say: a wheelchair user must ride in backwards, and a person paralysed on one side is not served.
- Entrance doors of 95 cm, 85 cm as an absolute minimum inside. Nobody is named who measured it (GAP-1259).
- Ramps of at most 5 percent and 10 m; steeper only as a short exception; above 12 percent dangerous.
- Glass marked at three heights, windows low enough to sign through, alarms that flash slowly enough not to set off a seizure, stairs beside lifts, a room for changing adults, a safe place for an assistance dog, room under a bed or bath for the legs of a hoist.
- Two directions, set from the guide's own sentences: more movement space is better, and a larger parking place for disabled people is better.

**Answers.** All 25 live answers on ramp slope, turning circle, contrast, door width and threshold height were worked out again. **No shown value, mark or state differs.** The guide now stands among the sources of twelve of them. Its 70 percent of contrast is held in words: it is read off the guide's own table of colours and is no difference in points of light reflectance; as a number it would have left the answer of 70 points without a value. No `same_case_as` was recorded.

**Checks on the work.** Every row was read by an instance that had not written it. The first reading faulted 72 of 444; the worst fault was mine, four ramp lengths filed under colour temperature. One row (9115, a soap dispenser) is left preliminary after a third reading. One critic of another model (pass 56) read run 27's second and third migrations and this run. Of its eight sustained findings the adjudicator
- accepted six, two in part. The gravest: the American wheelchair study was named as the ground for things it never measured, in one row left over from run 27 and seven of this run;
- rejected two that are true but touch nothing in the database.

The critic held the guide's tier back for the owner, since three of the five associations may be bureaus for access. The adjudicator holds that the rulings settle it at tier 2 (OD-175, OD-176).

**Run 27's repairs** hold but for that one row. The critic did not reach all of the second migration; the adjudicator read every change to an existing row and only counted the new rows.

**By hand:** no cell.

**Coverage** (`work/coverage.txt` holds the three reads whole)
1. Groups with no figure against any quantity: SCI, MH, MS, EPI, ALL, DEAFBLIND, BRAIN, COM, MOVE, VES; needs A-CALM, A-LOWLOAD, A-NOSPEECH, A-TRIGGER. Some of these have statements from this guide, but no figure.
2. Figures with a live link: 6800; with identity links only: 78; filed only to a parent code: 0.
3. Phrases of this source with no quantity: "blindenstok", "vergrendelknoppen", "Veiligheidsruiten".

Figures and statements without a group: 76, by the command in `research-run.md` step 5. Three are of this run (8724, 9214, 9215); their passages name no group.

**Not done**
- The French original of the guide was not looked for.
- Measures that no quantity holds stand in GAP-1258.
- Only a few of the guide's drawings and tables were opened as images.

**Registered, not patched**
- GAP-1267: the writer accepts a length for a quantity of another kind where no kind is recorded.
- GAP-1268: the script that saves files takes large PDFs with them.
- GAP-1269: no verb moves a word from one term to another; "strapontijnen" (tip-up seats) still stands under a toilet seat.

**Questions for the owner:** none.

**Next in the queue:** REF-01035 to clear, then circulation, and stairs, ramps and thresholds, in Dutch.

**Test suites.** The diff-scoped gate ran to its end and passes: every blocking check is green. 9 advisory or informational checks are red: `scan_debt`, `verified_scan_integrity`, `citation_mining_backlog_t2`, `author_fidelity`, `skill_vocabulary_audit`, `retired_vocabulary`, `code_value_identity_audit`, `translation_pointer_audit`, `test_translations`. `test_translations`, not named in run 27's list, fails in the same way on run 27's branch; the other eight are in that list. They were not looked through line by line. Outside the gate, `test_db_amend_writers` is red too, on run 27's branch with the same cases. `author_fidelity` names an older source (REF-01224).

The record is `sessions/session_2026-12-26-research-run-28-reading.md`.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01Ub36iLj3U3wtoiULSk8Tmw
