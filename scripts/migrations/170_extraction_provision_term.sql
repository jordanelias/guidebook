-- 170_extraction_provision_term.sql
-- SCHEMA migration (no data). A source's statement about a provision is an extraction row that names the provision's
-- term and no parameter (owner 2026-12-09, "...it's evidence? just add a column if need be?"; grep -n -F "it's
-- evidence? just add a column" references/project-standards.md). It closes the [OPEN] of the sixth owner statement of
-- 2026-12-07 on where a provision's content lives; that entry's rule stands: a parameter is quantitative, a provision
-- is qualitative or spatial, and a provision's guidance is not filed under a parameter to fit this table.
--
--   parameter_id       INTEGER NOT NULL REFERENCES base_parameters  ->  nullable
--   provision_term_id  TEXT REFERENCES terms(term_id)               (new, last column)
--   CHECK ((parameter_id IS NULL) <> (provision_term_id IS NULL))   a parameter or a provision term, exactly one
--   CHECK (provision_term_id IS NULL OR claim_type IN ('qualitative', 'framework', 'absent'))
--                                                                   a figure has a parameter; a provision row has none
-- Every existing row names a parameter and no provision term, so every row valid before is valid after.
--
-- WHAT READS THE NEW COLUMN: db.py add-extraction (--provision-term-id, the alternative to --parameter-id; it refuses
-- both, neither, a term terms does not hold, and claim_type numerical or range, before the CHECKs could), its copy check
-- and its sibling note; amend-extraction, which holds it as part of the row's key (a statement about another provision
-- is another row); scripts/audit/verified_scan_integrity.py and scripts/audit/extraction_follow_up_audit.py, which name
-- a provision row's subject by it; the frozen-row trigger below. The render reader is an item page pointing at its
-- provision terms with the statements that say so (sixth entry, reading 5), not built yet.
-- WHAT REACHES THE GUIDEBOOK WITHOUT IT: a provision's placement or installation guidance either held only as an
-- observed phrase, with no claim, locator, verification status or translation pairing, or filed under a quantitative
-- parameter to fit the NOT NULL column, where the engine would gather it as that parameter's evidence.
--
-- SQLite cannot drop a NOT NULL or add a table CHECK in place, so the table is rebuilt by migration 168's recipe,
-- GENERATED from the live DDL (sqlite_master), never retyped, with the substitutions above: build under a temporary
-- name, copy by column name, DROP the old, RENAME the new, so the inbound keys keep naming the table (derived with
-- PRAGMA foreign_key_list over every table: extraction_relations from_ and to_extraction_id,
-- specification_extraction_links, connection_targets, extraction_follow_ups, extraction_lens_links); recreate the four
-- indexes and the four triggers from their stored SQL, the one change being provision_term_id added last to the column
-- list of trg_sve_retired_row_frozen (a retired row's subject is frozen like its parameter_id); then the views from
-- their stored SQL, verbatim. The views are the transitive closure over sqlite_master of views whose SQL names the
-- table (word-boundary match, iterated to a fixpoint), dropped first because SQLite refuses a rename while a view is
-- unresolvable. No trigger on another table names it. The table is AUTOINCREMENT: its sqlite_sequence floor is captured
-- first and restored as a maximum.
--
-- A ROW WITH parameter_id NULL, view by view (each read from its stored SQL):
--   v_scan_ledger            DROPS IT, rightly: the ledger is (source x active parameter), matched on
--                            x.parameter_id = b.parameter_id. A provision statement is no reading of a parameter, so it
--                            earns no pair EXTRACTED or STATED-ABSENT.
--   v_reading_owed           DROPS IT, rightly: it reads v_scan_ledger only.
--   v_deferred_acts          DROPS IT, rightly: its reading arm reads v_reading_owed only.
--   v_value_independence     DROPS IT, rightly (inner join on base_parameters): independent roots are counted per
--                            parameter's value, and a provision row states none.
--   v_coverage_parameter_via_admission  DROPS IT, rightly: a search reaches a parameter through a figure of that
--                            parameter (the `reached` CTE carries x.parameter_id; NULL matches no parameter).
--   v_unregistered_roots     DROPS IT (inner join on base_parameters). Left so: no code reads the view (derive:
--                            git grep -l v_unregistered_roots -- scripts skills .claude), its 'unregistered' arm is held
--                            by the root_id FK, and widening an unread view is apparatus with no reader (CLAUDE.md 8).
--   v_root_id_conflicts      KEEPS IT, rightly: a root attributed two ways is a conflict whatever the row's subject.
--   v_live_lens_links        KEEPS IT, rightly: a provision statement is stated in a lens like any other row.
--   v_derived_figure_check   KEEPS IT, harmlessly: it reads derived rows, which are numerical and so never provision
--                            rows (the second CHECK).
--   v_determination_provenance  KEEPS IT if linked: it joins the figure by specification_extraction_links and takes
--                            the parameter from the specification; the one writer of those links (assess_cell.py)
--                            gathers by x.parameter_id = ?, so a provision row is never linked.
--
-- ORDER. The last committed data migration that writes this table
-- (for f in scripts/migrations/data_*.sql; do grep -qiE '(INSERT INTO|UPDATE|DELETE FROM) +"?source_value_extractions\b' $f && basename $f; done | sort | tail -1)
-- follows the last existing cutoff (grep -h '^-- AFTER_DATA:' scripts/migrations/*.sql | sort -u | tail -1), so without
-- a marker a rebuild would rebuild this table before those rows exist. They would still replay (each names its columns
-- and a parameter_id), but the marker below makes the rebuild run this migration on the same rows the canonical
-- database held when it was applied.
-- AFTER_DATA: 20261207035237

CREATE TEMP TABLE _170_seq AS SELECT name, seq FROM sqlite_sequence WHERE name = 'source_value_extractions';

DROP VIEW "v_deferred_acts";
DROP VIEW "v_reading_owed";
DROP VIEW "v_determination_provenance";
DROP VIEW "v_coverage_parameter_via_admission";
DROP VIEW "v_root_id_conflicts";
DROP VIEW "v_unregistered_roots";
DROP VIEW "v_value_independence";
DROP VIEW "v_scan_ledger";
DROP VIEW "v_live_lens_links";
DROP VIEW "v_derived_figure_check";

CREATE TABLE "_170_new_source_value_extractions" (
  extraction_id          INTEGER PRIMARY KEY AUTOINCREMENT,

  -- THE HAND-OFF KEY (D-0168; pinned by the blocking judgment_handoff_shape check):
  -- NOT NULL, a real FK at the evidence item, and NO UNIQUE index over it anywhere.
  ref_id                 TEXT NOT NULL REFERENCES evidence_sources(ref_id),

  -- The slug this extraction was mined under: HISTORY. No writer sets it after migration 114 (the scan
  -- contract, LED-195: a slug guides what is searched, not what is read from a source), so it is NULL on every
  -- later row. The admission record is source_slug_links.
  slug                   TEXT REFERENCES slugs(slug),

  -- THE SUBJECT (owner 2026-08-26): a parameter, or since migration 170 a provision term (provision_term_id,
  -- below); exactly one of the two (owner 2026-12-09). Was nullable with `parameter` /
  -- `parameter_canonical` beside it; a NOT NULL free-text parameter NAME sitting next to
  -- a mandatory pointer at the registry that holds that same name is the dual home rule 5
  -- forbids. The name is reached: base_parameters.term_id -> terms.canonical_en.
  --
  -- AND THE VERBATIM PHRASE IS NOT LOST WITH IT. `parameter` was documented (schemas/
  -- source_value_extraction.py) as "the SOURCE's own phrase for what it measures,
  -- verbatim and unjudged (R11/D-0173)". That fact already has a purpose-built home with
  -- a live writer and 33 live rows: `observed_terms.surface_form`, whose own DDL comment
  -- reads "The phrase EXACTLY as the source writes it. Not normalised, not translated,
  -- not mapped. R11 forbids back-translation and this is where that starts" -- keyed
  -- UNIQUE (ref_id, surface_form, language), with `locator` and `context_quote`, written
  -- by `db.py observe-term` and adjudicated by `adjudicate-term` (migration 068, D-0173).
  -- CLAUDE.md §6 orders exactly that split: "harvest concepts at evidence (db.py
  -- observe-term, verbatim and unjudged), adjudicate at judgment." `parameter` was the
  -- duplicate, and an UNREALISED one -- 0 rows, no writer, ever. Clause-level verbatim
  -- survives here in `claim_text` ("exact source phrasing") plus `source_section` and the
  -- 16 `loc_*` columns.
  --
  -- KNOWN RESIDUAL, stated rather than papered over: an extraction cannot say WHICH of
  -- its source's observations it was read from. Closing that is an `observation_id`
  -- pointer, and it is NOT added here because nothing would read it -- "an unread field,
  -- an uncalled script and an unregistered check are the same defect" (CLAUDE.md §8). Add
  -- it in the change that gives it a reader.
  parameter_id           INTEGER REFERENCES base_parameters(parameter_id),

  -- THE THREE LENSES: HISTORY since migration 131 (OR-1c). A figure's lens is a set of rows in
  -- extraction_lens_links, read through v_live_lens_links; these four columns are held NULL by the CHECK
  -- at the foot of this table and are never written again. They are kept because committed data
  -- migrations INSERT them (CLAUDE.md rule 5: a column a committed data migration INSERTs can never be
  -- dropped). Until 131 they were real typed FKs, one per lens (owner 2026-08-28, replacing
  -- `population_code` and the free-text `population_label`), under D-0182's "at least one" CHECK.
  identity_code          TEXT REFERENCES "base_taxonomy_identity"(identity_code),
  icf_code               TEXT REFERENCES base_icf(icf_code),
  needs_code             TEXT REFERENCES access_needs(need_code),

  jurisdiction           TEXT,
  setting                TEXT,

  claim_type             TEXT NOT NULL
                           CHECK (claim_type IN ('numerical','range','qualitative','framework','absent')),
  claimed_value          TEXT,
  claimed_unit           TEXT,
  claim_text             TEXT,
  source_section         TEXT,

  -- Value genealogy / independence substrate (DR-2026-07-13 H1), carried across
  -- unchanged. v_value_independence counts distinct roots over these.
  root_id                TEXT REFERENCES external_root_registry(root_id),   -- registry-only (R24); an in-corpus root is root_ref_id
  root_type              TEXT
                           CHECK (root_type IN (
                             'measurement_primary', 'participatory_finding',
                             'committee_assertion', 'derived_calculation', 'untraced')),
  root_ref_id            TEXT REFERENCES evidence_sources(ref_id),
  echo_of                TEXT,
  measurement_paradigm   TEXT
                           CHECK (measurement_paradigm IN (
                             'swept_path_dynamic', 'static_turning_circle', 'static_clearance',
                             'anthropometric_percentile', 'instrumented_physical_measurement',
                             'route_metric', 'field_observation', 'participatory_spatial',
                             'stated_unmeasured')),
  device_class           TEXT
                           CHECK (device_class IN (
                             'manual_self_propelled', 'manual_attendant', 'power_chair', 'scooter',
                             'bariatric_manual', 'bariatric_power', 'walker_rollator',
                             'lower_limb_prosthesis', 'crutches', 'cane',
                             'mixed', 'not_device_scoped')),
  root_population_note   TEXT,
  root_classification_basis TEXT,
  contested              INTEGER NOT NULL DEFAULT 0
                           CHECK (contested IN (0, 1)),
  file_anchor            TEXT,

  -- Pinpoint locator hierarchy (migration 053), carried across unchanged. These are the
  -- clause-level address that makes D-0168's 1:N fan-out legible: NBC 3.8's many clauses
  -- are many rows, and these columns are what tells them apart.
  locator_scheme         TEXT,
  loc_division           TEXT,
  loc_part               TEXT,
  loc_section            TEXT,
  loc_subsection         TEXT,
  loc_paragraph          TEXT,
  loc_clause             TEXT,
  loc_subclause          TEXT,
  loc_division_end       TEXT,
  loc_part_end           TEXT,
  loc_section_end        TEXT,
  loc_subsection_end     TEXT,
  loc_paragraph_end      TEXT,
  loc_clause_end         TEXT,
  loc_subclause_end      TEXT,
  loc_note               TEXT,

  extraction_method      TEXT NOT NULL
                           CHECK (extraction_method IN ('skim','full-read','re-read','auto-mined')),
  extraction_status      TEXT NOT NULL DEFAULT 'preliminary'
                           CHECK (extraction_status IN ('preliminary','reviewed','verified','contradicted','absent-confirmed')),
  promoted_to_rdc_id     TEXT REFERENCES reasoning_doc_citations(citation_id),
  notes                  TEXT,

  created_at             TEXT NOT NULL,
  created_by_session     TEXT,
  updated_at             TEXT NOT NULL,
  updated_by_session     TEXT, figure_role TEXT
  CHECK (figure_role IS NULL OR figure_role IN ('claim', 'finding', 'condition', 'derived')), comparator TEXT
  CHECK (comparator IS NULL OR comparator IN ('=', '<', '<=', '>', '>=', 'between', 'approx')), harm_finding INTEGER NOT NULL DEFAULT 0
  CHECK (harm_finding IN (0, 1))
  CHECK (harm_finding = 0 OR figure_role = 'finding'), value_as_written TEXT CHECK (value_as_written IS NULL OR length(trim(value_as_written)) > 0), clause_id INTEGER REFERENCES source_clauses(clause_id), retired_at TEXT, retired_by_session TEXT, retirement_reason TEXT
  CHECK ((retired_at IS NULL) = (retired_by_session IS NULL) AND (retired_at IS NULL) = (retirement_reason IS NULL)
         AND (retired_at IS NULL OR (length(trim(retired_at)) > 0 AND length(trim(retired_by_session)) > 0
                                     AND length(trim(retirement_reason)) > 0))),

  -- THE PROVISION (migration 170; owner 2026-12-09, "it's evidence? just add a column if need be?"): what a
  -- source says about how to place or install a provision, or that one be present, names the provision's term
  -- and no parameter. A parameter is quantitative and a provision qualitative or spatial (2026-12-07, sixth).
  provision_term_id      TEXT REFERENCES terms(term_id),

  -- Carried across verbatim: if claim_type='absent', claimed_value must be NULL; if it
  -- is anything else, claimed_value must be present. `db.py add-extraction` refuses both
  -- violations in words BEFORE the INSERT, so an operator gets a sentence rather than
  -- "CHECK constraint failed".
  CHECK (
    (claim_type =  'absent' AND claimed_value IS NULL) OR
    (claim_type <> 'absent' AND claimed_value IS NOT NULL)
  ),

  -- HISTORY, retired by migration 131: a figure's lens lives in extraction_lens_links (OR-1c,
  -- owner 2026-11-06). The four columns are kept because committed data migrations INSERT them (rule 5:
  -- a column a committed data migration INSERTs can never be dropped) and are held NULL here; never
  -- written again. D-0182 (a link must be tied to at least one lens) moved to the writers and to the
  -- blocking test_db_integrity case that reads v_live_lens_links.
  CHECK (COALESCE(identity_code, icf_code, needs_code) IS NULL),

  -- A row names a parameter or a provision term, never both and never neither (migration 170).
  CHECK ((parameter_id IS NULL) <> (provision_term_id IS NULL)),
  -- A figure has a parameter (2026-12-07, sixth): a provision row states no number.
  CHECK (provision_term_id IS NULL OR claim_type IN ('qualitative', 'framework', 'absent'))
);

INSERT INTO "_170_new_source_value_extractions" ("extraction_id", "ref_id", "slug", "parameter_id", "identity_code", "icf_code", "needs_code", "jurisdiction", "setting", "claim_type", "claimed_value", "claimed_unit", "claim_text", "source_section", "root_id", "root_type", "root_ref_id", "echo_of", "measurement_paradigm", "device_class", "root_population_note", "root_classification_basis", "contested", "file_anchor", "locator_scheme", "loc_division", "loc_part", "loc_section", "loc_subsection", "loc_paragraph", "loc_clause", "loc_subclause", "loc_division_end", "loc_part_end", "loc_section_end", "loc_subsection_end", "loc_paragraph_end", "loc_clause_end", "loc_subclause_end", "loc_note", "extraction_method", "extraction_status", "promoted_to_rdc_id", "notes", "created_at", "created_by_session", "updated_at", "updated_by_session", "figure_role", "comparator", "harm_finding", "value_as_written", "clause_id", "retired_at", "retired_by_session", "retirement_reason")
  SELECT "extraction_id", "ref_id", "slug", "parameter_id", "identity_code", "icf_code", "needs_code", "jurisdiction", "setting", "claim_type", "claimed_value", "claimed_unit", "claim_text", "source_section", "root_id", "root_type", "root_ref_id", "echo_of", "measurement_paradigm", "device_class", "root_population_note", "root_classification_basis", "contested", "file_anchor", "locator_scheme", "loc_division", "loc_part", "loc_section", "loc_subsection", "loc_paragraph", "loc_clause", "loc_subclause", "loc_division_end", "loc_part_end", "loc_section_end", "loc_subsection_end", "loc_paragraph_end", "loc_clause_end", "loc_subclause_end", "loc_note", "extraction_method", "extraction_status", "promoted_to_rdc_id", "notes", "created_at", "created_by_session", "updated_at", "updated_by_session", "figure_role", "comparator", "harm_finding", "value_as_written", "clause_id", "retired_at", "retired_by_session", "retirement_reason" FROM "source_value_extractions";

DROP TABLE "source_value_extractions";
ALTER TABLE "_170_new_source_value_extractions" RENAME TO "source_value_extractions";

CREATE INDEX idx_sve_ref    ON source_value_extractions(ref_id);
CREATE INDEX idx_sve_status ON source_value_extractions(extraction_status);
CREATE INDEX ix_sve_locator ON source_value_extractions(loc_section, loc_clause);
CREATE INDEX idx_sve_param_ref ON source_value_extractions(parameter_id, ref_id);

CREATE TRIGGER trg_sve_retirement_is_final
BEFORE UPDATE OF retired_at, retired_by_session, retirement_reason ON source_value_extractions
WHEN OLD.retired_at IS NOT NULL
 AND (NEW.retired_at IS NOT OLD.retired_at OR NEW.retired_by_session IS NOT OLD.retired_by_session
      OR NEW.retirement_reason IS NOT OLD.retirement_reason)
BEGIN
    SELECT RAISE(ABORT, 'a retired figure stays retired as it was retired -- a wrong retirement is answered by a new figure (db.py add-extraction), never by changing its retirement cells');
END;

CREATE TRIGGER trg_sve_retirement_shape_insert
BEFORE INSERT ON source_value_extractions
WHEN NEW.retired_at IS NOT NULL
 AND (typeof(NEW.retired_at) <> 'text'
      OR NEW.retired_at NOT GLOB '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9] [0-9][0-9]:[0-9][0-9]'
      OR datetime(NEW.retired_at) IS NOT NEW.retired_at || ':00'
      OR NEW.retired_at > strftime('%Y-%m-%d %H:%M', 'now')
      OR (NEW.created_at GLOB '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9] [0-9][0-9]:[0-9][0-9]*' AND NEW.retired_at < substr(NEW.created_at, 1, 16))
      OR typeof(NEW.retired_by_session) <> 'text'
      OR NEW.retired_by_session NOT GLOB 'session_?*' OR NEW.retired_by_session GLOB '*.md'
      OR NEW.retired_by_session GLOB '*[' || char(1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,173,1536,1537,1538,1539,1540,1541,1564,1757,1807,2192,2193,2274,5760,6158,8192,8193,8194,8195,8196,8197,8198,8199,8200,8201,8202,8203,8204,8205,8206,8207,8232,8233,8234) || char(8235,8236,8237,8238,8239,8287,8288,8289,8290,8291,8292,8294,8295,8296,8297,8298,8299,8300,8301,8302,8303,10240,12288,12644,65279,65529,65530,65531,69821,69837,78896,78897,78898,78899,78900,78901,78902,78903,78904,78905,78906,78907,78908,78909,78910,78911,113824,113825,113826,113827,119155,119156,119157,119158,119159,119160,119161,119162,917505,917536,917537,917538,917539,917540,917541,917542,917543,917544,917545,917546,917547,917548,917549,917550,917551,917552,917553,917554,917555,917556,917557,917558,917559,917560,917561,917562,917563,917564,917565,917566,917567,917568,917569,917570,917571,917572,917573,917574,917575,917576) || char(917577,917578,917579,917580,917581,917582,917583,917584,917585,917586,917587,917588,917589,917590,917591,917592,917593,917594,917595,917596,917597,917598,917599,917600,917601,917602,917603,917604,917605,917606,917607,917608,917609,917610,917611,917612,917613,917614,917615,917616,917617,917618,917619,917620,917621,917622,917623,917624,917625,917626,917627,917628,917629,917630,917631) || ']*'
      OR typeof(NEW.retirement_reason) <> 'text'
      OR trim(NEW.retirement_reason, char(1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,173,1536,1537,1538,1539,1540,1541,1564,1757,1807,2192,2193,2274,5760,6158,8192,8193,8194,8195,8196,8197,8198,8199,8200,8201,8202,8203,8204,8205,8206,8207,8232,8233,8234) || char(8235,8236,8237,8238,8239,8287,8288,8289,8290,8291,8292,8294,8295,8296,8297,8298,8299,8300,8301,8302,8303,10240,12288,12644,65279,65529,65530,65531,69821,69837,78896,78897,78898,78899,78900,78901,78902,78903,78904,78905,78906,78907,78908,78909,78910,78911,113824,113825,113826,113827,119155,119156,119157,119158,119159,119160,119161,119162,917505,917536,917537,917538,917539,917540,917541,917542,917543,917544,917545,917546,917547,917548,917549,917550,917551,917552,917553,917554,917555,917556,917557,917558,917559,917560,917561,917562,917563,917564,917565,917566,917567,917568,917569,917570,917571,917572,917573,917574,917575,917576) || char(917577,917578,917579,917580,917581,917582,917583,917584,917585,917586,917587,917588,917589,917590,917591,917592,917593,917594,917595,917596,917597,917598,917599,917600,917601,917602,917603,917604,917605,917606,917607,917608,917609,917610,917611,917612,917613,917614,917615,917616,917617,917618,917619,917620,917621,917622,917623,917624,917625,917626,917627,917628,917629,917630,917631)) = '')
BEGIN
    SELECT RAISE(ABORT, 'a figure is retired with a retired_at that is a real past minute stamped YYYY-MM-DD HH:MM (not before the row was created), a session stem session_<name>, and a reason that is not blank (dbcore.blank_chars)');
END;

CREATE TRIGGER trg_sve_retirement_shape_update
BEFORE UPDATE OF retired_at, retired_by_session, retirement_reason ON source_value_extractions
WHEN NEW.retired_at IS NOT NULL
 AND (typeof(NEW.retired_at) <> 'text'
      OR NEW.retired_at NOT GLOB '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9] [0-9][0-9]:[0-9][0-9]'
      OR datetime(NEW.retired_at) IS NOT NEW.retired_at || ':00'
      OR NEW.retired_at > strftime('%Y-%m-%d %H:%M', 'now')
      OR (NEW.created_at GLOB '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9] [0-9][0-9]:[0-9][0-9]*' AND NEW.retired_at < substr(NEW.created_at, 1, 16))
      OR typeof(NEW.retired_by_session) <> 'text'
      OR NEW.retired_by_session NOT GLOB 'session_?*' OR NEW.retired_by_session GLOB '*.md'
      OR NEW.retired_by_session GLOB '*[' || char(1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,173,1536,1537,1538,1539,1540,1541,1564,1757,1807,2192,2193,2274,5760,6158,8192,8193,8194,8195,8196,8197,8198,8199,8200,8201,8202,8203,8204,8205,8206,8207,8232,8233,8234) || char(8235,8236,8237,8238,8239,8287,8288,8289,8290,8291,8292,8294,8295,8296,8297,8298,8299,8300,8301,8302,8303,10240,12288,12644,65279,65529,65530,65531,69821,69837,78896,78897,78898,78899,78900,78901,78902,78903,78904,78905,78906,78907,78908,78909,78910,78911,113824,113825,113826,113827,119155,119156,119157,119158,119159,119160,119161,119162,917505,917536,917537,917538,917539,917540,917541,917542,917543,917544,917545,917546,917547,917548,917549,917550,917551,917552,917553,917554,917555,917556,917557,917558,917559,917560,917561,917562,917563,917564,917565,917566,917567,917568,917569,917570,917571,917572,917573,917574,917575,917576) || char(917577,917578,917579,917580,917581,917582,917583,917584,917585,917586,917587,917588,917589,917590,917591,917592,917593,917594,917595,917596,917597,917598,917599,917600,917601,917602,917603,917604,917605,917606,917607,917608,917609,917610,917611,917612,917613,917614,917615,917616,917617,917618,917619,917620,917621,917622,917623,917624,917625,917626,917627,917628,917629,917630,917631) || ']*'
      OR typeof(NEW.retirement_reason) <> 'text'
      OR trim(NEW.retirement_reason, char(1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,127,128,129,130,131,132,133,134,135,136,137,138,139,140,141,142,143,144,145,146,147,148,149,150,151,152,153,154,155,156,157,158,159,160,173,1536,1537,1538,1539,1540,1541,1564,1757,1807,2192,2193,2274,5760,6158,8192,8193,8194,8195,8196,8197,8198,8199,8200,8201,8202,8203,8204,8205,8206,8207,8232,8233,8234) || char(8235,8236,8237,8238,8239,8287,8288,8289,8290,8291,8292,8294,8295,8296,8297,8298,8299,8300,8301,8302,8303,10240,12288,12644,65279,65529,65530,65531,69821,69837,78896,78897,78898,78899,78900,78901,78902,78903,78904,78905,78906,78907,78908,78909,78910,78911,113824,113825,113826,113827,119155,119156,119157,119158,119159,119160,119161,119162,917505,917536,917537,917538,917539,917540,917541,917542,917543,917544,917545,917546,917547,917548,917549,917550,917551,917552,917553,917554,917555,917556,917557,917558,917559,917560,917561,917562,917563,917564,917565,917566,917567,917568,917569,917570,917571,917572,917573,917574,917575,917576) || char(917577,917578,917579,917580,917581,917582,917583,917584,917585,917586,917587,917588,917589,917590,917591,917592,917593,917594,917595,917596,917597,917598,917599,917600,917601,917602,917603,917604,917605,917606,917607,917608,917609,917610,917611,917612,917613,917614,917615,917616,917617,917618,917619,917620,917621,917622,917623,917624,917625,917626,917627,917628,917629,917630,917631)) = '')
BEGIN
    SELECT RAISE(ABORT, 'a figure is retired with a retired_at that is a real past minute stamped YYYY-MM-DD HH:MM (not before the row was created), a session stem session_<name>, and a reason that is not blank (dbcore.blank_chars)');
END;

CREATE TRIGGER trg_sve_retired_row_frozen
BEFORE UPDATE OF extraction_id, ref_id, slug, parameter_id, identity_code, icf_code, needs_code, jurisdiction, setting, claim_type, claimed_value, claimed_unit, claim_text, source_section, root_id, root_type, root_ref_id, echo_of, measurement_paradigm, device_class, root_population_note, root_classification_basis, contested, file_anchor, locator_scheme, loc_division, loc_part, loc_section, loc_subsection, loc_paragraph, loc_clause, loc_subclause, loc_division_end, loc_part_end, loc_section_end, loc_subsection_end, loc_paragraph_end, loc_clause_end, loc_subclause_end, loc_note, extraction_method, extraction_status, promoted_to_rdc_id, notes, created_at, created_by_session, figure_role, comparator, harm_finding, value_as_written, clause_id, provision_term_id ON source_value_extractions
WHEN OLD.retired_at IS NOT NULL
BEGIN
    SELECT RAISE(ABORT, 'a retired figure is history and is not changed -- write the correct figure with db.py add-extraction');
END;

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

CREATE VIEW v_live_lens_links AS
SELECT k.link_id, k.extraction_id, k.identity_code, k.icf_code, k.needs_code,
       k.basis, k.basis_text, k.basis_reason, k.created_at, k.created_by_session
  FROM extraction_lens_links k
  JOIN source_value_extractions x ON x.extraction_id = k.extraction_id AND x.retired_at IS NULL
 WHERE k.retired_at IS NULL;

CREATE VIEW v_scan_ledger AS
-- v_scan_ledger: one row per (source in scope) x (active parameter).
--
--   source in scope   evidence_sources with superseded_by_ref_id IS NULL. A tombstone is
--                     never read again; its replacement is.
--   active parameter  base_parameters.status = 'active'. Retired and merged parameters
--                     leave the ledger (their extractions stay, as history).
--
-- STATUS PRECEDENCE, first match wins:
--   1 EXTRACTED          a live (not retired, migration 158) non-absent extraction exists for the pair
--                        (any figure_role).
--   2 STATED-ABSENT      only live claim_type 'absent' extractions exist: the source addresses
--                        the quantity and sets nothing -- a positive statement.
--   3 READ-NOTHING-FOUND a FULL-scope reading covers the pair and found no row.
--   4 BLOCKED            no full reading covers the pair AND the source carries an obstacle
--                        processing_blocked_reason (below): the full text could not be
--                        obtained or read, so the pair is not reading debt until a full
--                        reading is recorded. Any partial / fragment / abstract reading of
--                        the pair is still named in scan_id / text_scope / method.
--   5 READ-PARTIAL       only partial / fragment / abstract readings cover it, and no
--                        obstacle stands: the full text is obtainable and unread -- debt.
--   6 NOT-READ           no reading covers it.
-- WHY THIS ORDER (it is derived from what each fact proves; 122 ranked BLOCKED above every
-- reading and 123 below every reading, both guesses): a FULL reading proves the obstacle
-- gone, since the whole text was read, so 3 outranks 4. A partial, fragment or abstract
-- reading proves nothing about the full text, so under a standing obstacle 4 outranks 5.
-- A reading COVERS a pair when it is catalogue-mode with catalogue_version >= parameter_id
-- (the parameter existed when the reading was made), or targeted at that parameter. Rows 1
-- and 2 win over readings because a row written is stronger evidence than a reading
-- recorded; 3 wins over the rest because a full reading supersedes a partial one.
--
-- THE BLOCKED CASE BELOW IS THE ONE HOME of "the text could not be obtained or read", and
-- this header is the ONE HOME of the classification of every processing_blocked_reason
-- value (evidence_sources CHECK, migration 091); each value appears here as a bare token
-- under exactly one head, and a test derives the CHECK and fails on a value this header
-- does not name. The writers and gates read this view's status, never the column. NOTHING
-- CLEARS THE COLUMN: it is the retrieval record and stays as history; the ledger alone says
-- whether a pair is still blocked.
--   obstacle to the text (BLOCKED, above):  no-full-text, paywalled, language.
--   copy of a typed fact (not an obstacle; the writers refuse it by pointer -- the judgement
--     lives in db.py _BLOCK_REASON_COPIES): no-quantified-claims -> a recorded full reading;
--     superseded -> superseded_by_ref_id.
--   pending owner question 8 of the round-3 adjudication, treated as NULL (the source owes
--     its reading): out-of-scope, tier-not-required (they say no text was unobtainable);
--     no-doi, not-indexed (migration 091's comments describe discovery -- "no resolvable
--     identifier for automated paths", "absent from the indexes the pipeline queries" --
--     not an obstacle to a text in hand, and a URL-only report admitted without a DOI can
--     be read).
--
-- scan_id / text_scope / method name the STRONGEST covering reading (full scope first,
-- then full-read before pre-screen, then the latest), so a READ-NOTHING-FOUND resting on
-- a pre-screen only is visible as such. NULL when no reading covers the pair.
WITH pairs AS (
    SELECT e.ref_id, p.parameter_id, e.processing_blocked_reason
      FROM evidence_sources e
     CROSS JOIN base_parameters p
     WHERE e.superseded_by_ref_id IS NULL
       AND p.status = 'active'
),
best AS (
    SELECT pr.ref_id, pr.parameter_id, pr.processing_blocked_reason,
           (SELECT s.scan_id FROM source_scans s
             WHERE s.ref_id = pr.ref_id
               AND ((s.mode = 'catalogue' AND s.catalogue_version >= pr.parameter_id)
                 OR (s.mode = 'targeted' AND s.target_parameter_id = pr.parameter_id))
             ORDER BY (s.text_scope = 'full') DESC, (s.method = 'full-read') DESC,
                      s.scan_id DESC
             LIMIT 1) AS scan_id
      FROM pairs pr
)
SELECT b.ref_id,
       b.parameter_id,
       CASE
         WHEN EXISTS (SELECT 1 FROM source_value_extractions x
                       WHERE x.ref_id = b.ref_id AND x.parameter_id = b.parameter_id
                         AND x.claim_type <> 'absent' AND x.retired_at IS NULL) THEN 'EXTRACTED'
         WHEN EXISTS (SELECT 1 FROM source_value_extractions x
                       WHERE x.ref_id = b.ref_id AND x.parameter_id = b.parameter_id
                         AND x.claim_type = 'absent' AND x.retired_at IS NULL) THEN 'STATED-ABSENT'
         WHEN s.text_scope = 'full' THEN 'READ-NOTHING-FOUND'
         WHEN b.processing_blocked_reason IN
              ('no-full-text', 'paywalled', 'language') THEN 'BLOCKED'
         WHEN s.scan_id IS NOT NULL THEN 'READ-PARTIAL'
         ELSE 'NOT-READ'
       END AS status,
       b.scan_id,
       s.text_scope,
       s.method
  FROM best b
  LEFT JOIN source_scans s ON s.scan_id = b.scan_id;

CREATE VIEW v_value_independence AS
    SELECT sve.parameter_id,
           t.canonical_en AS parameter_label,
           COUNT(DISTINCT COALESCE(sve.root_ref_id, sve.root_id)) AS independent_root_count
    FROM source_value_extractions sve
    JOIN base_parameters p ON p.parameter_id = sve.parameter_id
    JOIN terms t           ON t.term_id      = p.term_id
    WHERE sve.root_type IN ('measurement_primary', 'participatory_finding',
                            'derived_calculation')
      AND (sve.root_ref_id IS NOT NULL
           OR sve.root_id IN (SELECT root_id FROM external_root_registry))
      -- 104: active parameters only; a retired parameter's extractions are history.
      AND p.status = 'active'
      -- 158: live figures only; a retired figure is history.
      AND sve.retired_at IS NULL
    GROUP BY sve.parameter_id, t.canonical_en;

CREATE VIEW v_unregistered_roots AS
    SELECT sve.extraction_id,
           sve.slug,
           sve.parameter_id,
           t.canonical_en AS parameter_label,
           sve.root_id,
           'unregistered' AS defect
    FROM source_value_extractions sve
    JOIN base_parameters p ON p.parameter_id = sve.parameter_id
                           AND p.status = 'active'
    JOIN terms t           ON t.term_id      = p.term_id
    WHERE sve.root_id IS NOT NULL
      AND sve.root_ref_id IS NULL
      AND sve.retired_at IS NULL
      AND NOT EXISTS (
          SELECT 1 FROM external_root_registry err
          WHERE err.root_id = sve.root_id)

    UNION ALL

    SELECT sve.extraction_id,
           sve.slug,
           sve.parameter_id,
           t.canonical_en AS parameter_label,
           sve.root_id,
           'rootless' AS defect
    FROM source_value_extractions sve
    JOIN base_parameters p ON p.parameter_id = sve.parameter_id
                           AND p.status = 'active'
    JOIN terms t           ON t.term_id      = p.term_id
    WHERE sve.root_id IS NULL
      AND sve.root_ref_id IS NULL
      AND sve.retired_at IS NULL
      AND sve.root_type IS NOT NULL
      AND sve.root_type NOT IN ('untraced', 'derived_calculation');

CREATE VIEW v_root_id_conflicts AS
    SELECT 'ref_id_has_multiple_root_ids' AS conflict_type,
           root_ref_id AS conflict_key,
           COUNT(DISTINCT root_id) AS distinct_count
    FROM source_value_extractions
    WHERE root_ref_id IS NOT NULL AND root_id IS NOT NULL AND retired_at IS NULL
    GROUP BY root_ref_id HAVING COUNT(DISTINCT root_id) > 1
    UNION ALL
    SELECT 'root_id_spans_multiple_ref_ids' AS conflict_type,
           root_id AS conflict_key,
           COUNT(DISTINCT root_ref_id) AS distinct_count
    FROM source_value_extractions
    WHERE root_ref_id IS NOT NULL AND root_id IS NOT NULL AND retired_at IS NULL
    GROUP BY root_id HAVING COUNT(DISTINCT root_ref_id) > 1;

CREATE VIEW v_coverage_parameter_via_admission AS
WITH searched AS (
  SELECT se.exec_id, se.parameter_id, UPPER(se.language) AS language,
         COALESCE(b.parent_code, se.jurisdiction) AS jurisdiction
    FROM search_executions se
    LEFT JOIN base_jurisdictions b ON b.jurisdiction_code = se.jurisdiction
   WHERE se.deferred_reason IS NULL),
reached AS (
  SELECT DISTINCT s.exec_id, s.language, s.jurisdiction, x.parameter_id, sa.ref_id
    FROM searched s
    JOIN search_admissions sa ON sa.exec_id = s.exec_id AND sa.retired_at IS NULL
    JOIN evidence_sources e ON e.ref_id = sa.ref_id AND e.superseded_by_ref_id IS NULL
    JOIN source_value_extractions x ON x.ref_id = sa.ref_id
   WHERE x.claim_type <> 'absent' AND COALESCE(x.extraction_method, '') <> 'skim' AND x.retired_at IS NULL)
SELECT p.parameter_id, v.language, v.jurisdiction, v.role,
       (SELECT COUNT(*) FROM searched s WHERE s.language = v.language AND s.jurisdiction = v.jurisdiction)
           AS searches_ran_in_pair,
       (SELECT COUNT(*) FROM searched s WHERE s.parameter_id = p.parameter_id
           AND s.language = v.language AND s.jurisdiction = v.jurisdiction) AS searches_naming_parameter,
       (SELECT COUNT(DISTINCT r.exec_id) FROM reached r WHERE r.parameter_id = p.parameter_id
           AND r.language = v.language AND r.jurisdiction = v.jurisdiction) AS searches_reaching_parameter,
       (SELECT COUNT(DISTINCT r.ref_id) FROM reached r WHERE r.parameter_id = p.parameter_id
           AND r.language = v.language AND r.jurisdiction = v.jurisdiction) AS sources_admitted,
       EXISTS (SELECT 1 FROM base_jurisdictions j WHERE j.jurisdiction_code = v.jurisdiction) AS jurisdiction_registered
  FROM base_parameters p CROSS JOIN v_research_scope v
 WHERE p.status = 'active';

CREATE VIEW v_determination_provenance AS
SELECT s.specification_id,
       s.parameter_id,
       t.canonical_en                AS parameter_name,
       s.state,
       COALESCE(s.identity_code, s.icf_code, s.needs_code) AS lens,
       l.role,
       l.exclusion_reason,
       x.extraction_id,
       x.figure_role,
       x.comparator,
       x.claimed_value,
       x.claimed_unit,
       x.claim_text,
       x.ref_id,
       e.tier,
       e.evidence_type,
       e.verification_status
  FROM specifications s
  JOIN specification_extraction_links l ON l.specification_id = s.specification_id
  JOIN source_value_extractions       x ON x.extraction_id    = l.extraction_id
  JOIN base_parameters                p ON p.parameter_id     = s.parameter_id
                                       AND p.status             = 'active'
  JOIN terms                          t ON t.term_id          = p.term_id
  LEFT JOIN evidence_sources          e ON e.ref_id           = x.ref_id
 WHERE s.retired_at IS NULL;

CREATE VIEW v_reading_owed AS
-- v_reading_owed: the (source, parameter) pairs whose reading is owed. One row per pair of v_scan_ledger that no FULL
-- reading covers (text_scope is the strongest covering reading's; NULL when none covers) and that the ledger does not
-- read BLOCKED. A partial, fragment or abstract reading covers nothing here, as in the ledger. Written once: the verb
-- `db.py defer-reading` asks it whether a deferral is allowed and v_deferred_acts asks it whether one still stands.
SELECT ref_id, parameter_id
  FROM v_scan_ledger
 WHERE COALESCE(text_scope, '') <> 'full'
   AND status <> 'BLOCKED';

CREATE VIEW v_deferred_acts AS
-- v_deferred_acts: every deferral that still STANDS, one row each, with the date it was first recorded.
--   kind                subject
--   search              the exec id, with its slug when it has one
--   mining              the mined ref_id and the slug
--   reading             the ref_id and the parameter (or the whole source)
--   adjudication        the observation id, its ref_id and its surface form
-- ref_id and parameter_id are the same facts as columns, so a writer asks "is this pair already deferred?" of this
-- view and cannot disagree with it (db.py defer-reading does). They are NULL where the kind has none. For a reading
-- they are the EFFECTIVE pair (see below), which is the pair the ledger owes.
-- deferred_at is the date the obligation was FIRST recorded (created_at), never the date a row was last written: a
-- re-deferral that reset the clock would hide an old obligation. An older search row carries only a date; every other
-- row, and any search logged now, a minute.
--
-- WHAT STANDS, per kind (a standing deferral is one nothing has since discharged):
--   search        EVERY deferred search. A search later run is a new row that names nothing it discharges, so a
--                 deferred search whose cell a later search covered still lists. Not derivable today.
--   mining        every citation_mining row whose OWN deferred_reason is set. The source's citation_mining_status is
--                 not read: it is one flag for every slug and both directions, so a pass for another slug sets it to
--                 'mined' while this row's deferral stands. `db.py log-mining --discharge-deferral` clears the row's
--                 deferred_reason, which is what ends it. A ref that resolves to no evidence_sources row (a lead
--                 anchor) is listed like any other. created_at is the ROW's.
--   reading       a deferral whose EFFECTIVE pair is still owed (v_reading_owed, the one definition). The effective
--                 source is the deferral's own, or its successor when the source is superseded (one hop); the
--                 effective parameter is the deferral's own, or the one it was merged into (one hop). A pair deferral
--                 stands iff its effective pair is owed; a whole-source deferral (NULL parameter) stands iff SOME
--                 active parameter of the effective source is owed. A retired parameter or a superseded successor
--                 leaves no ledger row, so it drops out. No date is read: a deferral can only be created while its
--                 cell is owed, and it stands for exactly as long as the cell is.
--   adjudication  an observation whose LATEST adjudication (highest adjudication_id, the rule alias and rename writers
--                 use) is DEFERRED: a later judgment of any other outcome discharges it.
SELECT 'search' AS kind,
       'exec ' || se.exec_id || COALESCE(' ' || se.slug, '') AS subject,
       se.mined_ref_id AS ref_id,
       se.parameter_id AS parameter_id,
       se.deferred_reason AS reason,
       se.created_at AS deferred_at,
       se.created_by_session AS created_by_session
  FROM search_executions se
 WHERE se.deferred_reason IS NOT NULL
UNION ALL
SELECT 'mining',
       COALESCE(cm.global_ref_id, cm.local_ref_id) || ' ' || cm.slug,
       COALESCE(cm.global_ref_id, cm.local_ref_id),
       NULL,
       cm.deferred_reason,
       cm.created_at,
       cm.created_by_session
  FROM citation_mining cm
 WHERE cm.deferred_reason IS NOT NULL
UNION ALL
SELECT 'reading',
       d.eff_ref || ' ' || COALESCE('parameter ' || d.eff_param, 'whole source')
         || CASE WHEN d.eff_ref <> d.ref_id OR d.eff_param IS NOT d.parameter_id
                 THEN ' (recorded for ' || d.ref_id || COALESCE(' parameter ' || d.parameter_id, ' whole source') || ')'
                 ELSE '' END,
       d.eff_ref,
       d.eff_param,
       d.reason,
       d.created_at,
       d.created_by_session
  FROM (SELECT r.*,
               COALESCE(e.superseded_by_ref_id, r.ref_id) AS eff_ref,
               CASE WHEN p.status = 'merged' THEN p.merged_into ELSE r.parameter_id END AS eff_param
          FROM reading_deferrals r
          JOIN evidence_sources e ON e.ref_id = r.ref_id
          LEFT JOIN base_parameters p ON p.parameter_id = r.parameter_id) d
 WHERE EXISTS (SELECT 1 FROM v_reading_owed o
                WHERE o.ref_id = d.eff_ref AND (d.parameter_id IS NULL OR o.parameter_id = d.eff_param))
UNION ALL
SELECT 'adjudication',
       'observation ' || o.observation_id || ' ' || o.ref_id || ' ' || o.surface_form,
       o.ref_id,
       NULL,
       a.rationale,
       a.created_at,
       a.created_by_session
  FROM term_adjudications a
  JOIN observed_terms o ON o.observation_id = a.observation_id
 WHERE a.outcome = 'DEFERRED'
   AND a.adjudication_id = (SELECT MAX(b.adjudication_id) FROM term_adjudications b
                             WHERE b.observation_id = a.observation_id);

INSERT INTO sqlite_sequence (name, seq)
  SELECT s.name, s.seq FROM _170_seq s
   WHERE s.name NOT IN (SELECT name FROM sqlite_sequence);
UPDATE sqlite_sequence SET seq = MAX(seq,
        (SELECT s.seq FROM _170_seq s WHERE s.name = sqlite_sequence.name))
  WHERE name IN (SELECT name FROM _170_seq);
DROP TABLE _170_seq;

PRAGMA user_version = 170;
