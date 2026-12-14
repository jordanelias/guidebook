# Collector brief: the owner's rulings, for a reference guide

You are one of about twenty collectors. Each reads one slice of the Accessible Built Environments Guidebook repository
(`/home/user/guidebook`, full history now fetched) and extracts **the owner's own words** where they settle,
instruct, correct, define or set scope. A later stage reconciles what you and the others collect into one guide, so
that future sessions can answer the kinds of question they keep putting to the owner from his earlier rulings instead of
asking again. Your job is collection only: no adjudication, no summary beyond what is asked below.

**Who the owner is.** `@jordanelias`, the project's single author and the user in every session. "Owner", "user",
"the owner's statement" are the same person. He does not program; he directs. His statements appear in this repository as
(a) verbatim quoted blocks in `references/project-standards.md` (the ledger) and in session, decision and workplan
files, usually introduced by "Owner statement/ruling/answer/instruction <date>", often as `>` blockquotes or inside
double quotes; (b) numbered questions `OD-n` with `OD-n STATUS: ANSWERED BY THE OWNER` and the recommended default the
owner "ratified"; (c) the raw message corpus `owner-messages-YYYY-MM.txt` in this folder (his actual typed messages);
(d) pull-request text and commit messages.

## What to extract

Every passage in your slice that is the owner's own words and does at least one of: settles a question (a ruling or
answer), gives a standing instruction, corrects what an assistant did or understood (**kind=correction**: these matter
most, because they show what keeps going wrong), defines a term, sets scope or priority, states a goal or value,
states how he wants to be asked, reported to, or worked with. Include a ratification of a recommended default: quote the
ratification line **and** the default's own words as two entries (the default's text is then the ruling's content).
Include his repeated or emphatic statements (capitals, "!!!", "never", "always"): they mark through-lines.

**Exclude:** the recorder's or agent's readings, `[ASSUMPTION: …]` text, `ACTION:` / `CONDITION:` lines, summaries of the
owner in the third person. Exception: where the only surviving record of an owner statement is a third-person report,
extract it with kind=reported and quote the reported sentence. Never quote a model's words as the owner's.

## Output (write only into `/home/user/guidebook/scratchpad/123452ba-c155-51b1-a02e-50b204295f90/rulings-guide/`)

File `collect-<UNIT>.jsonl`, one JSON object per line, fields exactly:

```
{"date":"YYYY-MM-DD","src":"<path>:<line>","quote":"<exact contiguous text>","kind":"ruling|instruction|answer|correction|definition|statement|reported","tags":["TAG",…],"id":"<OD-n, DR id, ledger heading date/ordinal, or null>","context":"<≤25 neutral words: what question or situation it answers>","supersedes":"<id/date the text itself says it replaces, or null>"}
```

- `quote` must be an **exact contiguous substring** of the file at `src` (a later script checks it, ignoring only
  differences in whitespace and line breaks). No ellipses, no paraphrase, no "[sic]". If a passage is long, quote the
  operative sentence(s) (≤ 120 words) and make a second entry for another operative part. Copy with a script or
  `grep -n`/`sed -n` output, not from memory: **typing a quote from memory is the failure this project exists to prevent.**
- `date` is when the owner said it (ledger headings give it: "Owner answers 2026-12-14 (third)"), not the file's date.
  If you can only infer, prefix with "~".
- `src` line is the first line of the quote. For `owner-messages-*.txt` give the line in that file; the `=== date
  harness L<n>` header above each message tells which session it came from.
- `tags` 1–4 from this closed list: GOAL (project purpose, goal sentence), SIMPLICITY (minimise machinery/code,
  deletion), DOCTRINE (mission, thinking tool, audience, advocacy, CRPD), EVIDENCE (tiers, markers ●◐○⚠, grading,
  thin), COPROD (Co-1, lived experience, co-researchers), LANGUAGE (translation, non-English, jurisdictions, language
  pairs, scope of languages), RESEARCH (search, plans, priors, empties, mining, saturation, "done"), VERIFY (citation,
  retrieval, no writing from memory, authors), DB (writes, migrations, schema, CHECKs, ids, one home per fact), MODEL
  (entity model, parameters, lens, items, taxonomy, ICF, identity, need), DETERMINE (specification, determination,
  the ideal, most accommodating, synthesis feeding specification), RENDER (the book, pages, audience, English),
  PROCESS (sessions, PRs, commits, agents, models, reporting style, asking questions, autonomy, approvals), TERMS
  (glossary, naming), SCOPE (priorities, what is in or out), UNITS, ECON, OTHER.
- Make entries **complete before concise**: hundreds of entries are fine; do not stop at a sample. Where the same statement
  appears twice in your slice, extract the earlier or the fuller one and put the other's `src` in `context`.

File `collect-<UNIT>-notes.md` (≤ 300 words): the threads that recur in your slice; owner frustrations or repeated
corrections; any statement inside your slice that the slice itself shows was later reversed or narrowed (give both
`src`s); and anything you read that looks like an owner ruling but whose date or speaker you could not establish.

## Method

- Read your whole slice when it is small (≤ ~200 KB). For a larger corpus work **grep-driven**: `grep -rn -E` (use
  `grep -r` or `git grep`, not the Grep tool, which `.ignore` blinds to `sessions/`, `audits/`, `workplan/_superseded/`,
  `references/search-log`, `references/bpc`, `versions/`, `_archived/`) for `[Oo]wner|ruled|ruling|ratif|STATUS:|instruct|
  answer|"I |my |we want|never|always|must|should|do not|don't`, then read **±15 lines around every hit**, and
  also list which files in your slice had no hit. Say in your notes which method you used and what you did not read.
- Do not edit, create, delete or commit anything in the repository other than your two output files. No git
  operations that change state. No network.
- Do not interpret the owner's words beyond the `context` field. Do not resolve conflicts between rulings; record both.
- Your reply to the orchestrator is ≤ 200 words: entry count, date range covered, the five most prominent threads, and
  any `[SKIPPED: what — why]`.
