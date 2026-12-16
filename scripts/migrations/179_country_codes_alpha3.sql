-- 179_country_codes_alpha3.sql
-- SCHEMA migration that also renames key values; no research rows. Tooling PR 1 of the two OD-163 names
-- (workplan/2026-12-15-jurisdiction-code-convention/ADJUDICATION.md section 6); step 2 there says "PR 2, data: nothing,
-- if step 2 carries the rename", and this migration carries it.
-- AFTER_DATA: 20261215035741
--
-- OWNER. 2026-12-15 "just use ISO 3166"; then "alpha-3" (OD-163, ANSWERED): every `kind = 'country'` code in
-- base_jurisdictions, and wherever it is held, becomes its ISO 3166-1 alpha-3 code. The meta codes EU, UN, INT, ISO stay
-- (they are not countries; `kind` is the one home of that). This supersedes the ruled "UK, never GB" (ledger 2026-09-18):
-- the United Kingdom is GBR.
--
-- THE MAP. Read from payloads in retrieval-log/, never typed from memory (CLAUDE.md 5(c)): 49 of the 50 from the UN M49
-- table's ISO-alpha2 / ISO-alpha3 columns (retrieval-log/session_2026-12-14-lang-jur-map-codes/b9048114f6e7f2ab.html;
-- UK through its GB row); TW, which M49 omits, from the GeoNames country table
-- (retrieval-log/session_2026-12-16-alpha3-country-codes-tooling/79f8f59ea01cbb40.txt), which Wikipedia's ISO 3166-1
-- alpha-3 list (9ca804dbd9e65275.html, same folder) also holds. The two payloads were compared where both hold a code
-- (all 49 agree). The table below, _country_code_rename, is the one home of old-to-new for a reader of history: sessions,
-- frozen records and the data migrations committed before this one speak the old codes, and replay them (hence AFTER_DATA).
--
-- WHAT. (1) every view that reads base_jurisdictions, and the one trigger that would refuse the rename of a retired
-- extraction, are dropped and recreated VERBATIM from the live schema (ALTER TABLE ... RENAME reparses every view and
-- fails on a dangling one; migration 076 documents the same trap). (2) base_jurisdictions is rebuilt with the mapping
-- applied and its CHECK changed from `NOT LIKE 'GB%'` (which refuses GBR) to "a country's code is exactly three
-- letters". (3) every column named `jurisdiction` is UPDATEd where its value is exactly a held country code, derived from
-- sqlite_master at write time; the free-text cells of source_locators.jurisdiction that merely contain a code stay. (4) the 18 rows that hold an admission_ref are re-pointed at the ledger entry recording this rename, because the at-rest check needs the entry to name the row's code. No
-- foreign key points at the key except base_jurisdictions.parent_code (0 rows). The mapping is one-to-one, so an inverse
-- migration restores every cell.
--
-- WHAT REACHES THE GUIDEBOOK WITHOUT IT: the owner's ruling is not honoured, and `KR`, `UK`, `AR`, `DE`... stay readable as
-- a language code in lang_jur_map and as a gaps.category value, which a three-letter jurisdiction code cannot be.
--
-- FOREIGN KEYS: migrate_db.py hoists PRAGMA foreign_keys = OFF around the file and refuses a NEW violation after it.

