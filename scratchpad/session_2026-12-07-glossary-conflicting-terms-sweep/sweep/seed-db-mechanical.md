# 1. COLUMN NAMES reused across tables where the type, FK target or vocabulary differs

(count: 13)

## `category` — 4 tables
  - base_taxonomy_identity: type=TEXT fk=- vocab=['cognitive', 'developmental', 'general', 'mental_health', 'mobility', 'neurological', 'pain_fatigue', 'sensory']
  - rooms: type=TEXT fk=- vocab=-
  - decisions: type=TEXT fk=- vocab=['D-DOCT', 'D-METH', 'D-OP', 'D-PRES', 'D-SCHEMA']
  - gaps: type=TEXT fk=- vocab=['AUDT', 'CD', 'CI', 'CONF', 'CR', 'DEC', 'EC', 'EG', 'MX', 'RP', 'ST', 'SW']
## `check_method` — 2 tables
  - gap_mining: type=TEXT fk=- vocab=['cochrane_direct', 'composite', 'multilingual_research', 'pubmed_cluster', 'scholar_gateway_lived_experience', 'standards_body_direct']
  - supersession_check: type=TEXT fk=- vocab=['cochrane_direct', 'composite', 'multilingual_research', 'pubmed_search', 'scholar_gateway', 'standards_body_direct']
## `claim_type` — 2 tables
  - reasoning_doc_citations: type=TEXT fk=- vocab=['definitional', 'jurisdiction_value', 'numerical_spec', 'qualitative']
  - source_value_extractions: type=TEXT fk=- vocab=['absent', 'framework', 'numerical', 'qualitative', 'range']
## `code` — 3 tables
  - access_duration: type=TEXT fk=- vocab=['permanent', 'situational', 'temporary']
  - access_stakes: type=TEXT fk=- vocab=['exclusion', 'friction', 'safety-critical']
  - life_stage_modifiers: type=TEXT fk=- vocab=['CHD', 'SEN']
## `confidence` — 3 tables
  - economics_entries: type=TEXT fk=- vocab=-
  - access_need_icf: type=TEXT fk=- vocab=['confirmed', 'proposed']
  - connections: type=TEXT fk=- vocab=['HIGH', 'MODERATE']
## `kind` — 2 tables
  - base_jurisdictions: type=TEXT fk=- vocab=['country', 'meta', 'sub-national']
  - term_relations: type=TEXT fk=- vocab=['adjacent', 'broader', 'distinct', 'element has parameter', 'element has provision', 'part of']
## `merged_into` — 2 tables
  - slugs: type=TEXT fk=slugs.slug vocab=-
  - base_parameters: type=INTEGER fk=base_parameters.parameter_id vocab=-
## `outcome` — 4 tables
  - gap_mining: type=TEXT fk=- vocab=['closure_evidence_found']
  - supersession_check: type=TEXT fk=- vocab=['co1_addition_logged', 'current_best', 'divergent_no_supersession', 'pending', 'refined_by', 'superseded_by']
  - decisions: type=TEXT fk=- vocab=-
  - term_adjudications: type=TEXT fk=- vocab=['DEFERRED', 'NAMES-EXISTING', 'NAMES-NEW', 'NOT-OURS']
## `parent_code` — 3 tables
  - base_taxonomy_identity: type=TEXT fk=base_taxonomy_identity.identity_code vocab=-
  - base_icf: type=TEXT fk=base_icf.icf_code vocab=-
  - base_jurisdictions: type=TEXT fk=base_jurisdictions.jurisdiction_code vocab=-
## `pub_year` — 2 tables
  - evidence_sources: type=INTEGER fk=- vocab=-
  - source_locators: type=TEXT fk=- vocab=-
## `role` — 5 tables
  - lang_jur_map: type=TEXT fk=- vocab=['PRIMARY', 'SECONDARY']
  - evidence_source_authors: type=TEXT fk=- vocab=-
  - specification_source_links: type=TEXT fk=- vocab=['governing']
  - specification_extraction_links: type=TEXT fk=- vocab=['conditioning', 'excluded', 'governing']
  - convergence_sources: type=TEXT fk=- vocab=['clinical', 'co1', 'co2', 'discounted', 'down_weighted']
## `status` — 14 tables
  - base_taxonomy_identity: type=TEXT fk=- vocab=['active', 'deprecated']
  - convergence_assessment: type=TEXT fk=- vocab=['convergent', 'divergent', 'pending_assessment', 'single_axis']
  - economics_entries: type=TEXT fk=- vocab=-
  - slugs: type=TEXT fk=- vocab=['ACTIVE', 'MERGED', 'PROVISIONAL', 'STUB']
  - case_studies: type=TEXT fk=- vocab=-
  - rooms: type=TEXT fk=- vocab=['active', 'draft', 'retired']
  - decisions: type=TEXT fk=- vocab=['ACTIVE', 'CLOSED', 'DEFERRED', 'PROPOSED', 'RESOLVED-CONSENSUS', 'RESOLVED-EVIDENCE', 'RETIRED', 'SUPERSEDED', 'UNRESOLVED']
  - research_code_leads: type=TEXT fk=- vocab=['REFERENCE-ONLY', 'RETRIEVED', 'SUPERSEDED']
  - base_parameters: type=TEXT fk=- vocab=['active', 'merged', 'retired']
  - source_locators: type=TEXT fk=- vocab=['PROMOTED', 'REFERENCE-ONLY', 'RETIRED', 'SCREENED-OUT']
  - conflicts: type=TEXT fk=- vocab=['ACTIVE', 'CLOSED', 'DEFERRED', 'PROPOSED', 'RESOLVED-CONSENSUS', 'RESOLVED-EVIDENCE', 'RETIRED', 'SUPERSEDED', 'UNRESOLVED']
  - connections: type=TEXT fk=- vocab=['CLOSED', 'CONSUMED', 'CONSUMED-DEFERRED', 'PENDING']
  - gaps: type=TEXT fk=- vocab=-
  - translations: type=TEXT fk=- vocab=['rejected', 'requested', 'reviewed', 'translated']
