-- 183_extraction_links_once.sql
--
-- specification_extraction_links repeated two things on every row: the exclusion reason, a long text that
-- few distinct values cover, and created_at / created_by_session, which are the specification's own
-- (rule 5: point, do not copy). Each reason is now held once, the links in a narrow table, and the old
-- name is a view returning the same six columns, so readers and writers name what they named before.
--
-- AFTER_DATA: 20261227024020
--   Older data migrations INSERT into the old table with their own stamps; they replay into it first.
-- VACUUM_AFTER
--   The file shrinks only when VACUUM rewrites it, which migrate_db.py runs once this has committed.

-- Abort, changing nothing, if a link holds a stamp that is not its specification's (or has none):
-- the view takes both from specifications, so that row would read differently.
CREATE TEMP TABLE m183_guard (
    differing INTEGER, CONSTRAINT link_stamps_are_the_specifications CHECK (differing = 0));
INSERT INTO m183_guard
SELECT COUNT(*) FROM specification_extraction_links l
  LEFT JOIN specifications s USING (specification_id)
 WHERE l.created_at IS NOT s.created_at OR l.created_by_session IS NOT s.created_by_session;
DROP TABLE m183_guard;

CREATE TABLE exclusion_reasons (
    reason_id INTEGER PRIMARY KEY,
    -- Why a figure did not govern. Free text by design: the reasons are the engine's own vocabulary.
    reason    TEXT NOT NULL UNIQUE
);
-- Numbered in the order first used, so a data migration merged later adds its new reasons after these.
INSERT INTO exclusion_reasons (reason)
SELECT exclusion_reason FROM specification_extraction_links WHERE exclusion_reason IS NOT NULL
 GROUP BY exclusion_reason ORDER BY MIN(specification_id), exclusion_reason;

CREATE TABLE specification_extraction_roles (
    specification_id INTEGER NOT NULL REFERENCES specifications(specification_id),
    extraction_id    INTEGER NOT NULL REFERENCES source_value_extractions(extraction_id),
    role             TEXT NOT NULL CHECK (role IN ('governing', 'conditioning', 'excluded')),
    reason_id        INTEGER REFERENCES exclusion_reasons(reason_id),
    PRIMARY KEY (specification_id, extraction_id),
    -- A reason is required for an exclusion and meaningless otherwise.
    CHECK ((role =  'excluded' AND reason_id IS NOT NULL)
        OR (role <> 'excluded' AND reason_id IS NULL))
) WITHOUT ROWID;

INSERT INTO specification_extraction_roles (specification_id, extraction_id, role, reason_id)
SELECT l.specification_id, l.extraction_id, l.role, r.reason_id
  FROM specification_extraction_links l
  LEFT JOIN exclusion_reasons r ON r.reason = l.exclusion_reason;

DROP TABLE specification_extraction_links;
CREATE INDEX idx_sxl_extraction ON specification_extraction_roles(extraction_id);

CREATE VIEW specification_extraction_links AS
SELECT l.specification_id,
       l.extraction_id,
       l.role,
       r.reason AS exclusion_reason,
       s.created_at,
       s.created_by_session
  FROM specification_extraction_roles l
  JOIN specifications s ON s.specification_id = l.specification_id
  LEFT JOIN exclusion_reasons r ON r.reason_id = l.reason_id;

-- The engine and the older data migrations INSERT the six columns. The two stamps are not stored, so a row
-- that names others than its specification's is refused rather than silently changed. The reason is added
-- only when new, without an OR clause: the outer statement's conflict clause would override one here.
CREATE TRIGGER trg_specification_extraction_links_insert
INSTEAD OF INSERT ON specification_extraction_links
BEGIN
    SELECT RAISE(ABORT, 'specification_extraction_links: created_at and created_by_session are read from the specification; this row names others, or no such specification')
     WHERE NOT EXISTS (SELECT 1 FROM specifications s
                        WHERE s.specification_id = NEW.specification_id
                          AND s.created_at = NEW.created_at
                          AND s.created_by_session = NEW.created_by_session);
    INSERT INTO exclusion_reasons (reason)
    SELECT NEW.exclusion_reason
     WHERE NEW.exclusion_reason IS NOT NULL
       AND NOT EXISTS (SELECT 1 FROM exclusion_reasons WHERE reason = NEW.exclusion_reason);
    INSERT INTO specification_extraction_roles (specification_id, extraction_id, role, reason_id)
    VALUES (NEW.specification_id, NEW.extraction_id, NEW.role,
            (SELECT reason_id FROM exclusion_reasons WHERE reason = NEW.exclusion_reason));
END;
