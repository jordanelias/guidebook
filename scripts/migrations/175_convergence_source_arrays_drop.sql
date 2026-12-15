-- 175_convergence_source_arrays_drop.sql
-- SCHEMA migration (no research rows). Premise-check remediation F54 (workplan/2026-12-14-premise-check-remediation/
-- PLAN.md, batch F; RECHECK-2 re-derived it 2026-12-15).
--
-- convergence_assessment drops its five JSON array columns: clinical_sources, co1_sources, co2_sources,
-- down_weighted_sources, discounted_sources. Each held a copy of what convergence_sources holds, one row per
-- (convergence_id, ref_id, role) with a real FK into evidence_sources (migration 093). CLAUDE.md rule 5 (one home per
-- fact) and the owner's one-value-per-cell rule (2026-11-06) both refuse the copy. This is the last step of rule 5's
-- sequence: assess_cell.py stopped writing the arrays and validate_evidence_state.py stopped reading them for sources
-- at 093; the validator's well-formedness loop over them, the pydantic model's five list fields and the engine's
-- pass of those lists to the model are removed with this migration.
--
-- NOTHING IS LOST. Every ref_id in every array on the canonical database before this migration has its
-- (convergence_id, ref_id, role) row in convergence_sources (derive: for each row, json_each over each column, LEFT
-- JOIN the junction on the matching role, count the misses; it was zero when this was written). No view, index,
-- trigger or CHECK names the five columns (DROP COLUMN fails if one does).
--
-- ORDER. Committed data migrations INSERT the columns and are immutable, so this migration runs after every one of
-- them on a rebuild (CLAUDE.md rule 5; migrate_db.build_plan). Derive the last:
-- for f in scripts/migrations/data_*.sql; do grep -qE 'clinical_sources|co1_sources|co2_sources|down_weighted_sources|discounted_sources' $f && basename $f; done | sort | tail -1
-- AFTER_DATA: 20260918045719

ALTER TABLE convergence_assessment DROP COLUMN clinical_sources;
ALTER TABLE convergence_assessment DROP COLUMN co1_sources;
ALTER TABLE convergence_assessment DROP COLUMN co2_sources;
ALTER TABLE convergence_assessment DROP COLUMN down_weighted_sources;
ALTER TABLE convergence_assessment DROP COLUMN discounted_sources;

PRAGMA user_version = 175;
