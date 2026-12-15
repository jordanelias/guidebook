-- 176_coverage_views_search_ran_and_contributor_display.sql
-- SCHEMA migration (no data). Two repairs from the adversarial pass on PR-1
-- (workplan/2026-12-14-premise-check-remediation/PR1-ADVERSARIAL.md, findings 12 and 10).
--
-- (1) Finding 12, F42 swept. Migration 173 gave v_coverage_priority the rule that a search whose query failed
--     (absence_class `query_shape_failure` or `wrong_index`) searched nothing (OD-138 (4)). v_coverage_language,
--     v_coverage_lens, v_coverage_jurisdiction and v_coverage_branch still counted such a search as a search, so the
--     two families disagreed about the same pair. Each now counts a search only where it ran: deferred_reason IS NULL
--     and absence_class NULL or `genuine_absence` (db.py's _SEARCH_RAN, the same clause). Columns and their order are
--     unchanged; v_coverage_lens's `deferred` still counts deferred rows.
--     READERS: db.py coverage, scripts/audit/search_log_completeness.py, scripts/audit/research_batch_dod.py.
--     WHAT REACHES THE GUIDEBOOK WITHOUT IT: a language or jurisdiction whose only search failed reads as searched,
--     so its absence of evidence reads as no literature.
--
-- (2) Finding 10. A contributor (evidence_source_authors.role 'contributor', migration 172: a co-researcher the source
--     credits otherwise than on its byline) was recorded and shown nowhere. v_evidence_authors gains, as its last
--     columns, contributor_count and contributor_display, rendered as author_display is; the byline columns are
--     unchanged and still read role 'author' only. No new view (rule 5: the authors have one home and one renderer).
--     READER: the bibliography-compiler skill, which prints contributor_display after the byline.
--     WHAT REACHES THE GUIDEBOOK WITHOUT IT: a Co-1 source's co-researchers credited in a table no page reads
--     (CLAUDE.md, three things (3): co-producers stay credited).
--     v_item_provenance names v_evidence_authors and reads only ref_id and author_display, which keep their meaning.

DROP VIEW v_coverage_language;
CREATE VIEW v_coverage_language AS
SELECT slug, UPPER(language) AS language, COUNT(*) AS searches, SUM(results_admitted) AS admitted
FROM search_executions
WHERE deferred_reason IS NULL AND COALESCE(absence_class, 'genuine_absence') = 'genuine_absence'
GROUP BY slug, UPPER(language);

DROP VIEW v_coverage_lens;
CREATE VIEW v_coverage_lens AS
SELECT slug, parameter_id, COALESCE(b.parent_code, se.jurisdiction) AS jurisdiction, UPPER(language) AS language,
       identity_code, icf_code, needs_code,
       SUM(deferred_reason IS NULL AND COALESCE(absence_class, 'genuine_absence') = 'genuine_absence') AS searches,
       SUM(deferred_reason IS NOT NULL) AS deferred
FROM search_executions se
LEFT JOIN base_jurisdictions b ON b.jurisdiction_code = se.jurisdiction
GROUP BY 1, 2, 3, 4, 5, 6, 7;

DROP VIEW v_coverage_jurisdiction;
CREATE VIEW v_coverage_jurisdiction AS
SELECT slug, COALESCE(b.parent_code, se.jurisdiction) AS jurisdiction,
       COUNT(*) AS searches, SUM(results_admitted) AS admitted,
       MAX(depth_method='systematic') AS reached_systematic,
       MAX(saturation_signal='saturated') AS saturated
FROM search_executions se
LEFT JOIN base_jurisdictions b ON b.jurisdiction_code = se.jurisdiction
WHERE deferred_reason IS NULL AND COALESCE(se.absence_class, 'genuine_absence') = 'genuine_absence'
GROUP BY 1, 2;

DROP VIEW v_coverage_branch;
CREATE VIEW v_coverage_branch AS
SELECT slug, COALESCE(b.parent_code, se.jurisdiction) AS jurisdiction,
       target_tier, target_evidence_type, target_scope,
       COUNT(*) AS targeted_searches, SUM(results_admitted) AS admitted
FROM search_executions se
LEFT JOIN base_jurisdictions b ON b.jurisdiction_code = se.jurisdiction
WHERE deferred_reason IS NULL AND COALESCE(se.absence_class, 'genuine_absence') = 'genuine_absence'
GROUP BY 1,2,3,4,5;

DROP VIEW v_evidence_authors;
CREATE VIEW v_evidence_authors AS
SELECT
  e.ref_id                                                                   AS ref_id,
  (SELECT COUNT(*) FROM evidence_source_authors a
     WHERE a.ref_id = e.ref_id AND a.role = 'author')                        AS author_count,
  (SELECT CASE WHEN a.is_corporate = 1 THEN a.corporate_name ELSE a.last_name END
     FROM evidence_source_authors a
     WHERE a.ref_id = e.ref_id AND a.role = 'author' ORDER BY a.position LIMIT 1) AS first_author_last,
  (SELECT CASE WHEN a.is_corporate = 1 THEN NULL ELSE a.first_name END
     FROM evidence_source_authors a
     WHERE a.ref_id = e.ref_id AND a.role = 'author' ORDER BY a.position LIMIT 1) AS first_author_first,
  (SELECT CASE WHEN a.is_corporate = 1 THEN 1 ELSE 0 END
     FROM evidence_source_authors a
     WHERE a.ref_id = e.ref_id AND a.role = 'author' ORDER BY a.position LIMIT 1) AS is_corporate_primary,
  (SELECT group_concat(
            CASE WHEN a.is_corporate = 1 THEN COALESCE(a.corporate_name, '')
                 ELSE TRIM(COALESCE(a.last_name, '') || ' ' ||
                           substr(COALESCE(a.first_name, ''), 1, 1)) END,
            '; ' ORDER BY a.position)
     FROM evidence_source_authors a
     WHERE a.ref_id = e.ref_id AND a.role = 'author')                        AS author_display,
  (SELECT COUNT(*) FROM evidence_source_authors a
     WHERE a.ref_id = e.ref_id AND a.role = 'contributor')                   AS contributor_count,
  (SELECT group_concat(
            CASE WHEN a.is_corporate = 1 THEN COALESCE(a.corporate_name, '')
                 ELSE TRIM(COALESCE(a.last_name, '') || ' ' ||
                           substr(COALESCE(a.first_name, ''), 1, 1)) END,
            '; ' ORDER BY a.position)
     FROM evidence_source_authors a
     WHERE a.ref_id = e.ref_id AND a.role = 'contributor')                   AS contributor_display
FROM evidence_sources e;

PRAGMA user_version = 176;
