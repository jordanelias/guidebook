# Packet read_A (value session 4)

Your instructions are `.claude/agents/second-reader.md`; follow them unchanged. Packet: `scratchpad/session_2026-12-27-value-session-4/work/read_A.json`. Answer: `scratchpad/session_2026-12-27-value-session-4/work/read_A_out.json`.

Rows 11512 to 11517 are new: read them in full, English included. 242 and 116 have a new setting, 1587 a new comparator (">=": the rule it names, REF-01037, annex 2, says "dimensions minimales"). The others were read before; new on them is a group link, or the source in square brackets that is said to join the group to the measure: give those most care. A row whose role is `condition` states what must hold for another figure; it need not name a group.

Then two more parts, in the same answer file:

- `judgment`: for each entry of `scratchpad/session_2026-12-27-value-session-4/work/judgment.json`, `{"which": "...", "ok": true|false, "why": "..."}`. For a direction: does the source named really say, or plainly show, that more (or less) of this measure is better for disabled people, and does any row held for that parameter say the opposite for some group (`select * from source_value_extractions where parameter_id=N and retired_at is null`, database `/tmp/claude-0/s/416976802154/scratchpad/s.db`, read-only)? For the same case: are the two figures about the same element, setting and measurement, for the groups of both rows? Does any row held find a shorter stretch worse?
- `questions`: for each key of `scratchpad/session_2026-12-27-value-session-4/work/questions.json`, check every sentence of its text against the rows of its parameter in that database and the saved files: `{"key": "...", "ok": true|false, "faults": ["sentence: what is wrong: what is right"]}`. These texts are what an ordinary reader sees beside the answer. A sentence no held row or file bears out is a fault; so is one that misleads.

Saved files (`find retrieval-log -name <file>`); other sources: look up the number in retrieval-log/*/manifest.jsonl:

- REF-00988: 7f53490bc8a43838-full-text.txt
- REF-00992: 0e5d4dee25b341f4-full-text.txt
- REF-00995: d1c5bac99a304245-full-text.txt
- REF-01017: a3ea3b94554704d2-full-text.txt
- REF-01018: e6042db0542ad404-page-text.txt
- REF-01037: 4c39f5a610b9b2dc-full-text.txt
- REF-01040: 761f03d4bf36ec49-full-text.txt
- REF-01139: ecf9d5598a07a766-full-text.txt
- REF-01147: 623448d55bcdd3e3-full-text.txt
- REF-01161: a3da4a3d308e380c-full-text.txt
- REF-01206: d5ac3df2a06fc2e9-full-text.txt
- REF-01223: e299effc1aad41d6-full-text.txt
- REF-01229: daf97867f02c67a7-full-text.txt
- REF-01254: 4d6b11cb3f952fa1-full-text.txt
- REF-01264: 23f5cbe1243ee104-full-text.txt
- REF-01265: 50bcbacbee2578b1-full-text.txt
- REF-01266: tibs-full-text.txt
- REF-01270: e1ebf8c5bfa8b8fc-full-text.txt
