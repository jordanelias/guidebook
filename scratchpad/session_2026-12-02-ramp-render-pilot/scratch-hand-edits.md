# Hand edits made to the scratch copy (never emitted)

- REF-00994: pub_title, publisher, verification_status/method/disposition. Before: ('IPC Accessibility Guide, 4th edition', None, 'UNVERIFIED', 'tool', 'OPEN'). Warrant: re-retrieval sha b1e81d47..., cover read as an image. No writer exists for it (correct-source refuses a DOI-less source).
- Engine: scratchpad/session_2026-12-02-ramp-render-pilot/assess_cell_provisional.py is a labelled copy of scripts/assess/assess_cell.py with two assumed answers (OD-99 Q1, OD-92); each determination it writes says so in derivation_rationale. The committed engine refuses parameter 3 x MOB on those questions.
- Everything else on the scratch copy was written through db.py verbs by this session or its two Opus subagents (gaps: amend-gap; rise figures: record-scan and add-extraction; terms: adjudicate-term, add-alias, add-term --from-observation). Derived row counts: the "About" section of the rendered page.
- Not committed: the scratch database itself (rebuild: copy data/guidebook.db, replay the verbs recorded in commands.jsonl and the subagent transcripts). The engine SQL artefacts are in engine2/.
