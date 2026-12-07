-- Research batch delta, captured by scripts/research/emit_batch_sql.py
-- Captured:  2026-12-06T23:34:19+00:00
-- Scratch:   scratchpad/session_2026-12-06-acoustics-research/fix2.db
-- Canonical: data/guidebook.db (schema version 169)
-- Totals:    0 insert(s), 2 update(s), 0 delete(s), 0 restore(s)
--
-- No transaction wrapper: the migration runner owns the boundary (F5).
-- Feed this to: python3 scripts/emit_data_migration.py --input <this file>

-- evidence_sources: 0 insert(s), 1 update(s)
UPDATE "evidence_sources" SET "updated_at" = '2026-12-06 23:34', "citation_mining_status" = 'mined' WHERE "ref_id" = 'REF-00578';

-- citation_mining: 0 insert(s), 1 update(s)
UPDATE "citation_mining" SET "notes" = '[backward 2026-12-06 23:34] Already mined backward and forward under room-acoustic-performance (RAP-07, 2026-08-22); this session did not re-run it.

DEFERRAL DISCHARGED 2026-12-06 23:34 by session_2026-12-06-acoustics-research (backward pass). It read: Not run this session: breadth across languages and jurisdictions took precedence; mining of this anchor is a named follow-up.', "updated_at" = '2026-12-06 23:34', "deferred_reason" = NULL WHERE "slug" = 'acoustics-speech-intelligibility-disability' AND "local_ref_id" = 'ASI-01';