## `verdict` — 2 tables
  - adversarial_findings: type=TEXT fk=- vocab=['NOT-ATTACKED', 'SURVIVED', 'SUSTAINED', 'WITHHELD-FOR-OWNER']
  - determination_gates: type=TEXT fk=- vocab=['CONTRADICTS', 'MISLINKED', 'QUESTION', 'UNDER-CONSERVATIVE', 'UNLINKED']

# 2. VOCABULARY VALUES that occur in the CHECK lists of columns with DIFFERENT names

(count: 17)

- `DEFERRED`: outcome [term_adjudications]; status [conflicts, decisions]
- `EXACT`: match_grade [evidence_population_match]; value_match [reasoning_doc_citations]
- `NOT-FOUND`: claim_match [reasoning_doc_citations]; value_match [reasoning_doc_citations]
- `PARTIAL`: claim_match [reasoning_doc_citations]; match_grade [evidence_population_match]
- `PAYWALL`: claim_match [reasoning_doc_citations]; value_match [reasoning_doc_citations]
- `SUPERSEDED`: status [conflicts, decisions, research_code_leads]; value_match [reasoning_doc_citations]
- `b`: component [base_icf]; icf_type [access_need_icf]
- `d`: component [base_icf]; icf_type [access_need_icf]
- `deferred`: citation_mining_status [evidence_sources]; data_capture_status [evidence_sources]
- `e`: component [base_icf]; icf_type [access_need_icf]
- `exclusion`: code [access_stakes]; typical_stakes [access_needs]
- `friction`: code [access_stakes]; typical_stakes [access_needs]
- `full-read`: extraction_method [source_value_extractions]; method [source_scans]
- `pending`: citation_mining_status [evidence_sources]; data_capture_status [evidence_sources]; outcome [supersession_check]; state [identity_need_icf, specifications]
- `reviewed`: extraction_status [source_value_extractions]; status [translations]
- `s`: component [base_icf]; icf_type [access_need_icf]
- `safety-critical`: code [access_stakes]; typical_stakes [access_needs]

# 3. NAME TOKENS shared by two or more tables/views (split on '_')

(count: 15)

- `source` (9): evidence_source_authors, source_clauses, source_locators, source_scans, source_slug_links, source_value_extractions, specification_source_links, v_source_admission, v_source_reach_all
- `base` (6): base_icf, base_jurisdictions, base_parameters, base_quantity_kinds, base_taxonomy_identity, base_units
- `term` (6): term_adjudications, term_aliases, term_label_picks, term_relations, v_attested_term_forms, v_term_names
- `coverage` (6): v_coverage_branch, v_coverage_jurisdiction, v_coverage_language, v_coverage_lens, v_coverage_parameter_via_admission, v_coverage_priority
- `links` (5): extraction_lens_links, source_slug_links, specification_extraction_links, specification_source_links, v_live_lens_links
- `search` (5): search_admissions, search_candidates, search_execution_artefacts, search_execution_forms, search_executions
- `evidence` (4): evidence_population_match, evidence_source_authors, evidence_sources, v_evidence_authors
- `access` (4): access_duration, access_need_icf, access_needs, access_stakes
- `extraction` (4): extraction_follow_ups, extraction_lens_links, extraction_relations, specification_extraction_links
- `icf` (4): access_need_icf, base_icf, identity_icf_map, identity_need_icf
- `lens` (4): extraction_lens_links, v_coverage_lens, v_lens_crosswalk, v_live_lens_links
- `identity` (3): base_taxonomy_identity, identity_icf_map, identity_need_icf
- `convergence` (3): convergence_assessment, convergence_sources, v_convergence_sources
- `sources` (3): convergence_sources, evidence_sources, v_convergence_sources
- `determination` (3): determination_gates, v_determination_provenance, v_open_determination_gates

# 4. TERMS-LAYER HOMONYMS (alias onto >1 term; alias equal to another term's canonical)

- alias `belastungsintoleranz` -> TERM-043,TERM-053 [de]
- alias `gangareal` -> TERM-002,TERM-048 [da]
- alias `lmb` -> TERM-079,TERM-088 [en]
- alias `move` -> TERM-057,TERM-080 [en]
- alias `ofs` -> TERM-053,TERM-054 [en]
- alias `orientation` -> TERM-028,TERM-038 [en,fr]
- alias `paso libre` -> TERM-002,TERM-021 [es]
- alias `sobrecarga sensorial` -> TERM-020,TERM-042 [es,pt]
- alias `surcharge sensorielle` -> TERM-020,TERM-042 [fr]
- alias `tall` -> TERM-061,TERM-062 [en]
- alias `unterstützte kommunikation` -> TERM-039,TERM-051 [de]
- alias `感覚過負荷` -> TERM-020,TERM-042 [ja]
- alias `길찾기` -> TERM-028,TERM-038 [ko]
- alias `corridor width` of TERM-048 equals canonical of TERM-002 `corridor width`
- alias `sensory room` of TERM-074 equals canonical of TERM-012 `sensory room`
