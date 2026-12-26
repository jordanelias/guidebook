-- 182_same_case_judgment.sql
-- SCHEMA migration -- a session's judgment that one figure is about the same thing as another can be recorded.
-- Tooling (workplan/2026-12-26-answers-into-tools/VALUE-CHOICE-PLAN.md Part 7); no research rows.
--
-- WHY. A figure that asks more than a published answer may take that answer only once someone has judged it to be
-- about the same thing (the same element, setting and people); otherwise a special case becomes the general answer.
-- No relation word records that judgment: each of the eight records what the SOURCE says about another figure.
--
-- WHAT. extraction_relations.relation gains `same_case_as`, and a new column judged_reason holds why, required on that
-- relation and refused on every other. The edge always points at a row and is `stated` = 'inferred'. A judgment is
-- withdrawn, never deleted: a second new column, withdrawn_reason, set only on a same_case_as edge, says why, and every
-- reader of the relation ignores a row that has one. Read by assess_cell.judged_same_case; written by
-- `db.py relate-extraction`. Every existing row is copied as it stands.
--
-- SQLite cannot change a CHECK in place: create, copy, drop, rename (as 133). The two indexes and
-- v_derived_figure_check, which names the table, are recreated.
CREATE TEMP TABLE _182_seq AS SELECT name, seq FROM sqlite_sequence WHERE name = 'extraction_relations';

DROP VIEW v_derived_figure_check;

