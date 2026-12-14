-- 171_lens_link_connection_ref.sql
-- SCHEMA migration (no data). A contextual lens link may name the recorded source that establishes the connection
-- between the group and the figure (owner 2026-12-14: "Provide that optional column"; grep -n -F "Owner answers
-- 2026-12-14 (third)" references/project-standards.md, OD-140).
--
--   extraction_lens_links.connection_ref_id  TEXT REFERENCES evidence_sources(ref_id), nullable, last column
--   CHECK (connection_ref_id IS NULL OR basis = 'context')   only a contextual link has a connection to name; a link on
--                                                            the source's own words or its study's participants needs none
--   v_live_lens_links                                        recreated from its stored SQL with the column added last
--
-- WHAT IT MEANS. A `context` link with connection_ref_id NULL is THIN: nothing recorded in the repository establishes
-- the connection, which is evidence of absence in the repository and a call for targeted research and connection
-- mining (owner 2026-12-14, "This starts with evidence of absence ... a call for targeted research as well as for
-- mining connections"; "Thin is typically a call to perform more targeted research to interrogate the connection").
-- Filled, the figure keeps its own marker.
--
-- SUPERSEDED IN THE TABLE'S OWN COMMENT, which SQLite cannot edit in place: the basis comment "context  a code value
-- (tier 4 to 6) ..." above the CHECK on `basis`. The owner removed that tier limit on 2026-12-14 ("Remove this tier
-- limit"); a contextual link may sit on a figure of any tier. The comment is left as history; db.py's writer and its
-- help text carry the rule.
--
-- WHAT READS THE NEW COLUMN: db.py add-extraction (--lens-connection-ref) and add-lens-link (--connection-ref), which
-- refuse it beside a non-context basis and for a ref_id evidence_sources does not hold; scripts/assess/assess_cell.py,
-- which gives a value shown only through thin links the warning marker and names the thin figures in its result.
-- WHAT REACHES THE GUIDEBOOK WITHOUT IT: a figure shown for a group its source does not name, at its full marker, with
-- nothing to say whether any recorded source connects that group to it, and no list of the connections owed research.
--
-- Every existing row has the column NULL, so every row valid before is valid after. ADD COLUMN with a REFERENCES
-- clause and a NULL default is allowed in place; the CHECK is not tested against existing rows by SQLite, and holds
-- of them because the column is NULL on every one.

ALTER TABLE extraction_lens_links ADD COLUMN connection_ref_id TEXT REFERENCES evidence_sources(ref_id)
    CHECK (connection_ref_id IS NULL OR basis = 'context');

DROP VIEW IF EXISTS v_live_lens_links;
CREATE VIEW v_live_lens_links AS
SELECT k.link_id, k.extraction_id, k.identity_code, k.icf_code, k.needs_code,
       k.basis, k.basis_text, k.basis_reason, k.created_at, k.created_by_session, k.connection_ref_id
  FROM extraction_lens_links k
  JOIN source_value_extractions x ON x.extraction_id = k.extraction_id AND x.retired_at IS NULL
 WHERE k.retired_at IS NULL;

PRAGMA user_version = 171;
