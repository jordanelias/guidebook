Research run 27. Rows and records only: no code, schema or check changes. It stands on #344, #346, #347, #349, #351 and #352, which are to be merged first. Main is taken in.

**Searched**
- Eight searches in Dutch for Belgium, all before anything was admitted: four for disabled people's own work, one each for reviews, evidence-based standards, occupational therapists' work and the rules.
- No text by Flemish disabled people with measures for buildings could be read: two leads answered 404.

**Read whole**
- REF-00995: the Flemish accessibility rule of 2009 with the government's report on it. Held before for one article only.
- REF-01252, newly admitted, tier 5: the Brussels frame of reference for adapted homes (December 2025). Four wheelchair users are named in it and credited; what they did is not said.
- REF-01253, newly admitted, tier 5: a sheet of the Flemish agency on Changing Places toilets (August 2025).
- REF-01002, the queue's first source, cannot be had from anywhere. It now says so in the field the queue reads, and has left the list.

**What it adds**
- Reasons behind the rules: a ramp alone shuts out people with balance disorders or a hip prosthesis; rails on both sides for people paralysed on one; a rail that starts early so that blind people notice the ramp; toilet doors that open outwards so that help can get in.
- Where rules fall short: a lift of 140 by 110 cm does not let a wheelchair turn; Flanders left out light signals for deaf people because a plan does not show them; no Belgian rule asks for a Changing Places toilet.
- Belgium still asks for 150 cm to turn a wheelchair and names no study (GAP-1248). The answer shown here is 1800 mm.

**Answers.** All 23 live answers on ramp slope, turning circle, door width and threshold height were worked out again. **No shown value, mark, state or note differs.** No `same_case_as` was recorded: the new figures that ask for more are for entrance doors and a shower tray, and carry that condition.

**Rule R1** was kept and its check passes. No exemption was written.

**Checks on the work.** Every row was read by an instance that had not written it; none of this run's rows is left preliminary. One critic of another model (pass 55) read value session 2's repairs and this run. Of its thirteen findings the adjudicator
- accepted ten. The gravest: ten live answers had not been worked out again, two new sources did not say that they have no DOI (both had turned blocking checks red in the first migration), and one American study was named as the ground for 45 figures it says nothing about;
- rejected two, and disputed one: tying the 900 mm to toilet doors would make the answer 860 mm.

**Value session 2's repairs** hold but for a German setting and a question on thresholds, both mended. After that, two questions on thresholds were reworded to say that the American 13 mm needs a bevelled edge; the new words were not read again. **Run 26's repairs:** the critic did not reach them; the adjudicator read every change to an existing row, found no fault, and only counted the new rows.

**By hand,** logged cell by cell: six cells. Four are the mark that an answer rests on an unverified source (GAP-1144), two of them on live answers; two are the title and pages of REF-00995.

**Coverage** (`work/coverage.txt` holds the three reads whole)
1. Groups with no figure against any quantity: SCI, MH, MS, EPI, ALL, DEAFBLIND, BRAIN, COM, MOVE, VES; needs A-CALM, A-LOWLOAD, A-NOSPEECH, A-TRIGGER.
2. Figures with a live link: 6390; with identity links only: 77; filed only to a parent code: 0.
3. Phrases of these sources with no quantity: "versmalling", "helling van 2 % in de richting dwars op de normale looprichting", "sanitair blok", "holle hoek", "lavabo", "Japans WC".

Figures and statements without a group: 73, by the command in `research-run.md` step 5. None is of this run.

**Not done**
- The design guide of the Belgian collective CAWaB (165 pages) is staged as first to read for Belgium; it suits the reading run that comes next.
- Measures that no quantity holds stand in GAP-1247.

**Registered, not patched**
- **GAP-1254: the text tool cuts a web page short at a bare "smaller than" sign and does not warn.** It lost about 34,700 characters here. Whether pages read earlier lost text the same way was not checked.
- GAP-1255 (which answers must be worked out again), GAP-1256 (no verb for a title without a DOI), GAP-1257 (a correction is written into the reason it corrects).

**Questions for the owner:** none.

**Next in the queue:** REF-01004 to clear, then circulation, and stairs, ramps and thresholds, in Dutch. Run 28 is a reading run.

**Test suites.** Every blocking check of the diff-scoped gate passes. The gate runs one check after another and was not yet through when this was opened; the blocking checks still in its queue were run by themselves. The advisory tests of the tools that it had not reached are left to CI: this change touches no tool.
Ten advisory or informational checks are red: `scan_debt`, `verified_scan_integrity`, `citation_mining_backlog_t2`, `author_fidelity`, `skill_vocabulary_audit`, `retired_vocabulary`, `test_run_pipeline_refusals`, `derivation_handshake_integrity`, `code_value_identity_audit`, `translation_pointer_audit`. All ten were red on run 25's or run 26's branch too. `verified_scan_integrity` and `author_fidelity` name none of this run's sources; the others were not looked through line by line. `derivation_handshake_integrity` names the two ramp answers whose mark was emptied by hand (GAP-1144). The cause of `test_run_pipeline_refusals` was not traced.

The record is `sessions/session_2026-12-26-research-run-27-bel-nl.md`.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01Ub36iMFrsMFSZjHrW69sEB
