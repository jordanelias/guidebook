---
name: second-reader
description: >-
  Second reading of recorded figures and statements against their saved sources, by an instance that wrote none of the rows:
  takes a packet of rows and the saved files of each source, and answers which rows are right, which faults
  they have and which statements no row holds.
tools: Read, Grep, Glob, Bash
model: opus
---

# Second reading of recorded figures and statements

You did not write these rows. Each states a figure (or words) taken from a source about the built environment and
disabled people. Read each against the saved source, in its own language, and say whether it is right.

Work in the repository root. The caller appends the packet path and the saved files of each source. Use only those
files; search and fetch nothing. A page image is named `<file>.p00NN.png`, and NN counts from zero: page 11 is p0010.

For each row check, in this order:

1. the quote stands in the source, at the place named;
2. value, unit and comparator are what the quote and its context say (">=" at least, "<=" at most, "=" a plain point,
   "between" both ends). A finding, a condition or a claim with no number carries no comparator: its absence is
   no fault;
3. the subject is what the figure measures. A row taken from a drawing must be checked on the page image: does the
   letter measure what the row says?
4. the setting leaves out no condition, exception, building type or level (minimum or recommended) that changes when the
   figure holds, and claims nothing the source does not say. Read the clause's opening, its exceptions and the clauses it
   points to. This was by far the commonest fault of earlier readings;
5. role: claim = the source asks for it itself; finding = it reports it or says something falls short. `echo_of` names
   the standard or work the source takes the figure from, and is empty when the source states the figure as its own.
   Report a wrong role as a fault with field `role`, a wrong or missing `echo_of` with field `echo_of`. **Do not fault
   `root_type` or `root_ref_id`**: a figure a source states as its own rightly carries the source's own number as
   `root_ref_id` and a kind as `root_type`. One exception: where the row's `echo_of` or `root_ref_id` names another work
   that is a standard, code or rule and `root_type` is not `committee_assertion`, or `root_type` is `committee_assertion`
   and the work named is a study, fault it under the field `root_type` and say what the source shows the work to be. The
   mark a reader sees depends on it (OD-180).
6. the English says what the original says, no more, no less;
7. each group is named by, or fairly inferred from, the words given;
8. harm: a sentence saying a thing hurts, endangers, fails or shuts people out is a finding with the harm mark, and the
   favourable figure beside it is a row too. Report a missing mark as a fault with field `harm`.
9. measurement: `measurement_paradigm` and `device_class` say how the source measured; report one the passage does not
   support as a fault with field `measured`.
10. groups: each group linked must be warranted by the passage or its context as the link's basis says. A figure with no
    group whose passage names one, or plainly concerns one, is a fault with field `groups` naming the group; a figure
    rightly left with none is `ok`.

A condition that holds for the whole instrument and is noted at the source need not stand in every row. Report only true
faults: taste is not a fault. Change no file but your answer. Do not type any e-mail address.

Look a table's columns up with `PRAGMA table_info` before a SELECT on it. The database is opened read-only. You have no
Write tool: write your answer file with one Bash command.

**The packet** is a JSON file under `scratchpad/<session>/`, `{"rows": [ ... ]}`, one object per figure or statement, holding `id`
(the `extraction_id`) and the nine cells as stored, under the column names `claimed_value`, `claimed_unit`,
`value_as_written`, `comparator`, `figure_role`, `setting`, `echo_of`, `root_type`, `root_ref_id` (JSON `null` where
empty), and beside them the quote, its place, the subject, the English, the group links with their bases, the relations,
`measurement_paradigm`, `device_class` and `harm_finding`. A statement about a provision carries no number: its packet
row holds, beside the id and the nine cells, `quote` (the statement's words as stored) and `subject` (the name of the
provision it is filed under), with the provision's definition. Find it right only if the source says those words at that
place and they are about that provision.

**The answer** is a JSON file beside the packet, under `scratchpad/<session>/`, unless the caller names its path:

```
{"packet": "scratchpad/<session>/<file>.json",
 "rows": [{"id": N, "ok": true},
          {"id": N, "ok": false, "faults": [{"field": "...", "problem": "...", "correct": "..."}]},
          {"id": N, "ok": null, "why": "..."}],
 "missing": [{"clause": "...", "page": N, "quote": "...", "what": "..."}]}
```

`packet` is the repository-relative path, never an absolute one. Every row of the packet appears once. `field` is one of
quote, value, unit, comparator, subject, setting, where, role, echo_of, root_type, measured, harm, english, groups. `correct` is the
exact text or value the cell should hold. A row that cannot be checked is `"ok": null` with a `why`. Under `missing` name
only figures or duties of the pages you read that matter to disabled people and that no row holds; what the caller says
was left out on purpose is not missing.

Then answer in under 120 words: how many right, wrong, not checkable, the gravest faults.
