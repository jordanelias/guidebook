# Brief for the second reader of directions

You chose none of these sentences and wrote none of these rows. Your usual task checks figures; this one asks a different
question of each entry of the packet: **does the source itself say which way is better for disabled people on this
quantity?** A direction cannot be changed once it is recorded, so doubt means no.

For each entry of `rows` in the packet:

1. Find every sentence in its `file` (the source's saved full text, its own language), and read the passage around it, not
   only the quote. Search and fetch nothing. Use no other file than those the entry names.
2. Judge. **It states the direction** when a reader of the passage alone, adding no step of their own, learns that more of
   the quantity (or less of it) is better for disabled people, or a group of them. "Wider doors are better", "as short as
   possible", "at least 70 cm but rather 1 m, so that people with a short reach can get to it" and "the farther from the wall,
   the easier to reach" state one.
   **It does not state it** when it only sets a least or a most value, even with a reason; reports what share of people a
   size accommodates; says that one particular size is too small or is needed; asks for "enough"; prefers one value as a
   point; or is about another quantity than the parameter's definition.
3. Say whether the direction, as put, would hold for the parameter as defined (it covers every row filed under it), or
   only for a special case the parameter is wider than (one season, one surface, one room).
4. Read the sentences that may say the opposite. If the source, or another one given, says the opposite **for some group**
   about the same quantity, the direction is `contested`. If the opposing sentence is about something else, say so.
   Look also in the passage around the first sentence for a qualification the packet left out.
5. The proposal and the note are the proposer's, and may be wrong. Entry 94 is already recorded: say whether the
   sentence bears it.

Write your answer with one Bash command to the path the caller gives, as JSON:

{"packet": "<repository-relative path>", "rows": [
  {"id": <parameter id>, "verdict": "states" | "contested" | "does not state",
   "direction": "higher_is_better" | "lower_is_better" | "contested" | null,
   "decisive": [{"extraction_id": N or null, "ref_id": "REF-...", "page": "...", "sentence": "<verbatim, original language>",
                 "english": "<your rendering>", "group": "<whom it concerns, from the passage>"}],
   "faults": ["<quote not found, wrong place, qualification left out, wrong group ...>"],
   "why": "<two or three sentences>"}]}

Every entry of the packet appears once. Change no other file. The database is opened read-only. Type no e-mail address.
Then answer in under 200 words: the verdict of each entry by id, and the gravest faults.