CREATE TEMP TABLE _country_code_rename (old_code TEXT PRIMARY KEY, new_code TEXT NOT NULL UNIQUE, source TEXT NOT NULL);
INSERT INTO _country_code_rename (old_code, new_code, source) VALUES
  ('AR', 'ARG', 'M49'),
  ('AT', 'AUT', 'M49'),
  ('AU', 'AUS', 'M49'),
  ('BD', 'BGD', 'M49'),
  ('BE', 'BEL', 'M49'),
  ('BR', 'BRA', 'M49'),
  ('CA', 'CAN', 'M49'),
  ('CH', 'CHE', 'M49'),
  ('CL', 'CHL', 'M49'),
  ('CN', 'CHN', 'M49'),
  ('CO', 'COL', 'M49'),
  ('CR', 'CRI', 'M49'),
  ('CY', 'CYP', 'M49'),
  ('DE', 'DEU', 'M49'),
  ('DK', 'DNK', 'M49'),
  ('EC', 'ECU', 'M49'),
  ('EG', 'EGY', 'M49'),
  ('ES', 'ESP', 'M49'),
  ('ET', 'ETH', 'M49'),
  ('FI', 'FIN', 'M49'),
  ('FR', 'FRA', 'M49'),
  ('GH', 'GHA', 'M49'),
  ('GT', 'GTM', 'M49'),
  ('HR', 'HRV', 'M49'),
  ('ID', 'IDN', 'M49'),
  ('IE', 'IRL', 'M49'),
  ('IN', 'IND', 'M49'),
  ('IT', 'ITA', 'M49'),
  ('JP', 'JPN', 'M49'),
  ('KE', 'KEN', 'M49'),
  ('KR', 'KOR', 'M49'),
  ('MA', 'MAR', 'M49'),
  ('MX', 'MEX', 'M49'),
  ('NG', 'NGA', 'M49'),
  ('NL', 'NLD', 'M49'),
  ('NO', 'NOR', 'M49'),
  ('NZ', 'NZL', 'M49'),
  ('PE', 'PER', 'M49'),
  ('PH', 'PHL', 'M49'),
  ('PT', 'PRT', 'M49'),
  ('SE', 'SWE', 'M49'),
  ('SG', 'SGP', 'M49'),
  ('TH', 'THA', 'M49'),
  ('TW', 'TWN', 'GeoNames'),
  ('TZ', 'TZA', 'M49'),
  ('UG', 'UGA', 'M49'),
  ('UK', 'GBR', 'M49'),
  ('US', 'USA', 'M49'),
  ('UY', 'URY', 'M49'),
  ('ZA', 'ZAF', 'M49');

-- (1) the readers and the trigger, out of the way
DROP VIEW v_coverage_jurisdiction;
DROP VIEW v_coverage_branch;
DROP VIEW v_coverage_lens;
DROP VIEW v_coverage_priority;
DROP VIEW v_coverage_parameter_via_admission;
DROP VIEW v_term_names;
DROP VIEW v_attested_term_forms;
DROP VIEW v_research_scope;
DROP TRIGGER trg_sve_retired_row_frozen;

-- (2) base_jurisdictions, rebuilt
CREATE TABLE base_jurisdictions_new (
    -- THE SHAPE OF A CODE, held by the table where a table can hold it: upper-case letters,
    -- digits and at most one dash, with a letter first. A country's code is its ISO 3166-1
    -- alpha-3 code, exactly three letters (owner, 2026-12-15: "alpha-3"); the meta codes
    -- (EU, UN, INT, ISO) are not countries and keep their own. The dash belongs to a
    -- sub-national code and to no other kind, and a sub-national code is exactly
    -- <parent_code>-<a non-empty subdivision>. That the parent is a `country` cannot be a
    -- CHECK (it reads another row); the writer, db.py add-jurisdiction, refuses it.
    jurisdiction_code  TEXT PRIMARY KEY
                       CHECK (jurisdiction_code = UPPER(jurisdiction_code)
                              AND jurisdiction_code GLOB '[A-Z]*'
                              AND jurisdiction_code NOT GLOB '*[^A-Z0-9-]*'
                              AND jurisdiction_code NOT GLOB '*-*-*'
                              AND jurisdiction_code NOT GLOB '*-'),
    kind               TEXT NOT NULL CHECK (kind IN ('country', 'sub-national', 'meta')),
    parent_code        TEXT REFERENCES base_jurisdictions(jurisdiction_code),
    admission_ref      TEXT,
    created_at         TEXT,
    created_by_session TEXT, name_en TEXT
    CHECK (name_en IS NULL OR (trim(name_en) <> '' AND name_en = trim(name_en))), research_priority TEXT
    CHECK (research_priority IS NULL OR research_priority IN ('P1', 'P2', 'P3')), research_priority_ref TEXT,
    CHECK (kind <> 'country' OR jurisdiction_code GLOB '[A-Z][A-Z][A-Z]'),
    CHECK ((kind = 'sub-national') = (parent_code IS NOT NULL)),
    CHECK ((kind = 'sub-national') = (jurisdiction_code LIKE '%-%')),
    CHECK (kind <> 'sub-national'
           OR (substr(jurisdiction_code, 1, length(parent_code) + 1) = parent_code || '-'
               AND length(jurisdiction_code) > length(parent_code) + 1))
);

