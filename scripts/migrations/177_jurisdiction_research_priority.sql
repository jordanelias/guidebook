-- 177_jurisdiction_research_priority.sql
-- SCHEMA migration (no data). The research design of 2026-12-15 (workplan/2026-12-15-autonomous-research-design/DESIGN.md
-- §3.3, §6.1 rank 5).
--
-- base_jurisdictions.research_priority  TEXT, nullable: the owner's research-priority group of a jurisdiction, one of the
-- groups the owner named in "Owner answer 2026-12-15 (third)" (OD-160). NULL is a jurisdiction in no group. The vocabulary
-- is this CHECK; code reads it with dbcore.schema_choices, never a list.
-- base_jurisdictions.research_priority_ref  TEXT, nullable: the ledger heading of the owner entry that set it, kept in the
-- row it changed, as set-pair-scope keeps scope_approval_ref (OD-155, "Record the reason").
-- WRITER: db.py set-research-priority, which verifies the heading is the owner's (`_owner_approval`). The values are data,
-- written through that verb by the data pull request, not here: no code or group is typed into this migration.
-- READER: db.py worklist's tie-break (design §3.1 key 3), built in rank 2.
-- WHAT REACHES THE GUIDEBOOK WITHOUT IT: research ordered with the owner's stated groups ignored.

ALTER TABLE base_jurisdictions ADD COLUMN research_priority TEXT
    CHECK (research_priority IS NULL OR research_priority IN ('P1', 'P2', 'P3'));
ALTER TABLE base_jurisdictions ADD COLUMN research_priority_ref TEXT;

PRAGMA user_version = 177;
