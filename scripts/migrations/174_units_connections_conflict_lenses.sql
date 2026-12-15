-- 174_units_connections_conflict_lenses.sql
-- SCHEMA migration (no research rows). Three premise-check items (workplan/2026-12-14-premise-check-remediation,
-- PLAN.md §2, batch B2; RECHECK-1 and RECHECK-2 re-derived each on 2026-12-15).
--
-- F27. base_units gains the units the live figures already state whose quantity kind is a row of base_quantity_kinds
-- and whose scale is the kind's own, so each is that kind's canonical unit (factor 1):
--   N       force                 (door opening and operating forces)
--   s       time                  (reverberation time)
--   dB      sound_level           (background and signal levels)
--   points  luminous_reflectance  (a light reflectance value difference, stated in LRV points)
-- From now on db.py add-extraction and amend-extraction refuse a claimed_unit that is not a row of base_units.
-- Derive the units the live figures state that are still outside it (they are PR-4's repairs, not this migration's):
--   SELECT claimed_unit, COUNT(*) FROM source_value_extractions WHERE retired_at IS NULL AND claimed_unit IS NOT NULL
--   AND claimed_unit NOT IN (SELECT unit FROM base_units) GROUP BY 1;
-- NOT ADDED, each for a reason the next reader must not have to rediscover:
--   K         the live K figures are a German luminance contrast (DIN 32975 `K`, values 0 to 1), not kelvin; a K row
--             under colour_temperature would read them as a colour temperature.
--   degrees   OD-24 (delegated resolution 2026-11-12) and migration 143 define an angle in degrees as a NOTATION of the
--             gradient kind, "not kinds of their own"; it is the arctangent of the gradient, so no exact factor puts it
--             on that kind (migration 149). An `angle` kind would contradict the recorded resolution: that is a question
--             for the owner or a delegated adjudicator, not a migration.
--   dBA, point, cm/m   a second spelling of a scale whose kind already has its factor-1 unit (ux_base_units_canonical
--             allows one); `cm/m` is exactly `%`. Their rows are repaired to the registered spelling in PR-4.
-- WHAT REACHES THE GUIDEBOOK WITHOUT IT: a condition, a language's word or a second spelling held in the unit cell, and
-- one scale read as "different units", so figures that agree are not composed.
--
-- F51. connections.opus_reviewed is dropped. Its only writer (db.py add-connection) set the constant 0, so the column
-- could never record a review and read as one owed. No data migration names it (git grep -l opus_reviewed --
-- 'scripts/migrations/data_*' -> none) and no view or trigger reads it, so a plain DROP COLUMN, unordered, suffices.
--
-- F53. conflicts is re-keyed from pop_a/pop_b (the identity lens only) to the three disability lenses on each side
-- (owner ruling 2026-08-28: three lens columns, one CHECK, real FKs; D-0182: at least one per side). The table is empty
-- and no data migration inserts into it (git grep -l 'INTO conflicts' -- 'scripts/migrations/data_*' -> none); the
-- guard below aborts if a row exists. The pair is unordered: the writer (db.py add-conflict) orders the two sides, and
-- the CHECK holds the order, which also refuses a side against itself. The dedup index reads a NULL lens as ''.
-- `ALL` is not an identity (OD-31) and stays refused by the writer: a side that is not restricted by identity names
-- its ICF code or access need and leaves the identity blank.

INSERT INTO base_units (unit, kind_id, factor_numerator, factor_denominator, figure_form, system, created_at, created_by_session) VALUES
 ('N',      'force',                1, 1, 'number', NULL, '2026-12-15 00:00', 'migration_174'),
 ('s',      'time',                 1, 1, 'number', NULL, '2026-12-15 00:00', 'migration_174'),
 ('dB',     'sound_level',          1, 1, 'number', NULL, '2026-12-15 00:00', 'migration_174'),
 ('points', 'luminous_reflectance', 1, 1, 'number', NULL, '2026-12-15 00:00', 'migration_174');

ALTER TABLE connections DROP COLUMN opus_reviewed;

CREATE TABLE _conflicts_must_be_empty (n INTEGER NOT NULL CHECK (n = 0));
INSERT INTO _conflicts_must_be_empty SELECT COUNT(*) FROM conflicts;
DROP TABLE _conflicts_must_be_empty;

DROP TABLE conflicts;
CREATE TABLE conflicts (
    conflict_id         TEXT PRIMARY KEY,
    domain              TEXT NOT NULL,
    parameter_id        INTEGER REFERENCES base_parameters(parameter_id),
    identity_code_a     TEXT REFERENCES "base_taxonomy_identity"(identity_code),
    icf_code_a          TEXT REFERENCES base_icf(icf_code),
    needs_code_a        TEXT REFERENCES access_needs(need_code),
    identity_code_b     TEXT REFERENCES "base_taxonomy_identity"(identity_code),
    icf_code_b          TEXT REFERENCES base_icf(icf_code),
    needs_code_b        TEXT REFERENCES access_needs(need_code),
    status              TEXT NOT NULL
                        CHECK(status IN (
                            'ACTIVE','PROPOSED','DEFERRED','RESOLVED-EVIDENCE',
                            'RESOLVED-CONSENSUS','UNRESOLVED','CLOSED','RETIRED',
                            'SUPERSEDED'
                        )),
    resolution          TEXT,
    evidence            TEXT,
    gap_id              TEXT REFERENCES gaps(gap_id),
    source_skill        TEXT NOT NULL DEFAULT 'cross-population-conflict-mapper',
    created_at          TEXT NOT NULL,
    created_by_session  TEXT NOT NULL,
    updated_at          TEXT NOT NULL,
    updated_by_session  TEXT NOT NULL,
    CHECK (COALESCE(identity_code_a, icf_code_a, needs_code_a) IS NOT NULL),
    CHECK (COALESCE(identity_code_b, icf_code_b, needs_code_b) IS NOT NULL),
    CHECK ((COALESCE(identity_code_a, ''), COALESCE(icf_code_a, ''), COALESCE(needs_code_a, ''))
         < (COALESCE(identity_code_b, ''), COALESCE(icf_code_b, ''), COALESCE(needs_code_b, '')))
);
CREATE INDEX idx_conflicts_status ON conflicts(status);
CREATE UNIQUE INDEX idx_conflicts_dedup ON conflicts(parameter_id,
    COALESCE(identity_code_a, ''), COALESCE(icf_code_a, ''), COALESCE(needs_code_a, ''),
    COALESCE(identity_code_b, ''), COALESCE(icf_code_b, ''), COALESCE(needs_code_b, ''));

PRAGMA user_version = 174;