INSERT INTO base_jurisdictions_new (jurisdiction_code, kind, parent_code, admission_ref, created_at, created_by_session, name_en, research_priority, research_priority_ref)
SELECT COALESCE((SELECT new_code FROM _country_code_rename WHERE old_code = jurisdiction_code), jurisdiction_code), kind, COALESCE((SELECT new_code FROM _country_code_rename WHERE old_code = parent_code), parent_code), admission_ref, created_at, created_by_session, name_en, research_priority, research_priority_ref
FROM base_jurisdictions;

DROP TABLE base_jurisdictions;
ALTER TABLE base_jurisdictions_new RENAME TO base_jurisdictions;

-- (3) every held country code, wherever it is a `jurisdiction` cell
UPDATE economics_entries SET jurisdiction = (SELECT new_code FROM _country_code_rename WHERE old_code = jurisdiction)
WHERE jurisdiction IN (SELECT old_code FROM _country_code_rename);
UPDATE evidence_sources SET jurisdiction = (SELECT new_code FROM _country_code_rename WHERE old_code = jurisdiction)
WHERE jurisdiction IN (SELECT old_code FROM _country_code_rename);
UPDATE gaps SET jurisdiction = (SELECT new_code FROM _country_code_rename WHERE old_code = jurisdiction)
WHERE jurisdiction IN (SELECT old_code FROM _country_code_rename);
UPDATE lang_jur_map SET jurisdiction = (SELECT new_code FROM _country_code_rename WHERE old_code = jurisdiction)
WHERE jurisdiction IN (SELECT old_code FROM _country_code_rename);
UPDATE reasoning_doc_citations SET jurisdiction = (SELECT new_code FROM _country_code_rename WHERE old_code = jurisdiction)
WHERE jurisdiction IN (SELECT old_code FROM _country_code_rename);
UPDATE research_code_leads SET jurisdiction = (SELECT new_code FROM _country_code_rename WHERE old_code = jurisdiction)
WHERE jurisdiction IN (SELECT old_code FROM _country_code_rename);
UPDATE search_executions SET jurisdiction = (SELECT new_code FROM _country_code_rename WHERE old_code = jurisdiction)
WHERE jurisdiction IN (SELECT old_code FROM _country_code_rename);
UPDATE source_locators SET jurisdiction = (SELECT new_code FROM _country_code_rename WHERE old_code = jurisdiction)
WHERE jurisdiction IN (SELECT old_code FROM _country_code_rename);
UPDATE source_value_extractions SET jurisdiction = (SELECT new_code FROM _country_code_rename WHERE old_code = jurisdiction)
WHERE jurisdiction IN (SELECT old_code FROM _country_code_rename);
UPDATE term_aliases SET jurisdiction = (SELECT new_code FROM _country_code_rename WHERE old_code = jurisdiction)
WHERE jurisdiction IN (SELECT old_code FROM _country_code_rename);

-- (4) the 18 admissions' pointer: the owner entries they named speak the old codes; the at-rest check needs the entry to
-- name the row's code, so the rows point to the ledger entry that records this rename and names every new code
UPDATE base_jurisdictions SET admission_ref = 'Applied 2026-12-16 — country codes renamed to ISO 3166-1 alpha-3 (OD-163)'
WHERE kind = 'country' AND admission_ref IS NOT NULL;

