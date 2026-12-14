# Proposed changes to CLAUDE.md (not applied)

Written 2026-12-14 for the owner, because another session has touched `CLAUDE.md`. Line numbers are those of this branch's `CLAUDE.md` and will have moved; each proposal gives the text to find. None of them changes doctrine. Each says what it rests on, so the owner can refuse it.

## 1. Rule 3 marker (already on this branch; reconciled with main)

Update 2026-12-14: `origin/main` was merged into this branch. The other session's `CLAUDE.md` change is one added table row (`governance/orchestration.md`), so there was no conflict and the rule 3 marker stands.

Commit `8f279b4` added two lines under rule 3 ("Never write `data/guidebook.db` directly"):

> **AMENDED 2026-12-07** (owner): "spot repairs can touch canonical database though? we just have to log what we spot repaired to pass on for future tool correction".
> Read that ledger entry (`references/project-standards.md`) before a spot repair; its route and its log file are the recorder's reading, unratified.

It makes `supersession_backpointer_audit` pass (the ledger entry carries `SUPERSEDES: CLAUDE.md :: "**3. Never write ..."`). If the other session edited rule 3 too, merge by hand and keep one marker; the audit needs the marker text to be findable from the ledger's `SUPERSEDES` quote, not any particular wording.

## 2. The glossary pointer overclaims (lines 25-27)

Find: "**What a word means is fixed in `governance/glossary.md`** (owner, 2026-12-07: ...".

The glossary says `Status: DRAFT, not ratified` and "It wins over nothing". The owner's words were "create a definitive glossary to be referred to by Claude.md", so the pointer is owner-directed, but "is fixed in" over a draft that holds unratified readings is not.

Propose:

> **What a word means is recorded in `governance/glossary.md`** (owner, 2026-12-07: the worked example and the statements that follow it, `references/project-standards.md`; the glossary is a draft until the owner ratifies it). Read the entry for a word before using or defining it. Where an entry says RULED, the owner's words govern; where it says "reading unratified", the sense is the recorder's. Where this file or any other uses a word differently, the owner's statements win and the glossary names the stale sense.

Revisit when the owner ratifies the glossary; then "is fixed in" is correct again. "Read it" is satisfiable only once the distilled glossary is merged (the draft is too long for one Read call).

## 3. "parameter-by-disability-lens" is the recorder's long form (§6, line 377)

Find: "States of a parameter-by-disability-lens: `stated` / ...".

The owner's words were "parameter-by-lens is fine by me" (ledger, 2026-12-07, tenth entry). The long form is the thirteenth entry's reading, marked [ASSUMPTION] in the ledger. The glossary marks it honestly; `CLAUDE.md` does not.

Propose either (a) "States of a parameter-by-lens:" (the owner's words), or (b) keep the long form and ask the owner one question: is "parameter-by-disability-lens" what you meant, now that "disability-lens" and "reader-lens" are ruled apart (thirteenth entry)? Recommendation: (a), since §6 already says "lens" with three columns named in the next paragraph.

## 4. Rule 10 and §4 still say what the spot-repair rulings changed

Rule 10 (line ~222): "...either left unwritten or written through verbs the CLI already has; it is never patched with hand SQL disguised inside the batch's data migration."
§4 (line ~298): "**Do not hand-write SQL against a table the CLI can reach.**"

The owner's answer of 2026-12-02 (OD-129: "fixed by hand is qualitative or for failed writes, the latter of which needs logging for future correction to tool") and the statement of 2026-12-07 (spot repairs may touch the canonical database, logged) make an exception for a failed write and a qualitative cell. The glossary already calls both lines "stale for these two classes" (delegated resolution OD-132).

Propose appending to rule 10's sentence: "; the exception is a logged spot repair of a failed write or a qualitative cell (owner 2026-12-02, 2026-12-07; never of a refusal, which is a writer enforcing its rule)". Propose appending to §4's sentence: "A logged spot repair of a failed write is the one exception (rule 3)."

Rests on the two ledger entries named above; the migration route and the log file name are still the recorder's reading, so word it as "logged", not "logged in `spot-repairs.jsonl`".

## 5. Not for CLAUDE.md, but caught on the way

- `governance/research-contract.yaml`, rule R4 (injected into every session by the hook) still says "a cell is parameter_id x at least one of the three lens columns". "Cell" has an owner ruling (eighth entry: the intersection of a column and a row in a table) that this use does not follow, and bare "lens" is ambiguous after the thirteenth entry. The text is mirrored into the hook by `research_contract_sync`; fix the contract and the hook together.
- `governance/owner-browser.yaml`'s `words:` block now holds pointers ("See CLAUDE.md section 6...") rather than definitions, and the owner's page renders it. The `parameter` entry points at a section that does not define it.
- `governance/tier-system.md` lines about `band()` still say it lags until T-117; it landed (migration 168).

## 6. No change proposed

- §3 spine, §6 tier and marker lines, rules 0, 1, 2, 4 to 9: nothing found that the rulings of 2026-12-07 to 2026-12-14 change.
- `scratchpad/**` exempt from `retired_vocabulary` (owner 2026-12-14): the exemption lives in `governance/retired-vocabulary.yaml`; rule 6 needs no edit.

## 7. Added after the v10_15 work

- CLAUDE.md §7 ("PI versioning is intentional") says the live file is the one `sort -V | tail -1` names. `scripts/generate/context_map.py` (near line 221) uses a plain `sorted()`, so `governance/context-map.yaml`'s `live_project_instructions` resolves to v10_9, not the highest version. The bug is in the script, not in CLAUDE.md; either fix the script to a version-aware sort (smallest change) or add one clause to the §7 bullet naming the context map as a known reader that disagrees. Recommendation: fix the script. Found by the v10_15 agent, not yet verified here.

## 8. Added after the glossary distillation

CLAUDE.md lines the distilling agent would change (each to be checked against the glossary entry named):

- §6, "takes three lens columns": bare "lens"; the thirteenth entry of 2026-12-07 makes it "disability-lens".
- §6, "**T2** synthesis" and "**T3** grey primary": narrower than `governance/tier-system.md` section 1 (see the glossary's T2/T3 entry; filing as `standard_eb`/`national` is the recorder's reading).
- §3 stage table, evidence row "What was admitted": in tension with the owner's 2026-11-28 statement that judgment determines what is admissible (glossary section 7, the evidence/admission item).

Doctrine files it found stale and did not edit (owner's decision; not CLAUDE.md): `governance/tier-system.md` section 5 last line ("Until T-117 lands"; migration 168 landed it) and section 8 (grey-only as `pending`); `governance/mission-and-epistemics.md` commitment 5 and its marker text; `governance/evidence-architecture.md` (T4-only at ○).
