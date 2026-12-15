-- 172_author_role_contributor_and_language_drop.sql
-- SCHEMA migration (no data). Two changes of the premise-check remediation (workplan/2026-12-14-premise-check-remediation/
-- PLAN.md, batch A).
--
-- (1) F14. evidence_source_authors.role takes a vocabulary: 'author' or 'contributor'. Co-researchers are credited as
--     academia credits them, as named authors or, where the source names them so, as acknowledged contributors (owner
--     2026-12-14, "Co-researchers as per academia"; grep -n -F "Delegated resolution 2026-12-14 — OD-146 remainder"
--     references/project-standards.md). The column had no CHECK and only 'author' was ever written, so a co-producer had
--     no typed home. Every held row is 'author', so every row valid before is valid after.
--     WHAT READS IT: db.py correct-source --contributor (writes it, from the bytes), add-source and amend-source
--     --field evidence_type co1 (Co-1 needs a credited row found in the bytes), correct-source --field authors (replaces
--     the authors only), retrieval_log's Crossref byline diff (authors only), and v_evidence_authors below, which renders
--     the byline from role 'author' only: an acknowledged contributor is credited, not printed as an author.
--     WHAT REACHES THE GUIDEBOOK WITHOUT IT: a Co-1 tier whose co-producers are a sentence in a warrant, or erased.
--     SQLite cannot add a CHECK in place, so the table is rebuilt by migration 170's recipe from the live DDL: the two
--     views naming it (v_evidence_authors, and v_item_provenance through it; the transitive closure over sqlite_master)
--     are dropped first, the table is built under a temporary name, copied by column name, the old dropped and the new
--     renamed; its three indexes are recreated from their stored SQL and its sqlite_sequence floor restored as a maximum.
--     No foreign key or trigger names the table. v_item_provenance is recreated verbatim; v_evidence_authors gains
--     AND a.role = 'author' in each subquery and nothing else.
--
-- (2) F55. evidence_sources.language is dropped. It is NULL on every row (derive: SELECT count(language) FROM
--     evidence_sources, before this migration), and the language of a source has one home, lang_detected (rule 5),
--     which amend-source --field lang_detected now corrects. Its readers were fallbacks COALESCE(lang_detected,
--     language) in db.py (citation-mining order, _translations_owed) and scripts/audit/research_batch_dod.py (R5 and
--     its selftest fixture), and one test fixture, changed in the same change; no view, index or trigger names it (the
--     DROP COLUMN below fails if one did). Committed data migrations INSERT it, so this migration is ordered after
--     every one of them (CLAUDE.md rule 5; migrate_db.build_plan; derive the last:
--     grep -l -E 'INSERT INTO "?evidence_sources"?[^;]*\blanguage\b' scripts/migrations/data_* | sort | tail -1):
-- AFTER_DATA: 20261207035237

CREATE TEMP TABLE _172_seq AS SELECT name, seq FROM sqlite_sequence WHERE name = 'evidence_source_authors';

DROP VIEW "v_item_provenance";
DROP VIEW "v_evidence_authors";

CREATE TABLE "_172_new_evidence_source_authors" (
        id                  INTEGER PRIMARY KEY AUTOINCREMENT,
        ref_id              TEXT NOT NULL REFERENCES evidence_sources(ref_id),
        position            INTEGER NOT NULL,
        last_name           TEXT,
        first_name          TEXT,
        suffix              TEXT,
        orcid               TEXT,
        is_corporate        INTEGER NOT NULL DEFAULT 0,
        corporate_name      TEXT,
        corporate_name_en   TEXT,
        -- 'author': on the byline. 'contributor': credited by the source as a contributor (acknowledged co-researcher),
        -- not on the byline. Positions run per role (the UNIQUE below).
        role                TEXT NOT NULL DEFAULT 'author' CHECK (role IN ('author', 'contributor')),
        created_at          TEXT,
        created_by_session  TEXT, corporate_name_note TEXT,
        UNIQUE(ref_id, position, role)
    );

INSERT INTO "_172_new_evidence_source_authors" ("id", "ref_id", "position", "last_name", "first_name", "suffix", "orcid", "is_corporate", "corporate_name", "corporate_name_en", "role", "created_at", "created_by_session", "corporate_name_note")
  SELECT "id", "ref_id", "position", "last_name", "first_name", "suffix", "orcid", "is_corporate", "corporate_name", "corporate_name_en", "role", "created_at", "created_by_session", "corporate_name_note" FROM "evidence_source_authors";

DROP TABLE "evidence_source_authors";
ALTER TABLE "_172_new_evidence_source_authors" RENAME TO "evidence_source_authors";

CREATE INDEX idx_esa_ref_id ON evidence_source_authors(ref_id);
CREATE INDEX idx_esa_last   ON evidence_source_authors(last_name);
CREATE INDEX idx_esa_corp   ON evidence_source_authors(corporate_name);

INSERT INTO sqlite_sequence (name, seq)
  SELECT s.name, s.seq FROM _172_seq s
   WHERE s.name NOT IN (SELECT name FROM sqlite_sequence);
UPDATE sqlite_sequence SET seq = MAX(seq,
        (SELECT s.seq FROM _172_seq s WHERE s.name = sqlite_sequence.name))
  WHERE name IN (SELECT name FROM _172_seq);
DROP TABLE _172_seq;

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
     WHERE a.ref_id = e.ref_id AND a.role = 'author')                        AS author_display
FROM evidence_sources e;

CREATE VIEW v_item_provenance AS
SELECT
    bp.parameter_id,
    t.canonical_en              AS parameter_name,
    t.domain                    AS parameter_domain,
    ecs.specification_id,
    COALESCE(ecs.identity_code, ecs.icf_code, ecs.needs_code) AS lens_code,
    ecs.state                   AS cell_state,
    ecs.tier_basis,
    ecs.regulatory_stratum_only,
    csl.role                    AS source_role,
    es.ref_id,
    es.pub_title,
    -- POINTER, NOT COPY (migration 063). Was `es.author_display`, a writer-retired
    -- tombstone reading NULL. The authors have one home, evidence_source_authors, and
    -- v_evidence_authors renders it.
    va.author_display,
    es.pub_year,
    es.tier                     AS source_tier,
    es.evidence_type,
    es.verification_status,
    es.jurisdiction
FROM base_parameters bp
JOIN terms t                            ON t.term_id           = bp.term_id
JOIN "specifications" ecs               ON ecs.parameter_id    = bp.parameter_id
JOIN "specification_source_links" csl   ON csl.specification_id = ecs.specification_id
JOIN evidence_sources es                ON es.ref_id           = csl.ref_id
                                        AND es.superseded_by_ref_id IS NULL
LEFT JOIN v_evidence_authors va         ON va.ref_id           = es.ref_id
WHERE ecs.retired_at IS NULL
  AND bp.status = 'active';


ALTER TABLE evidence_sources DROP COLUMN language;

PRAGMA user_version = 172;
