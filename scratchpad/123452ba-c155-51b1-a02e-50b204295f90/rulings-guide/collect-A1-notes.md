# collect-A1 notes (audits/ and architecture/)

Method: grep-driven (`grep -rn -i` for owner|ruled|ruling|ratif|jordan|instruct|user said|relitigate, plus searches for
"User-directed", "trigger:", "challenge", "spot-check", quoted lowercase strings), then read around every hit that
was not a code identifier or recorder prose. I did NOT read in full: the two probe files
(audits/2026-08-12c-pipeline-probe-*; only 2 owner hits each, both a SQL comment), schema-spec.md, storage-derivation.md,
sqlite-data-layer.md, schema-reconciliation.md (grep hits there were all "project-owner adoption" status text), or
the 2026-04 verification reports under audits/_archived/ (no owner hits).

Finding: this slice holds almost no owner words. Only three direct quotes survive, all dated 2026-09-10 in
architecture/meta-scripts-spec.md (also repeated in conformance-schema-findings.md:11): the "meta properties ... quick
diff tool" sentence, and the two Layer 1 / Layer 2 sentences. One more direct quote is the 2026-04-09 instruction
"there should have been no language weighting for evidence" (audits/_archived/language-bias-audit-2026-04-09.md:5).
The other 10 entries are kind=reported pointers (recorder says "owner ruling"/"owner asked" with no wording); their
content lives in the ledger, not here.

Threads: diagnosis speed (meta-scripts); layered recursion L0 ensures L1 ensures L2; language neutrality of evidence;
assistants' verification claims being challenged by the owner (2026-05-13b "double-check"; spot-check bias 8 of 12).

No reversal inside the slice. Not establishable: the date of the owner spot-check (inventory:151), and of the
"double-check" challenge (given only by session id 2026-05-13b). DR ratification mentions (e.g. "ratified 2026-07-13" in
schema-reconciliation.md:6, schema-spec.md:6) are recorder statements about a DR, not owner words; not extracted.
Audit files describe "[H] ... owner judgment" / "owner-gated" items as hypotheses awaiting owner ruling: no ruling is present.
