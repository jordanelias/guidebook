-- 173_pair_scope_warrant_and_failed_search.sql
-- SCHEMA migration (no data). Two premise-check items (workplan/2026-12-14-premise-check-remediation, PLAN.md §2).
--
-- F35. lang_jur_map.scope_approval_ref  TEXT, nullable, last column: the ledger heading of the owner entry that set the
-- pair's scope_status (OD-155, "Record the reason"). WRITER: db.py set-pair-scope, which already verifies the heading
-- (`_owner_approval`) and until now stored nothing. RECORDED FROM NOW: the pairs scoped before this migration keep NULL.
-- Their warrant is in the commits and data migrations that set them, not in a cell, and no heading is typed in for them
-- here: a backfill would be a model attaching a ruling to a row from memory. A NULL beside a non-NULL scope_status
-- reads "set before the warrant was recorded"; re-setting the pair through set-pair-scope records one.
-- WHAT REACHES THE GUIDEBOOK WITHOUT IT: a pair left unsearched because it was scoped out, with nothing in the
-- database to say who scoped it out or on what ruling, read as "no literature".
--
-- F42. v_coverage_priority: a search whose query failed (absence_class `query_shape_failure` or `wrong_index`) has not
-- searched its pair, so it no longer takes the pair off the owed list, and is not counted in slug_searches or the
-- priority score (OD-138 (4): "a pair whose only search was a query_shape_failure or wrong_index reads as searched";
-- ledger, delegated resolution of 2026-12-14). Only `genuine_absence` and an unclassed row that ran count as searching.
-- Readers changed with it: db.py cell-status (research lists) and coverage --slug (`pairs_searched`, the same anti-join).
-- The view's columns and their order are unchanged.

ALTER TABLE lang_jur_map ADD COLUMN scope_approval_ref TEXT;

DROP VIEW v_coverage_priority;
CREATE VIEW v_coverage_priority AS
SELECT
    s.slug,
    ljm.jurisdiction,
    ljm.language,
    ljm.role,
    ( (CASE ljm.role WHEN 'PRIMARY' THEN 3 ELSE 1 END)
      + (CASE WHEN (SELECT COUNT(*) FROM search_executions se2
                    WHERE se2.slug = s.slug AND se2.deferred_reason IS NULL
                      AND COALESCE(se2.absence_class, 'genuine_absence') = 'genuine_absence') = 0
              THEN 2 ELSE 0 END)
    ) AS priority_score,
    (SELECT COUNT(*) FROM search_executions se3
     WHERE se3.slug = s.slug AND se3.deferred_reason IS NULL
       AND COALESCE(se3.absence_class, 'genuine_absence') = 'genuine_absence') AS slug_searches
FROM slugs s
JOIN v_research_scope ljm        -- CROSS JOIN: every in-scope slug x every owed (lang,jur)
WHERE s.status IN ('ACTIVE', 'STUB')
  AND NOT EXISTS (
      SELECT 1 FROM search_executions se
      LEFT JOIN base_jurisdictions b ON b.jurisdiction_code = se.jurisdiction
      WHERE se.slug = s.slug
        AND se.deferred_reason IS NULL
        AND COALESCE(se.absence_class, 'genuine_absence') = 'genuine_absence'
        AND COALESCE(b.parent_code, se.jurisdiction) = ljm.jurisdiction
        AND UPPER(se.language) = ljm.language
  );

PRAGMA user_version = 173;
