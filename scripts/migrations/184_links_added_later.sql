-- 184_links_added_later.sql
--
-- A determination whose answer comes back unchanged, with figures only added since, keeps its row and gains the
-- new links instead of being retired and written again with its whole list (owner 2026-12-27, OD-203). A link
-- added that way carries its own stamp; an empty stamp means the link was written with the determination and is
-- read from it, as before.

ALTER TABLE specification_extraction_roles ADD COLUMN added_at TEXT;
ALTER TABLE specification_extraction_roles ADD COLUMN added_by_session TEXT;

DROP VIEW specification_extraction_links;       -- its trigger goes with it
CREATE VIEW specification_extraction_links AS
SELECT l.specification_id,
       l.extraction_id,
       l.role,
       r.reason AS exclusion_reason,
       COALESCE(l.added_at, s.created_at) AS created_at,
       COALESCE(l.added_by_session, s.created_by_session) AS created_by_session
  FROM specification_extraction_roles l
  JOIN specifications s ON s.specification_id = l.specification_id
  LEFT JOIN exclusion_reasons r ON r.reason_id = l.reason_id;

-- The reason is added only when new, without an OR clause: the outer statement's conflict clause would override
-- one here.
CREATE TRIGGER trg_specification_extraction_links_insert
INSTEAD OF INSERT ON specification_extraction_links
BEGIN
    SELECT RAISE(ABORT, 'specification_extraction_links: no such specification, or a link with no created_at and created_by_session')
     WHERE NEW.created_at IS NULL OR NEW.created_by_session IS NULL
        OR NOT EXISTS (SELECT 1 FROM specifications s WHERE s.specification_id = NEW.specification_id);
    INSERT INTO exclusion_reasons (reason)
    SELECT NEW.exclusion_reason
     WHERE NEW.exclusion_reason IS NOT NULL
       AND NOT EXISTS (SELECT 1 FROM exclusion_reasons WHERE reason = NEW.exclusion_reason);
    INSERT INTO specification_extraction_roles
           (specification_id, extraction_id, role, reason_id, added_at, added_by_session)
    SELECT s.specification_id, NEW.extraction_id, NEW.role,
           (SELECT reason_id FROM exclusion_reasons WHERE reason = NEW.exclusion_reason),
           CASE WHEN NEW.created_at IS s.created_at AND NEW.created_by_session IS s.created_by_session
                THEN NULL ELSE NEW.created_at END,
           CASE WHEN NEW.created_at IS s.created_at AND NEW.created_by_session IS s.created_by_session
                THEN NULL ELSE NEW.created_by_session END
      FROM specifications s WHERE s.specification_id = NEW.specification_id;
END;

PRAGMA user_version = 184;
