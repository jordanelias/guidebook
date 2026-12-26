# Questions beside the answers (value session 3)

You wrote none of these. `scratchpad/session_2026-12-26-value-session-3/work/questions.json` holds texts that an ordinary reader sees beside a figure. Check **every statement of fact** in each against the saved source: each number, each unit, who says it, for what thing and which people, whether it is a rule, advice or a finding, and each "no source held says ...", which you check against the database `/tmp/claude-0/s/692800073680/scratchpad/s.db` (open it read-only; `source_value_extractions` where `parameter_id` is the entry's `p` and `retired_at is null`; the English is in `v_translations_current` by `source_row_key`). Say also where a text misleads an ordinary reader, leaves out something held that would change what they understand, or cannot be understood.

Saved files, by source (`find retrieval-log -name <file>`); the database row names its `ref_id`:

- REF-00139: 846c3044c1745df7-full-text.txt
- REF-00468: e664fb2f8174f4f8-full-text.txt
- REF-00987: 7925d75c58cde555-full-text.txt
- REF-00991: f181ff86846ef53b-full-text.txt
- REF-00992: 0e5d4dee25b341f4-full-text.txt
- REF-00995: d1c5bac99a304245-full-text.txt, e798af6d9a90f764-full-text.txt
- REF-01017: a3ea3b94554704d2-full-text.txt
- REF-01018: e6042db0542ad404-full-text.txt
- REF-01025: look its file up in retrieval-log/*/manifest.jsonl by its number
- REF-01028: 6c3b1865d0b18bd1-full-text.txt, d3a11fd3b687a168-full-text.txt
- REF-01031: look its file up in retrieval-log/*/manifest.jsonl by its number
- REF-01032: 5b800bfbee2efde7-full-text.txt
- REF-01035: 8d9b7673bf7cd511-full-text.txt
- REF-01037: 4c39f5a610b9b2dc-full-text.txt
- REF-01044: 8e33d2b52fe52f9c-full-text.txt
- REF-01072: e27faca0837052a9-full-text.txt
- REF-01126: df8c04fbf53ffc69-full-text.txt
- REF-01133: 21b00e9c47232047-full-text.txt
- REF-01134: b00b847dba17bba0-full-text.txt
- REF-01135: c6ffae20082bb104-full-text.txt
- REF-01139: ecf9d5598a07a766-full-text.txt
- REF-01147: 623448d55bcdd3e3-full-text.txt
- REF-01156: 00950201a9d5d0aa-full-text.txt
- REF-01161: a3da4a3d308e380c-full-text.txt
- REF-01176: 3fd7bef476415ceb-full-text.txt
- REF-01203: aa4dea460ed8893b-full-text.txt
- REF-01223: e299effc1aad41d6-full-text.txt
- REF-01237: 924c178b7449b10f-full-text.txt
- REF-01239: 53c34bd4144e29ed-full-text.txt
- REF-01248: 7891640d331a0196-full-text.txt
- REF-01254: 4d6b11cb3f952fa1-full-text.txt
- REF-01255: c2d5988837e413df-full-text.txt
- REF-01261: eb125976130e84c4-full-text.txt
- REF-01263: 7897b543773c822c-full-text.txt

Any other source: look its file up in `retrieval-log/*/manifest.jsonl` by its number. Search and fetch nothing on the web. Change no file but your answer. Do not type any e-mail address. Page 1 is image p0000.

Answer in `scratchpad/session_2026-12-26-value-session-3/work/read_B_out.json` (one Bash command): {"q3": {"ok": true}, "q9": {"ok": false, "faults": [{"words": "...", "problem": "...", "correct": "..."}]}, ...}. Only true faults; taste is not a fault. Then say in under 150 words what you found.
