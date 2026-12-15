-- 178_coverage_jurisdiction_drop_saturated.sql
-- SCHEMA migration (no data). The research design of 2026-12-15 (workplan/2026-12-15-autonomous-research-design/DESIGN.md
-- §2.2): whether research on a unit is done is derived by db.py unit_state from the search log, and log-search no longer
-- writes search_executions.saturation_signal. v_coverage_jurisdiction still read that retired column as `saturated`, a
-- typed claim of saturation beside the derived one (code review of the build, 2026-12-15, #6). This recreates the view
-- with that one column removed and every other column verbatim. No reader of `saturated` on this view exists
-- (git grep v_coverage_jurisdiction -- scripts ':!scripts/migrations' finds none; no view reads it: sqlite_master).
-- The column saturation_signal stays: committed data migrations INSERT it (rule 5's drop order).
-- WHAT REACHES THE GUIDEBOOK WITHOUT IT: a slug-by-jurisdiction row reading "saturated" from an assertion the stopping
-- rule replaced.

DROP VIEW v_coverage_jurisdiction;
CREATE VIEW v_coverage_jurisdiction AS
SELECT slug, COALESCE(b.parent_code, se.jurisdiction) AS jurisdiction,
       COUNT(*) AS searches, SUM(results_admitted) AS admitted,
       MAX(depth_method='systematic') AS reached_systematic
FROM search_executions se
LEFT JOIN base_jurisdictions b ON b.jurisdiction_code = se.jurisdiction
WHERE deferred_reason IS NULL AND COALESCE(se.absence_class, 'genuine_absence') = 'genuine_absence'
GROUP BY 1, 2;

PRAGMA user_version = 178;