-- (1, restored) the trigger and the views, verbatim from the schema this migration found
CREATE TRIGGER trg_sve_retired_row_frozen
BEFORE UPDATE OF extraction_id, ref_id, slug, parameter_id, identity_code, icf_code, needs_code, jurisdiction, setting, claim_type, claimed_value, claimed_unit, claim_text, source_section, root_id, root_type, root_ref_id, echo_of, measurement_paradigm, device_class, root_population_note, root_classification_basis, contested, file_anchor, locator_scheme, loc_division, loc_part, loc_section, loc_subsection, loc_paragraph, loc_clause, loc_subclause, loc_division_end, loc_part_end, loc_section_end, loc_subsection_end, loc_paragraph_end, loc_clause_end, loc_subclause_end, loc_note, extraction_method, extraction_status, promoted_to_rdc_id, notes, created_at, created_by_session, figure_role, comparator, harm_finding, value_as_written, clause_id, provision_term_id ON source_value_extractions
WHEN OLD.retired_at IS NOT NULL
BEGIN
    SELECT RAISE(ABORT, 'a retired figure is history and is not changed -- write the correct figure with db.py add-extraction');
END;
CREATE VIEW v_research_scope AS
-- v_research_scope: the (language, jurisdiction) pairs the research scope OWES a search for.
--
-- The ONE home of "what is owed": every lang_jur_map row not recorded `scoped-out`. A NULL scope_status is owed --
-- an unrecorded scope never shrinks the requirement (on 2026-11-06 marking four languages `scoped-out` left every
-- other row NULL, and `coverage` read required 0/0, complete true). The fill of scope_status is a data migration
-- after owner question 5; until then the requirement is the whole map, less what is recorded `scoped-out`.
-- Readers: v_coverage_priority, `db.py coverage`.
SELECT language, jurisdiction, role
  FROM lang_jur_map
 WHERE COALESCE(scope_status, 'in-scope') <> 'scoped-out';
CREATE VIEW v_attested_term_forms AS
-- The forms of a term that name the concept itself and are attested (an instrument or another source): the set
-- v_term_names displays from and scan_debt.py matches a clause against. One home (migration 154).
SELECT form_id, term_id, alias, upper(language) AS language, jurisdiction, attestation
  FROM term_aliases
 WHERE alias_type NOT IN ('NARROWER','BROADER')
   AND attestation IN ('instrument','other_source');
CREATE VIEW v_term_names AS
WITH attested AS (SELECT * FROM v_attested_term_forms),
en_instrument AS (
    SELECT a.* FROM attested a
     WHERE a.attestation = 'instrument' AND a.language = 'EN'
       AND EXISTS (SELECT 1 FROM v_research_scope r
                    WHERE upper(r.language) = 'EN' AND r.jurisdiction = a.jurisdiction)),
pick AS (
    SELECT t.term_id, t.canonical_en,
           (SELECT form_id FROM en_instrument e WHERE e.term_id = t.term_id
              AND lower(e.alias) = lower(t.canonical_en) ORDER BY form_id LIMIT 1) AS en_label_form,
           (SELECT MIN(form_id) FROM en_instrument e WHERE e.term_id = t.term_id) AS en_first_form,
           (SELECT MIN(form_id) FROM attested o WHERE o.term_id = t.term_id
              AND o.attestation = 'instrument') AS origin_form
      FROM terms t)
