-- 181_unit_millisecond.sql
-- SCHEMA migration (no research rows). base_units gains ms, a unit of the approved kind time (GAP-963): a reverberation
-- time or a sound's early part is often written in milliseconds, and such a figure could stand in words only.

INSERT INTO base_units (unit, kind_id, factor_numerator, factor_denominator, figure_form, system, created_at, created_by_session) VALUES
 ('ms', 'time', 1, 1000, 'number', NULL, '2026-12-25 00:00', 'migration_181');

PRAGMA user_version = 181;
