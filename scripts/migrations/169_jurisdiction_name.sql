-- 169_jurisdiction_name.sql
-- SCHEMA migration -- base_jurisdictions gets the jurisdiction's English name.
--
-- WHY. The table held codes only, so no reader could say what `BD` or `HR` is without leaving the database. Owner,
-- 2026-12-02: "base jurisdictions needs to have actual country name" (references/project-standards.md, "Owner
-- statements 2026-12-02 -- base jurisdictions carry the country name ..."). One value per cell: one new column, the
-- name and nothing else.
--
--   name_en  the jurisdiction's name in English, as the owner reads it. NULL only for a row written before this
--            column; db.py add-jurisdiction refuses a new row without it, and db.py name-jurisdiction fills a held
--            one. The CHECK admits NULL (so the column can be added to a table that holds rows) and refuses a blank
--            or untrimmed name.
--
-- ADD COLUMN, no rebuild: no column is renamed or dropped and no CHECK is changed, so no later data migration can
-- fail against it and no AFTER_DATA line is needed. The names themselves are a DATA migration (rule 10), after this
-- one.

ALTER TABLE base_jurisdictions ADD COLUMN name_en TEXT
    CHECK (name_en IS NULL OR (trim(name_en) <> '' AND name_en = trim(name_en)));

PRAGMA user_version = 169;
