-- 180_issue_register.sql
-- SCHEMA migration (no research rows). The issue register the owner asked for on 2026-12-23 ("a register for future
-- fixing ... the same log row with a count of how many times it has occurred and a pointer to the session where it
-- occurred ... the in-session solution to be logged and registered in a table with a pointer to the relevant row in
-- issue register"); design: workplan/2026-12-23-research-routine/PLAN.md section 3. The register itself is the gaps
-- table, software category (the ruling of 2026-11-20 files open issues there); this adds what one gap row cannot hold.
--
-- gap_occurrences  one row per time a problem happened. issue_key gathers them: the shape of a refusal's message
--                  (scripts/audit/refusal_register.py signature) or the key the session gave the issue. source_key names
--                  the line in the session's file it was loaded from, so loading twice adds nothing.
-- gap_handfixes    one row per cell changed by hand because a tool could not, pointing at the problem that made it so.
-- v_issue_register one line per problem: how many times, in which sessions, first and last. The count is computed.
-- WRITER: db.py load-issues. READER: db.py issues.
--
-- base_units gains min and kelvin, two units whose quantity kind is already approved (GAP-447): 5 minutes to a break
-- area and a light source of 3300 kelvin were held back for want of them. The unit is spelled kelvin and not K because
-- live figures written K are a German luminance contrast (migration 174). Torque, speed, angle, frequency and counts
-- need a new quantity kind, which is an approval, not a migration.
--
-- source_clauses.notes: a corrected clause label (db.py correct-cell) keeps the label it replaced, as other tables do.

CREATE TABLE gap_occurrences (
    occurrence_id       INTEGER PRIMARY KEY AUTOINCREMENT,
    gap_id              TEXT NOT NULL REFERENCES gaps(gap_id),
    issue_key           TEXT NOT NULL CHECK (trim(issue_key) <> ''),
    occurred_in_session TEXT NOT NULL CHECK (occurred_in_session GLOB 'session_?*' AND occurred_in_session NOT GLOB '*.md'),
    occurred_at         TEXT NOT NULL CHECK (occurred_at GLOB '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]*'),
    tool                TEXT,       -- the script and verb, or the outside tool, that said it
    message             TEXT NOT NULL CHECK (trim(message) <> ''),
    command             TEXT,
    held_back           TEXT,
    source_key          TEXT NOT NULL,
    created_at          TEXT NOT NULL,
    created_by_session  TEXT NOT NULL,
    UNIQUE (occurred_in_session, source_key)
);
CREATE INDEX ix_gap_occurrences_gap ON gap_occurrences(gap_id);
CREATE INDEX ix_gap_occurrences_key ON gap_occurrences(issue_key);

CREATE TABLE gap_handfixes (
    handfix_id          INTEGER PRIMARY KEY AUTOINCREMENT,
    gap_id              TEXT NOT NULL REFERENCES gaps(gap_id),
    occurrence_id       INTEGER REFERENCES gap_occurrences(occurrence_id),
    fixed_in_session    TEXT NOT NULL CHECK (fixed_in_session GLOB 'session_?*' AND fixed_in_session NOT GLOB '*.md'),
    model               TEXT,
    table_name          TEXT NOT NULL,
    row_key             TEXT NOT NULL,
    column_name         TEXT NOT NULL,
    value_before        TEXT,
    value_after         TEXT,
    statement           TEXT NOT NULL,
    reason              TEXT NOT NULL CHECK (trim(reason) <> ''),
    recheck             TEXT,
    created_at          TEXT NOT NULL,
    created_by_session  TEXT NOT NULL
);
CREATE UNIQUE INDEX ux_gap_handfixes_change ON gap_handfixes
    (fixed_in_session, table_name, row_key, column_name, statement, COALESCE(value_before, ''), COALESCE(value_after, ''));
CREATE INDEX ix_gap_handfixes_gap ON gap_handfixes(gap_id);

CREATE VIEW v_issue_register AS
SELECT g.gap_id, g.priority, g.status, g.description,
       COUNT(*) AS occurrences,
       COUNT(DISTINCT o.occurred_in_session) AS session_count,
       GROUP_CONCAT(DISTINCT o.occurred_in_session) AS sessions,
       MIN(o.occurred_at) AS first_at, MAX(o.occurred_at) AS last_at,
       SUM(g.resolved_at IS NOT NULL AND o.occurred_at > g.resolved_at) AS since_closed,
       (SELECT COUNT(*) FROM gap_handfixes h WHERE h.gap_id = g.gap_id) AS handfixes
FROM gaps g JOIN gap_occurrences o ON o.gap_id = g.gap_id
GROUP BY g.gap_id;

ALTER TABLE source_clauses ADD COLUMN notes TEXT;

INSERT INTO base_units (unit, kind_id, factor_numerator, factor_denominator, figure_form, system, created_at, created_by_session) VALUES
 ('min',    'time',               60, 1, 'number', NULL, '2026-12-23 00:00', 'migration_180'),
 ('kelvin', 'colour_temperature',  1, 1, 'number', NULL, '2026-12-23 00:00', 'migration_180');

PRAGMA user_version = 180;