CREATE TABLE "_182_new_extraction_relations" (
  relation_id         INTEGER PRIMARY KEY AUTOINCREMENT,

  -- THE FIGURE THIS EDGE QUALIFIES. NOT NULL and a real FK -- an edge naming no source
  -- row describes nothing. No UNIQUE index touches this column alone: one extraction may
  -- carry several comparator edges (a ramp slope is both condition_on a run-length limit
  -- AND audited_against a code's stated maximum), and collapsing that to one row per
  -- extraction would force a choice this table exists to avoid forcing.
  from_extraction_id  INTEGER NOT NULL REFERENCES source_value_extractions(extraction_id),

  -- WHAT KIND OF COMPARISON THIS EDGE IS. Nine values; the CHECK is the vocabulary
  -- (CLAUDE.md section 4) and this is only its meaning, one line each.
  --   tested_at        -- the source physically measured its subjects at/against this
  --                      referent -- REF-00973's four ramp slopes were each tested_at a
  --                      named gradient.
  --   audited_against  -- the source measured whether subjects could perform WITHIN a
  --                      referent's own stated limit, rather than measuring an
  --                      independent value -- REF-00971's "existing standards".
  --   confirms         -- an independent measurement agrees with the referent's value.
  --   insufficient     -- the source asserts the referent's value is NOT ENOUGH for the
  --                      population or task in question -- REF-00784's 10-100% figure.
  --   exceeds          -- the source asserts the referent's value is more than needed.
  --   delta_over       -- the source states an increment relative to a baseline rather
  --                      than an absolute figure -- REF-00976's "more than thirty
  --                      centimetres of enlargement over the surveyed stock".
  --   condition_on     -- this figure only holds given a second figure this project also
  --                      holds as a row -- a slope given its run-length limit.
  --   derived_from     -- this figure is computed from the referent, never read off a
  --                      source -- always paired with input_role below and always a row
  --                      referent, never a label; see the CHECK immediately following.
  --   same_case_as     -- a SESSION judged this figure to be about the same thing as the referent (the same
  --                      element, in the same setting, for the same people). Not the source's claim: the
  --                      project's judgment, with its reason in judged_reason. Always a row referent.
  relation            TEXT NOT NULL CHECK (relation IN (
                        'tested_at', 'audited_against', 'confirms', 'insufficient',
                        'exceeds', 'delta_over', 'condition_on', 'derived_from',
                        'same_case_as')),

  -- THE REFERENT, HALF A: a row this project already holds. Nullable -- see to_label.
  -- Self-joins to the same table this column sits on, which is why the identity CHECK
  -- below refuses an edge from a row to itself.
  to_extraction_id    INTEGER REFERENCES source_value_extractions(extraction_id),

  -- THE REFERENT, HALF B: prose naming what to_extraction_id would otherwise point at,
  -- for a referent this project has not captured as its own row -- a code clause never
  -- extracted on its own parameter, a source's private baseline sample, or a referent the
  -- source itself never names. Exactly one of this column and to_extraction_id is set on
  -- every row; the CHECK enforcing that sits with the rest below, not here, because it
  -- names both columns together.
  to_label            TEXT,

  -- WHAT SORT OF THING to_label NAMES, when it is set. Meaningless and left NULL when
  -- the referent is a row instead -- a row already carries this information in its own
  -- data.
  --   standard      -- a code, guideline or published standard's own stated figure.
  --   own_sample    -- the source's own baseline measurement of its own subjects or
  --                   stock, as in REF-00976's surveyed housing.
  --   prior_source  -- an earlier study or publication, distinct from a code and from the
  --                   citing source's own sample.
  --   unnamed       -- the source itself does not say what the referent is. See the
  --                   `stated` column: this value and 'unnamed' there always travel
  --                   together, by CHECK.
  to_kind             TEXT CHECK (to_kind IS NULL OR to_kind IN (
                        'standard', 'own_sample', 'prior_source', 'unnamed')),

  -- HOW EXPLICITLY THE SOURCE ITSELF NAMES THE REFERENT -- independent of whether this
  -- project could resolve it to a row. NOT NULL: every edge takes a position on this.
  --   named     -- the source identifies the referent by name (a code number, an author,
  --              a described sample).
  --   unnamed   -- the source gestures at a referent ("existing standards") without
  --              naming which one. Never a row referent -- see the CHECK below; naming
  --              nothing is not the same claim as naming a specific row.
  --   inferred  -- the source names no referent at all and this project supplied one from
  --              context (a code the jurisdiction and date make unambiguous). The
  --              weakest of the three and the one most likely to need revisiting.
  stated              TEXT NOT NULL CHECK (stated IN ('named', 'unnamed', 'inferred')),

  -- WHICH SIDE OF A DERIVATION this edge supplies. Meaningful only for relation =
  -- 'derived_from', enforced by CHECK -- every other relation leaves it NULL.
  --   base    -- the starting figure the derived value is computed from.
  --   delta   -- the increment added to (or subtracted from) the base.
  --   factor  -- a multiplier applied to the base, for a derivation `v_derived_figure_check`
  --            does not itself recompute -- that view covers base+delta only; a
  --            factor-based derivation is a known residual, not a silent gap, recorded
  --            here rather than built speculatively (CLAUDE.md section 8).
  input_role          TEXT CHECK (input_role IS NULL OR input_role IN ('base', 'delta', 'factor')),

  -- THE SOURCE'S OWN WORDS FOR THE COMPARISON, NOT NULL. Mirrors the verbatim discipline
  -- `observed_terms.context_quote` and `db.py add-extraction`'s required `--claim-text`
  -- already carry on this project's other judgment-stage rows: a comparator asserted with
  -- nothing of the source's own phrasing behind it is not a comparator this project has
  -- actually read.
  quote               TEXT NOT NULL,

  notes               TEXT,

  -- WHY A SESSION JUDGED THIS FIGURE TO BE ABOUT THE SAME THING AS THE FIGURE IT POINTS AT (migration 182).
  -- Set on a same_case_as edge and on no other. The edge is this project's judgment, never the source's claim, so
  -- `stated` is 'inferred' on it; `quote` is the passage of the judged figure's own source that shows what it covers.
  judged_reason       TEXT,

  -- WHY THE JUDGMENT WAS WITHDRAWN (migration 182). NULL = it stands. A withdrawn edge stays as history and is read
  -- by nothing; the pair may be judged again in a new row.
  withdrawn_reason    TEXT,

  created_at          TEXT NOT NULL,
  created_by_session  TEXT NOT NULL,

  -- A judgment carries its reason and is marked as ours; a reason on any other relation means nothing.
  CHECK ((relation = 'same_case_as' AND judged_reason IS NOT NULL AND length(trim(judged_reason)) > 0
          AND stated = 'inferred')
         OR (relation <> 'same_case_as' AND judged_reason IS NULL)),

  -- Only a judgment is withdrawn, and never without saying why.
  CHECK (withdrawn_reason IS NULL OR (relation = 'same_case_as' AND length(trim(withdrawn_reason)) > 0)),

  -- An edge cannot compare a figure to itself.
  CHECK (to_extraction_id IS NULL OR to_extraction_id <> from_extraction_id),

  -- The referent is named as a row or as a label; never as both at once and never as
  -- neither, or the edge would point at two things or at nothing.
  CHECK ((to_extraction_id IS NULL) <> (to_label IS NULL)),

  -- You cannot be conditioned by, or computed from, a figure that does not exist as a
  -- row: condition_on and derived_from both require a resolvable to_extraction_id, and so does same_case_as.
  CHECK (relation NOT IN ('condition_on', 'derived_from', 'same_case_as') OR to_extraction_id IS NOT NULL),

  -- input_role names which side of a derivation this edge is, so it is meaningless
  -- outside relation = 'derived_from' and mandatory inside it.
  CHECK (
    (relation = 'derived_from' AND input_role IS NOT NULL)
    OR (relation <> 'derived_from' AND input_role IS NULL)
  ),

  -- An unnamed referent cannot simultaneously be one specific known row: if the source
  -- does not say what it is, this project cannot have resolved it to a row either.
  CHECK (stated <> 'unnamed' OR to_extraction_id IS NULL),

  -- Calling the referent's kind 'unnamed' is a claim about how the source stated it, so
  -- it must agree with the stated column rather than disagree with it.
  CHECK (to_kind IS NULL OR to_kind <> 'unnamed' OR stated = 'unnamed')
);

INSERT INTO "_182_new_extraction_relations" (relation_id, from_extraction_id, relation, to_extraction_id, to_label, to_kind, stated, input_role, quote, notes, created_at, created_by_session)
SELECT relation_id, from_extraction_id, relation, to_extraction_id, to_label, to_kind, stated, input_role, quote, notes, created_at, created_by_session FROM extraction_relations;

DROP TABLE extraction_relations;
ALTER TABLE "_182_new_extraction_relations" RENAME TO extraction_relations;

DELETE FROM sqlite_sequence WHERE name = 'extraction_relations';
INSERT INTO sqlite_sequence (name, seq) SELECT name, seq FROM _182_seq;
DROP TABLE _182_seq;

CREATE UNIQUE INDEX idx_xr_identity ON extraction_relations(
  from_extraction_id, relation, COALESCE(to_extraction_id, -1), COALESCE(to_label, ''))
  WHERE withdrawn_reason IS NULL;                 -- one STANDING edge per fact; a withdrawn judgment can be restated
CREATE INDEX idx_xr_to ON extraction_relations(to_extraction_id);

CREATE VIEW v_derived_figure_check AS
SELECT
    d.extraction_id                                              AS derived_id,
    CAST(d.claimed_value AS REAL)                                 AS stored,
    CAST(b.claimed_value AS REAL)                                 AS base_value,
    CAST(e.claimed_value AS REAL)                                 AS delta_value,
    CAST(b.claimed_value AS REAL) + CAST(e.claimed_value AS REAL) AS recomputed
FROM source_value_extractions d
JOIN extraction_relations rb
  ON rb.from_extraction_id = d.extraction_id
 AND rb.relation = 'derived_from'
 AND rb.input_role = 'base'
JOIN source_value_extractions b ON b.extraction_id = rb.to_extraction_id
JOIN extraction_relations rd
  ON rd.from_extraction_id = d.extraction_id
 AND rd.relation = 'derived_from'
 AND rd.input_role = 'delta'
JOIN source_value_extractions e ON e.extraction_id = rd.to_extraction_id
WHERE d.figure_role = 'derived'
  AND d.claimed_value GLOB '*[0-9]*' AND d.claimed_value NOT GLOB '*[^0-9.eE+-]*'
  AND b.claimed_value GLOB '*[0-9]*' AND b.claimed_value NOT GLOB '*[^0-9.eE+-]*'
  AND e.claimed_value GLOB '*[0-9]*' AND e.claimed_value NOT GLOB '*[^0-9.eE+-]*'
  AND d.claimed_unit = b.claimed_unit
  AND d.claimed_unit = e.claimed_unit;

PRAGMA user_version = 182;