SELECT p.term_id,
       p.canonical_en AS label,
       EXISTS (SELECT 1 FROM attested a WHERE a.term_id = p.term_id
                 AND lower(a.alias) = lower(p.canonical_en)) AS label_is_attested_form,
       CASE WHEN p.en_label_form IS NOT NULL THEN 'english_instrument_label'
            WHEN p.en_first_form IS NOT NULL THEN 'english_instrument_form'
            WHEN p.origin_form   IS NOT NULL THEN 'origin_instrument_form'
            ELSE 'label_ours' END AS display_basis,
       COALESCE(p.en_label_form, p.en_first_form, p.origin_form) AS display_form_id,
       COALESCE((SELECT alias FROM term_aliases f
                  WHERE f.form_id = COALESCE(p.en_label_form, p.en_first_form, p.origin_form)),
                p.canonical_en) AS display_name,
       COALESCE((SELECT upper(language) FROM term_aliases f
                  WHERE f.form_id = COALESCE(p.en_label_form, p.en_first_form, p.origin_form)),
                'EN') AS display_language,
       p.origin_form AS origin_form_id
  FROM pick p;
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
CREATE VIEW v_coverage_priority AS
SELECT
    s.slug,
    ljm.jurisdiction,
    ljm.language,
    ljm.role,
    ( (CASE ljm.role WHEN 'PRIMARY' THEN 3 ELSE 1 END)
      + (CASE WHEN (SELECT COUNT(*) FROM search_executions se2
                    WHERE se2.slug = s.slug AND se2.deferred_reason IS NULL
                      AND COALESCE(se2.absence_class, 'genuine_absence') = 'genuine_absence') = 0
              THEN 2 ELSE 0 END)
    ) AS priority_score,
    (SELECT COUNT(*) FROM search_executions se3
     WHERE se3.slug = s.slug AND se3.deferred_reason IS NULL
       AND COALESCE(se3.absence_class, 'genuine_absence') = 'genuine_absence') AS slug_searches
FROM slugs s
JOIN v_research_scope ljm        -- CROSS JOIN: every in-scope slug x every owed (lang,jur)
WHERE s.status IN ('ACTIVE', 'STUB')
  AND NOT EXISTS (
      SELECT 1 FROM search_executions se
      LEFT JOIN base_jurisdictions b ON b.jurisdiction_code = se.jurisdiction
      WHERE se.slug = s.slug
        AND se.deferred_reason IS NULL
        AND COALESCE(se.absence_class, 'genuine_absence') = 'genuine_absence'
        AND COALESCE(b.parent_code, se.jurisdiction) = ljm.jurisdiction
        AND UPPER(se.language) = ljm.language
  );
CREATE VIEW v_coverage_lens AS
SELECT slug, parameter_id, COALESCE(b.parent_code, se.jurisdiction) AS jurisdiction, UPPER(language) AS language,
       identity_code, icf_code, needs_code,
       SUM(deferred_reason IS NULL AND COALESCE(absence_class, 'genuine_absence') = 'genuine_absence') AS searches,
       SUM(deferred_reason IS NOT NULL) AS deferred
FROM search_executions se
LEFT JOIN base_jurisdictions b ON b.jurisdiction_code = se.jurisdiction
GROUP BY 1, 2, 3, 4, 5, 6, 7;
CREATE VIEW v_coverage_branch AS
SELECT slug, COALESCE(b.parent_code, se.jurisdiction) AS jurisdiction,
       target_tier, target_evidence_type, target_scope,
       COUNT(*) AS targeted_searches, SUM(results_admitted) AS admitted
FROM search_executions se
LEFT JOIN base_jurisdictions b ON b.jurisdiction_code = se.jurisdiction
WHERE deferred_reason IS NULL AND COALESCE(se.absence_class, 'genuine_absence') = 'genuine_absence'
GROUP BY 1,2,3,4,5;
CREATE VIEW v_coverage_jurisdiction AS
SELECT slug, COALESCE(b.parent_code, se.jurisdiction) AS jurisdiction,
       COUNT(*) AS searches, SUM(results_admitted) AS admitted,
       MAX(depth_method='systematic') AS reached_systematic
FROM search_executions se
LEFT JOIN base_jurisdictions b ON b.jurisdiction_code = se.jurisdiction
WHERE deferred_reason IS NULL AND COALESCE(se.absence_class, 'genuine_absence') = 'genuine_absence'
GROUP BY 1, 2;

DROP TABLE _country_code_rename;

PRAGMA user_version = 179;
