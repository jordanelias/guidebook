# Critic of the three audit reports

The reviewer's report as returned. Its claims are its own; the README and the pull request say what was acted on.

## Adversarial review of the three audits (PRs #246–#324)

The main factual claims hold. The stranded-branch remedy is unsafe as written, three proposals fail on replay, and all three reports missed that translation review marks are bulk-written. Read-only throughout; no suite run. Scratch DB: `git show origin/main:data/guidebook.db`.

### 1. Claims

| Claim | Verdict |
|---|---|
| Stranded work never reached main | **CONFIRMED** for three branches: `claude/awesome-carson-357pna` 28 commits, `claude/awesome-maxwell-5fgbe2` 20 (15 by `git cherry`), `ccr-ca753641-j4c63c` 1. Nothing was redone by another route except the context-map deletion (#310). `git grep 'Scratchpad is exempt' origin/main` is empty; the glossary is 1,067 lines on main against 401 on the branch. |
| "Four merged-PR branches" (flow) | **WRONG.** The fourth, `hopeful-fermat`, belongs to #255, which closed unmerged, and holds one log-only commit. |
| "Land / execute the stranded answers" (all three) | **WRONG as a remedy.** The 12-05 commit deleting 19 `lang_jur_map` pairs is superseded by the 12-14 answer admitting those countries (OD-143, on main). The 12-06 "Retire both" is superseded by the stranded 12-14 statement, under which `multilingual-research` was kept and rewritten. #323 put the older answer on main without the later one. |
| Red merges; no required checks | **CONFIRMED.** Six red (#257, #259–#262, #265), seven merged early, #269 with a `[skip ci]` head. The active ruleset holds `deletion` only. All 43 merges from #282 on were green. |
| CI tests dead or skipped | **CONFIRMED** in run 51718096349's logs: a `SyntaxError` under 3.11 (the only one of 97 `scripts/**.py` that fails to parse); `No module named 'pymupdf'`; both session-scoped checks `[SKIP]`. 3.11 is pinned in eight jobs, not seven. |
| "No CI run confirms a critic's pass" | **CONFIRMED but so far harmless.** All 15 runs have a closed pass whose transcript resolves on main. Only `session_2026-12-24-qc-adjudication` wrote figures with none. |
| No determination in force; funnel | **CONFIRMED** (0 of 8 live, last 2026-09-18; 2,224 preliminary; 471 pending leads; `next-run` "25 of 32", "1315 of 1330"). |
| "Stops at judgment on a recorder's reading, not the owner's words" (drift) | **WRONG.** The owner's 12-23 words: "everything judged and sorted out for use in future content curation sessions". Only the meaning of that phrase is tagged as assumption. |
| 1,716 "verified" figures name no report | **CONFIRMED** (2,373 − 657); 895 of them have no note at all. "Unread" is **UNVERIFIABLE**. |
| Size and PDFs | **CONFIRMED** (2,665 MB tree, 1.32 GiB pack, 137 PDFs / 353 MB). **Missed:** the last PDF was committed 2026-12-24 07:38 (run 4); runs 5–15 committed none. |
| Personal data | Repository is public. **CONFIRMED** 354 files (344 `transcripts/`, 7 `scratchpad/`, 3 `retrieval-log/` manifests). **WRONG** that it authors "one commit": it is author or committer of 3,468 of 6,903 commits on main, 76 in the window. |
| OD-92/99/100 answered, code still open | **CONFIRMED** (`scripts/assess/assess_cell.py:1858,1867`; four STATUS lines still "REFERRED BACK"). |
| Deny-list spelling | **UNVERIFIABLE.** |
| `citation_mining_backlog_t2` to move to informational (defects P4) | **WRONG**; it already is. |

### 2. Proposals

- **Required checks (P5/C1): KEEP**, with "branches up to date" **off** (defects is right, flow wrong). Strict mode would stall unattended hourly PRs each time a ledger PR lands. Replay holds: #259 is refused, so #260–#262 and #265 never inherit the failure. `gh pr merge --auto` replaces the polling loop.
- **Stranded-branch detection (P1/C6/drift-1): one proposal counted three times.** DROP the CI job: a push trigger on every branch doubles runs, and the owner never opens a dead branch. KEEP the `/orient` listing, but only after a one-off triage, commit by commit, against later rulings.
- **P2: AMEND.** As written it fails: `ensure-deps.sh` needs `yaml`, falls back to `pydantic jsonschema`, and installs neither PyYAML nor pymupdf. `requirements.txt` has eight other readers. Minimum: tests job to 3.12, and add pymupdf to the research job.
- **P3: DROP.** Zero historical catches. Correct the registry note that promises promotion.
- **P4/C3/drift-6: DROP the registry reshuffle.** `skill_vocabulary_audit`'s 42 tokens sit in the six stranded skills plus `run-pipeline`; quarantining it hides the only symptom. `retired_vocabulary` has three findings. Fix the subjects. Never quarantine `author_fidelity`: it marks five VERIFIED sources ✗, one of them Co-1 (REF-01084).
- **C2: DROP the full run** (no instance that required checks miss; against "run suites rarely"). **KEEP the one-line concurrency-group fix** (three push runs were cancelled).
- **C4.1 / drift-3 ignore lines: DROP** the html/text ignore and the "accept the manifest sha" change; they make the author gate pass having examined nothing. The PDF line is redundant. **C4.3 sparse checkout: DROP.**
- **Transcripts question: KEEP**, as the owner's decision. Compression does not stop the growth.
- **C5: DROP.** An open research PR exists most hours, so every repair session would be refused. `merge=union` would silence OD-number collisions (OD-136, OD-157).
- **C7: DROP the masking commit.** It rewrites 344 transcripts for no gain while 3,468 commits carry the address. KEEP the owner's e-mail privacy setting.
- **P6: AMEND.** No new column yet; re-read the 1,716 rather than demote them.
- **P7, P9: DROP** (unmeasured; historical). **P8, C8: KEEP.**
- **Drift-2: AMEND** to one owner question about a single pilot determination. "No new code" is unproven: OD-147 routes determination through synthesis, and 67 of 68 connections are PENDING.
- **Drift-3 throttle: DROP** (a hand-set threshold). **Drift-4: KEEP as a question.**
- **Drift-5: AMEND.** Batch question registrations; owner answers still go to main at once.
- **Drift-8 loader: KEEP**; per-run scripts are what write the status fields.

### 3. Missed by all three

1. **Translation review marks are bulk-written**, on the rule the English-only owner cannot check. In runs 1–13, 1,252 of 2,261 translations were marked `reviewed` within two minutes of creation, in 2–5 distinct minutes per run, with boilerplate reasons (one sentence on 322 rows). 14 of 3,190 were rejected, all in run 1; second reading of figures found faults in about a third. Whether a reader's report exists elsewhere is not shown. `select created_by_session, sum(julianday(reviewed_at)-julianday(created_at)<2.0/1440), count(*) from translations where status='reviewed' and created_at>='2026-12-23' group by 1`.
2. **The two stranded branches contradict each other and later rulings** (section 1).
3. **The critic's output is bounded by its report shape**: 18–29 findings per pass for 81 to 616 rows.
4. **Three retrieval manifests hold the address**, which suggests it was sent to outside services (not confirmed).

### 4. Top five

1. **Owner decision on transcripts in the public tree.** The pack grows about 160 MB a day; the hourly routine outgrows the repository before coverage completes.
2. **Required status checks, non-strict, plus auto-merge.** A setting; ends red merges and polling.
3. **Triage the two stranded branches against later rulings**, then update the four OD status lines and the engine's refusal text. This clears `skill_vocabulary_audit` and unblocks the first determination.
4. **Re-read translations and the 1,716 figures from runs 1–13**, starting with translations.
5. **Three small CI repairs**: tests job to 3.12, pymupdf in the research job, concurrency group.

Files: `/tmp/claude-0/s/499577264313/scratchpad/audit-defects.md`, `/tmp/claude-0/s/499577264313/scratchpad/audit-flow.md`, `/tmp/claude-0/s/499577264313/scratchpad/audit-drift.md`, `/home/user/guidebook/references/project-standards.md`, `/home/user/guidebook/.github/workflows/ci.yml`, `/home/user/guidebook/.claude/hooks/ensure-deps.sh`.

```json adversarial-findings
[
  {"lens": "L1-existence", "subject_table": null, "subject_key": "origin/claude/awesome-maxwell-5fgbe2", "claim_attacked": "the 2026-12-14 owner statement and the work under it exist on no ref that main contains", "method": "git rev-list and git cherry against origin/main, git grep of the statement's first sentence over the whole of origin/main, git cat-file on each path the branch deletes", "artefact": "references/project-standards.md (origin/main holds no such entry; the six skills are still present)", "verdict": "SURVIVED"},
  {"lens": "L2-fidelity", "subject_table": null, "subject_key": "audit-flow.md F6", "claim_attacked": "the owner address is the author of one commit on main, so masking 354 files removes the easy find", "method": "counted author and committer fields over git log origin/main without printing the address", "artefact": null, "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L2-fidelity", "subject_table": null, "subject_key": "audit-drift.md finding 2", "claim_attacked": "the routine stops at judgment on a recorder's reading, not on the owner's words", "method": "read the owner statement of 2026-12-23 quoted in the ledger on origin/main", "artefact": "references/project-standards.md", "verdict": "SUSTAINED", "severity": "MEDIUM"},
  {"lens": "L3-independence", "subject_table": "translations", "subject_key": "status=reviewed, created_at>=2026-12-23", "claim_attacked": "a translation marked reviewed was read by someone independent of its writer", "method": "compared reviewed_at with created_at per session and counted distinct review minutes and review_reason strings", "artefact": "data/guidebook.db", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L3-independence", "subject_table": null, "subject_key": "P1 / C6 / drift-1", "claim_attacked": "three reports independently propose three automations for stranded branches", "method": "compared the three mechanisms; they are one listing of branches ahead of main, counted three times", "artefact": null, "verdict": "SUSTAINED", "severity": "LOW"},
  {"lens": "L4-tier", "subject_table": "source_value_extractions", "subject_key": "live rows by source tier and evidence_type", "claim_attacked": "59 percent of the month's figures come from tiers 5 and 6 and co-produced sources hold 2 percent", "method": "re-ran the join to evidence_sources on a read-only copy of main's database", "artefact": "data/guidebook.db", "verdict": "SURVIVED"},
  {"lens": "L5-population", "subject_table": "extraction_lens_links", "subject_key": "identity_code", "claim_attacked": "lens links concentrate on three groups", "method": "re-ran the group-by on live links", "artefact": "data/guidebook.db", "verdict": "SURVIVED"},
  {"lens": "L6-contrary", "subject_table": null, "subject_key": "stranded answers of 2026-12-05/06", "claim_attacked": "nothing later supersedes the stranded answers, so a session can execute them and land both branches", "method": "searched the ledger on main and on the second stranded branch for later owner statements on the same subjects; found OD-143 of 2026-12-14 against the pair deletion and the 2026-12-14 adjudication against 'Retire both'", "artefact": "references/project-standards.md", "verdict": "SUSTAINED", "severity": "CRITICAL"},
  {"lens": "L7-recognition", "subject_table": null, "subject_key": null, "claim_attacked": "the recorded claims are faithful to the people they describe", "method": "Not reached: this pass audited three process reports and read no source content or claim text against a payload.", "artefact": null, "verdict": "NOT-ATTACKED"},
  {"lens": "L8-query-shape", "subject_table": null, "subject_key": "audit-drift.md finding 1", "claim_attacked": "the zero hits on main for the stranded owner statement are a genuine absence, not a search that .ignore blinded", "method": "re-ran with git grep over the whole origin/main tree, which ignores .ignore, in place of the pickaxe search the report used", "artefact": "references/project-standards.md", "verdict": "SURVIVED"},
  {"lens": "S1-harm-reached-row", "subject_table": null, "subject_key": null, "claim_attacked": "harm findings flagged by critics reached their rows", "method": "Not reached: the audits cite missed harm marks by finding id only and this pass did not open those rows or their payloads.", "artefact": null, "verdict": "NOT-ATTACKED"},
  {"lens": "S2-mismatch-note-vs-payload", "subject_table": "evidence_sources", "subject_key": "REF-01005, REF-01041, REF-01044, REF-01084, REF-01085", "claim_attacked": "sources marked VERIFIED match the bytes retrieved for them", "method": "Not reached beyond the CI log of run 51718096349, where author_fidelity marks these five as not found in their bytes; the stored fields were not diffed against the payloads by this pass.", "artefact": null, "verdict": "NOT-ATTACKED"},
  {"lens": "S3-containment", "subject_table": null, "subject_key": "P2, C7, drift-3 ignore lines", "claim_attacked": "each proposal stays inside its stated blast radius", "method": "read ensure-deps.sh (falls back to two packages when yaml is absent), listed the other readers of requirements.txt, counted the transcript files a masking commit would rewrite, and traced what the author gate reads once payloads are untracked", "artefact": ".claude/hooks/ensure-deps.sh", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "S4-sequence", "subject_table": null, "subject_key": "PR #323", "claim_attacked": "restoring the 2026-12-05/06 answers puts main's ledger in the right order", "method": "compared the dates of the restored entries with the 2026-12-14 owner statement that exists only on the second stranded branch; the older answer now reads as the latest word on the two research skills", "artefact": "references/project-standards.md", "verdict": "SUSTAINED", "severity": "HIGH"},
  {"lens": "L1-existence", "subject_table": "adversarial_passes", "subject_key": "passes 22-40", "claim_attacked": "every research run of the window has a recorded, closed critic's pass whose transcript resolves", "method": "joined passes to the sessions that wrote figures and tested each reviewer_transcript path against git ls-tree origin/main", "artefact": "data/guidebook.db", "verdict": "SURVIVED"}
]
```
