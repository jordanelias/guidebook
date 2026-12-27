#!/usr/bin/env python3
"""
scripts/generate/coverage_dashboard_build.py -- build the data files of the owner's research coverage dashboard.

WHAT THIS IS. One static page (coverage_dashboard.html, beside this file) and the JSON files it fetches: a matrix of
topics and parameters against jurisdictions and languages, and the extent of the work by table, by topic and by row.

WHAT IT READS. The database, the governance files and the two definitions it reuses (db.py's _SEARCH_RAN and
_COUNTED_ORIGINS, dbcore.NOT_SHOWN), all AS COMMITTED AT --ref, through `git archive` into a temporary directory: a dirty
working copy or a session branch cannot reach the page. The output is a pure function of that commit and the page source.

HOW A SEARCH COUNTS (kind_of). `searched`: it ran (_SEARCH_RAN), was meant for its subject (_COUNTED_ORIGINS) and does not
mine a source (db.py's two definitions; its research queue asks more of a search before counting it, so the queue's
measures and the matrix can differ). `followup`: it ran, but only took a document from a list, met it
by the way, or followed a source's references; the pair was not searched by it. `failed`: malformed or in the wrong index.
`notrun`: deferred. A cell takes the first of these it holds.

EACH DATA FILE IS COMPRESSED, {"gz": base64 of its gzipped JSON}, because the page's limit counts bytes as published and the
rows alone outgrew it. It stays a .json file, which the host serves; the page unpacks it (unpack). mtime is fixed, so an
unchanged table keeps its sha256 and is not published again.

THE OUTPUT IS NEVER COMMITTED: --out inside the repository is refused, as owner_browser_build.py does.

USAGE
  python3 scripts/generate/coverage_dashboard_build.py --out DIR [--ref origin/main] [--db FILE]
  --db reads another database file instead of the ref's (for testing); the page then says so.
Exit codes: 0 ok; 1 built, but too large to publish; 2 refused. It takes about a minute: db.worklist derives the state of every
parameter, jurisdiction and language.
"""
import argparse
import base64
import datetime
import gzip
import json
import os
import shutil
import sqlite3
import subprocess
import sys
import tarfile
import tempfile
from collections import defaultdict
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
KINDS = ("searched", "followup", "failed", "notrun")     # the order a cell's state is decided in
LIMIT = 16 * 1024 * 1024                                  # the most a published page may hold, all files together
NO_JUR = ""                                              # a search that names no jurisdiction
# How a pointer reads: parent table -> SQL giving (id, name). Sources are named from data/sources.json instead.
NAMES = {
    "terms": "SELECT term_id, canonical_en FROM terms",
    "base_parameters": "SELECT parameter_id, canonical_en FROM base_parameters JOIN terms USING (term_id)",
    "base_taxonomy_identity": "SELECT identity_code, display_name FROM base_taxonomy_identity",
    "base_icf": "SELECT icf_code, title FROM base_icf",
    "access_needs": "SELECT need_code, design_obligation FROM access_needs",
    "base_jurisdictions": "SELECT jurisdiction_code, name_en FROM base_jurisdictions",
    "observed_terms": "SELECT observation_id, surface_form FROM observed_terms",
    "exclusion_reasons": "SELECT reason_id, reason FROM exclusion_reasons",
    "source_value_extractions":
        "SELECT x.extraction_id, COALESCE(a.first_author_last || ' ', '') || COALESCE(e.pub_year, '') || ': ' || "
        "COALESCE(t.canonical_en, '') || COALESCE(' ' || x.claimed_value, '') || COALESCE(' ' || x.claimed_unit, '') "
        "FROM source_value_extractions x JOIN evidence_sources e USING (ref_id) JOIN v_evidence_authors a USING (ref_id) "
        "LEFT JOIN base_parameters p USING (parameter_id) LEFT JOIN terms t ON t.term_id = COALESCE(p.term_id, x.provision_term_id)",
}

# What each stage is for: our one sentence, and the owner's words it rests on, each checked against the ledger at build.
INTENT = {
    "base": ("Holds what research starts from: the slugs, the parameters and provisions, their names in each language, the jurisdictions, and how identities, access needs and ICF codes relate.",
             [("base is the substitute for me asking for a research topic directly", "2026-11-20"), ("Our base is just used to set up our research phase.", "2026-12-06")]),
    "research": ("Searches each topic across the jurisdictions and languages in scope, logs every search whatever it finds, and passes on the sources it admits.",
                 [("so that we have a genuine academically valid record of all research we have performed", "2026-12-06")]),
    "evidence": ("Records what each admitted source is, proves that record against the source itself, and gets the source read.",
                 [("Evidence is the recording of our research, and Judgment is the vetting of it to show saliency", "2026-11-28"), ("we verify we recorded things accurately", "2026-11-20")]),
    "judgment": ("Takes from each source what it says about a parameter or a provision, checks that, and says which disabled people it concerns and how closely.",
                 [("Evidence is the recording of our research, and Judgment is the vetting of it to show saliency", "2026-11-28"), ("we evaluate things in context with other related things", "2026-11-20")]),
    "synthesis": ("Weighs what different sources say about the same thing, and records where parameters and groups of people connect, agree or conflict.",
                  [("so our synthesis needs to be very dynamic in finding equivalencies/adjacencies/similarities/commonalities so that it can discuss things properly", "2026-11-12")]),
    "specification": ("Settles, for one parameter and one disability-lens, which recorded value to show and how strong the evidence for it is.",
                      [("determination means to determine the ideal within the context of all evidence factors and consequently what to choose and how to grade quality of evidence for it", "2026-11-14")]),
    "render": ("Shows the specifications to readers, read straight from the database.",
               [("we can properly establish and justify every item that gets rendered in the final phase because we can trace it all the way back to our research", "2026-12-06")]),
}
# What a stage is meant to do that no column records: (stage, text, SQL that returns rows once it is recorded, or None).
UNRECORDED = [
    ("base", "Whether the lists of slugs and parameters are complete. Nothing states everything the guide should cover, so there is nothing to measure them against.", None),
    ("base", "Your requests. The base stands in for your asking, but no table records a request or which slug or parameter came from one.", None),
    ("research", "Whether everything that exists has been found. The record can only show when repeated searches stop finding anything new.", None),
    ("judgment", "Saliency, in your word: how much an extraction matters. The nearest records are its role, its disability-lens links and the match between who was studied and who it is used for.", None),
    ("judgment", "How many statements a source holds that nobody recorded. Only another reading can show that.", None),
    ("synthesis", "Equivalences, similarities and commonalities as such. A connection can be recorded between parameters, between groups of people, as a compound effect or as a point of method, and as nothing else.", None),
    ("synthesis", "The discussion that weighs the sources. A convergence assessment has a place for its approach, and none is filled in.",
     "SELECT 1 FROM convergence_assessment WHERE synthesis_approach IS NOT NULL"),
    ("specification", "The choice made in context when sources differ, and its reason. No column holds it, so only the calculated answer can be recorded.", None),
    ("render", "What has been shown to readers. You ruled that pages are drawn from the database as they are opened and that no record of building them is kept, so only readiness can be measured here.", None),
]
SOURCES = "SELECT ref_id FROM evidence_sources WHERE superseded_by_ref_id IS NULL"
FULL = "ref_id IN (SELECT ref_id FROM source_scans WHERE text_scope = 'full' AND method = 'full-read')"
FIGURES = "SELECT extraction_id FROM source_value_extractions WHERE retired_at IS NULL"
PARAMETERS = "SELECT parameter_id FROM base_parameters WHERE status = 'active'"
EXTRACTED = "parameter_id IN (SELECT parameter_id FROM source_value_extractions WHERE retired_at IS NULL)"
CONNECTED = ("parameter_id IN (SELECT COALESCE(t.parameter_id, x.parameter_id) FROM connection_targets t JOIN connections c USING (con_id) "
             "LEFT JOIN source_value_extractions x USING (extraction_id) WHERE c.retired_at IS NULL)")
ASSESSED = "parameter_id IN (SELECT s.parameter_id FROM specifications s JOIN convergence_assessment c USING (convergence_id){})"
COVERED = (f"{FULL} AND ref_id IN (SELECT ref_id FROM source_value_extractions WHERE retired_at IS NULL) AND ref_id NOT IN (SELECT ref_id "
           "FROM source_value_extractions WHERE retired_at IS NULL AND extraction_status NOT IN ('verified', 'absent-confirmed'))")
LENS_BASIS = "SELECT link_id FROM v_live_lens_links WHERE basis {} ('context', 'carried')"
# A measure: (stage, question, label, table, SQL of the ids it counts, SQL of the ids it counts them out of or None, meaning, on the
# overview?). Both queries return the table's own key, so the rows behind a number can be shown.
ARRIVED, DONE, OWED, DOUBT, ON, STUCK = ("What reached it", "What it has done", "What is still owed", "What is in doubt", "What it passes on",
                                         "What is stuck here")
MEASURES = [
    ("base", DONE, "Slugs", "slugs", "SELECT slug FROM slugs WHERE merged_into IS NULL", None,
     "Research topics, not counting those merged into another. How complete the list is cannot be measured.", False),
    ("base", DONE, "Parameters in use", "base_parameters", PARAMETERS, None,
     "Measured quantities the guide researches. How complete the list is cannot be measured.", False),
    ("base", DONE, "Parameters with the kind of quantity recorded", "base_parameters", PARAMETERS + " AND quantity_kind IS NOT NULL", PARAMETERS,
     "Whether it is a length, a ratio, a force and so on, which is needed to convert units.", False),
    ("base", DONE, "Parameters whose accommodating direction comes from a source", "base_parameters",
     PARAMETERS + " AND accessibility_direction IS NOT NULL AND direction_ref_id IS NOT NULL", PARAMETERS,
     "Whether a higher or a lower value is more accommodating, taken from an admitted source. With no direction, from a source or the project's own, the most accommodating value cannot be picked.", True),
    ("base", DONE, "Parameters whose accommodating direction is the project's own judgment", "base_parameters",
     PARAMETERS + " AND parameter_id IN ({judged})", PARAMETERS,
     "No source is named for which way is better. The project may say it only where every figure held sets the limit on the same side, no source says the opposite "
     "and no recorded conflict says groups need opposite things, with the reason written. One that no longer passes these tests is not used and not counted here.", False),
    ("base", DONE, "Links between identities, access needs and ICF codes that you have accepted", "identity_need_icf",
     "SELECT triple_id FROM identity_need_icf WHERE retired_at IS NULL AND state = 'stated'", "SELECT triple_id FROM identity_need_icf WHERE retired_at IS NULL",
     "Each link says that an identity has an access need through an ICF code. The rest are proposals waiting for your review.", True),
    ("research", DONE, "Searches that ran", "search_executions", "SELECT exec_id FROM search_executions se WHERE {ran}", "SELECT exec_id FROM search_executions",
     "The rest did not run, or used a malformed query or the wrong index, and say nothing about what exists.", True),
    ("research", DONE, "Searches that ran and kept what came back", "search_executions",
     "SELECT exec_id FROM search_executions se WHERE {ran} AND exec_id IN (SELECT exec_id FROM search_execution_artefacts)", "SELECT exec_id FROM search_executions se WHERE {ran}",
     "What the search returned was saved, so that the log can be checked against it. Early searches were logged before this was asked for.", False),
    ("research", OWED, "Staged candidates still waiting for a decision", "search_candidates",
     "SELECT candidate_id FROM search_candidates WHERE disposition IN ('PENDING-VERIFICATION', 'REHOME')", "SELECT candidate_id FROM search_candidates",
     "Possible sources a search turned up that are neither admitted nor set aside, or that are to be moved to another slug.", True),
    ("research", OWED, "Tier 1 to 3 sources whose references are still to be followed", "evidence_sources",
     SOURCES + " AND tier <= 3 AND COALESCE(citation_mining_status, '') <> 'mined'", SOURCES + " AND tier <= 3",
     "Following what a source cites, and what cites it, finds sources that searching misses. You ruled that sources of tiers 4 to 6 need no backward following.", False),
    ("research", OWED, "Open gaps that ask for more research", "gaps", "SELECT gap_id FROM gaps WHERE {open_gap} AND category = '{research_gap}'",
     "SELECT gap_id FROM gaps WHERE category = '{research_gap}'", "Recorded places where the evidence is thin or missing.", False),
    ("research", ON, "Sources held that a search admitted", "evidence_sources",
     SOURCES + " AND ref_id IN (SELECT ref_id FROM search_admissions WHERE retired_at IS NULL)", SOURCES,
     "The rest are held with no link to the search that found them, so how they were found cannot be traced.", False),
    ("evidence", ARRIVED, "Sources held", "evidence_sources", SOURCES, None, "Admitted sources, not counting editions replaced by a later one. How many exist to be found cannot be measured.", False),
    ("evidence", DONE, "Sources verified", "evidence_sources", SOURCES + " AND verification_status = 'VERIFIED'", SOURCES,
     "Its title, authors and date were checked against the document itself or against a bibliographic index.", True),
    ("evidence", DONE, "Sources with a full bibliographic record", "evidence_sources", SOURCES + " AND metadata_quality <> 'AUTHOR-TITLE-ONLY'", SOURCES,
     "The rest have an author and a title only. The project's rule is that no work may rest on such a source.", False),
    ("evidence", DONE, "Sources read in full", "evidence_sources", f"{SOURCES} AND {FULL}", SOURCES,
     "A recorded reading of the whole text. A script's scan, or a reading of part of it, does not count.", True),
    ("evidence", DONE, "Titles in another language with a reviewed English rendering", "evidence_sources",
     SOURCES + " AND lang_detected <> 'EN' AND ref_id IN (SELECT source_row_key FROM v_translations_current WHERE source_table = 'evidence_sources' AND source_column = 'pub_title' AND status = 'reviewed')",
     SOURCES + " AND lang_detected <> 'EN'", "Reviewed by someone other than the translator. The original is always kept beside it.", False),
    ("evidence", DOUBT, "Sources whose text could not be obtained", "evidence_sources", SOURCES + " AND ref_id IN (SELECT ref_id FROM v_scan_ledger WHERE status = 'BLOCKED')", SOURCES,
     "Behind a payment or otherwise out of reach, so no full reading can be made for now.", False),
    ("evidence", ON, "Sources with at least one extraction", "evidence_sources", SOURCES + " AND ref_id IN (SELECT ref_id FROM source_value_extractions WHERE retired_at IS NULL)", SOURCES,
     "The rest are held and nothing has been taken from them yet.", False),
    ("evidence", STUCK, "Sources read in full with nothing extracted", "evidence_sources",
     f"{SOURCES} AND {FULL} AND ref_id NOT IN (SELECT ref_id FROM source_value_extractions WHERE retired_at IS NULL)", f"{SOURCES} AND {FULL}",
     "Read to the end and stopped here. Either they say nothing about a parameter or provision, or the extraction is owed.", False),
    ("judgment", ARRIVED, "Extractions", "source_value_extractions", FIGURES, None,
     "Each is one thing a source says about one parameter or provision. A source does not say how many it holds, so completeness cannot be measured.", False),
    ("judgment", DONE, "Extractions verified", "source_value_extractions", FIGURES + " AND extraction_status IN ('verified', 'absent-confirmed')", FIGURES,
     "Marked verified, or confirmed as saying nothing. Figures and statements about provisions. Marking one verified now needs a second reader who found "
     "it right; some early marks have no second reading on record.", True),
    ("judgment", DONE, "Extractions linked to a disability-lens", "source_value_extractions", FIGURES + " AND extraction_id IN (SELECT extraction_id FROM v_live_lens_links)", FIGURES,
     "Says which identity, access need or ICF code the extraction concerns.", False),
    ("judgment", DONE, "Phrases from sources judged against our terms", "observed_terms",
     "SELECT observation_id FROM observed_terms o WHERE 'DEFERRED' <> (SELECT outcome FROM term_adjudications a WHERE a.observation_id = o.observation_id ORDER BY adjudication_id DESC LIMIT 1)",
     "SELECT observation_id FROM observed_terms", "Whether the phrase names one of our parameters or provisions, a new one, or neither. The rest are undecided or were put off.", False),
    ("judgment", DONE, "Sources graded for who was studied", "evidence_sources", SOURCES + " AND ref_id IN (SELECT ref_id FROM evidence_population_match)", SOURCES,
     "How closely the people a source is about match the people it is used for.", False),
    ("judgment", OWED, "Extractions only skimmed", "source_value_extractions", FIGURES + " AND extraction_method = 'skim'", FIGURES,
     "Taken from an abstract or a quick look. A specification resting on one owes a proper reading.", False),
    ("judgment", OWED, "Extractions waiting for a reviewed English text", "source_value_extractions",
     FIGURES + " AND CAST(extraction_id AS TEXT) IN (SELECT source_row_key FROM translations WHERE source_table = 'source_value_extractions' AND source_column = 'claim_text' AND superseded_by_translation_id IS NULL AND status IN ('requested', 'translated'))",
     FIGURES + " AND CAST(extraction_id AS TEXT) IN (SELECT source_row_key FROM translations WHERE source_table = 'source_value_extractions' AND source_column = 'claim_text' AND superseded_by_translation_id IS NULL AND status <> 'rejected')",
     "Out of the extractions for which an English text was asked. You ruled that translation comes before judgment.", True),
    ("judgment", DOUBT, "Disability-lens links set from context", "extraction_lens_links", LENS_BASIS.format("IN"), "SELECT link_id FROM v_live_lens_links",
     "The source does not name the group; the link was reasoned from context or carried over. You allow this. The rest rest on the source's own words or on who took part.", False),
    ("judgment", ON, "Sources covered", "evidence_sources", f"{SOURCES} AND {COVERED}", SOURCES,
     "Your definition: read, had information extracted from it, then verified. Counted here when the source was read in full and every extraction from it is verified.", True),
    ("judgment", STUCK, "Extractions about provisions, which cannot go further than synthesis", "source_value_extractions", FIGURES + " AND provision_term_id IS NOT NULL", FIGURES,
     "The specification table accepts parameters only, so as built nothing said about a provision can become a specification.", False),
    ("synthesis", ARRIVED, "Parameters with an extraction to weigh", "base_parameters", f"{PARAMETERS} AND {EXTRACTED}", PARAMETERS, "What judgment has handed over so far.", False),
    ("synthesis", ARRIVED, "Parameters with findings from two or more independent origins", "base_parameters",
     PARAMETERS + " AND parameter_id IN (SELECT parameter_id FROM v_value_independence WHERE independent_root_count > 1)", f"{PARAMETERS} AND {EXTRACTED}",
     "Sources that repeat one original count once. Weighing agreement needs at least two origins that measured, asked disabled people or calculated; codes and standards are not counted.", False),
    ("synthesis", DONE, "Parameters with their agreement assessed to a conclusion", "base_parameters",
     f"{PARAMETERS} AND " + ASSESSED.format(" WHERE c.status <> 'pending_assessment'"), f"{PARAMETERS} AND {EXTRACTED}",
     "A convergence assessment that says whether the sources agree. One left pending does not count.", True),
    ("synthesis", DONE, "Parameters in at least one connection", "base_parameters", f"{PARAMETERS} AND {CONNECTED}", f"{PARAMETERS} AND {EXTRACTED}",
     "Recorded as bearing on another parameter, group or method. Not every parameter need have one.", True),
    ("synthesis", OWED, "Convergence assessments left pending", "convergence_assessment", "SELECT convergence_id FROM convergence_assessment WHERE status = 'pending_assessment'",
     "SELECT convergence_id FROM convergence_assessment", "Opened when a specification was made and never concluded.", False),
    ("synthesis", OWED, "Conflicts with no resolution", "conflicts",
     "SELECT conflict_id FROM conflicts WHERE status <> 'RETIRED' AND status NOT LIKE 'RESOLVED%' AND status NOT IN ('CLOSED', 'SUPERSEDED')", "SELECT conflict_id FROM conflicts WHERE status <> 'RETIRED'",
     "Places where groups of people need opposite things.", False),
    ("synthesis", STUCK, "Connections still marked pending", "connections", "SELECT con_id FROM connections WHERE retired_at IS NULL AND status = 'PENDING'",
     "SELECT con_id FROM connections WHERE retired_at IS NULL", "Recorded and not yet marked as used by later work. How many connections exist to be found cannot be measured.", True),
    ("specification", DONE, "Parameters with a specification in force", "base_parameters", f"{PARAMETERS} AND parameter_id IN (SELECT parameter_id FROM specifications WHERE retired_at IS NULL)",
     f"{PARAMETERS} AND {EXTRACTED}", "Out of the parameters that hold an extraction.", True),
    ("specification", DONE, "Parameters ever given a specification", "base_parameters", f"{PARAMETERS} AND parameter_id IN (SELECT parameter_id FROM specifications)", f"{PARAMETERS} AND {EXTRACTED}",
     "Counts retired ones too. A specification is retired when new evidence means it must be settled again.", False),
    ("specification", DOUBT, "Specifications retired", "specifications", "SELECT specification_id FROM specifications WHERE retired_at IS NOT NULL", "SELECT specification_id FROM specifications",
     "Kept for the record and no longer shown.", True),
    ("specification", DOUBT, "Open questions holding a specification back", "determination_gates", "SELECT gate_id FROM determination_gates WHERE resolved_at IS NULL", "SELECT gate_id FROM determination_gates",
     "Until one is settled the answer cannot be more than provisional.", False),
    ("specification", ON, "Sources that support a specification in force", "evidence_sources", "SELECT ref_id FROM v_source_reach_all WHERE reaches = 1", SOURCES,
     "How much of what was gathered reaches an answer a reader could see.", False),
    ("render", ARRIVED, "Specifications ready to show", "specifications", "SELECT specification_id FROM v_best_practice", "SELECT specification_id FROM specifications WHERE retired_at IS NULL",
     "In force, and stated or provisional.", True),
]
ACROSS = [
    ("across", OWED, "Open gaps of every kind", "gaps", "SELECT gap_id FROM gaps WHERE {open_gap}", "SELECT gap_id FROM gaps",
     "Anything recorded as missing, wrong or undecided, faults in the project's own tools included. The list does not say which stage a gap belongs to.", True),
    ("across", OWED, "Questions a reviewer left for you", "adversarial_findings", "SELECT finding_id FROM adversarial_findings WHERE verdict = 'WITHHELD-FOR-OWNER' AND disposition IS NULL",
     "SELECT finding_id FROM adversarial_findings WHERE verdict = 'WITHHELD-FOR-OWNER'", "Points a reviewer judged to be yours to decide.", True),
]
STANDING = "SELECT finding_id FROM adversarial_findings WHERE verdict = 'SUSTAINED'{} AND {}"
STANDING_MEANS = ("A reviewer attacks the work after it is done. These objections were upheld and are neither repaired, rejected nor ruled on; "
                  "the rest of the upheld ones are settled.")
# One kind of thing followed through the stages, each step counted out of the first.
CHAINS = [
    ("Sources", "evidence_sources", [("Held", SOURCES), ("Verified", SOURCES + " AND verification_status = 'VERIFIED'"), ("Read in full", f"{SOURCES} AND {FULL}"),
                 ("With an extraction", SOURCES + " AND ref_id IN (SELECT ref_id FROM source_value_extractions WHERE retired_at IS NULL)"),
                 ("Covered: read, extracted, verified", f"{SOURCES} AND {COVERED}"), ("Supporting a specification in force", "SELECT ref_id FROM v_source_reach_all WHERE reaches = 1")]),
    ("Parameters", "base_parameters", [("In use", PARAMETERS), ("Searched for by a search that ran", PARAMETERS + " AND parameter_id IN (SELECT parameter_id FROM search_executions se WHERE {ran} "
                        "UNION SELECT p.parameter_id FROM search_executions se JOIN search_execution_forms f USING (exec_id) JOIN term_aliases a USING (form_id) "
                        "JOIN base_parameters p ON p.term_id = a.term_id WHERE {ran})"),
                    ("With an extraction", f"{PARAMETERS} AND {EXTRACTED}"), ("In a connection", f"{PARAMETERS} AND {CONNECTED}"),
                    ("Agreement of sources concluded", f"{PARAMETERS} AND " + ASSESSED.format(" WHERE c.status <> 'pending_assessment'")),
                    ("With a specification in force", f"{PARAMETERS} AND parameter_id IN (SELECT parameter_id FROM specifications WHERE retired_at IS NULL)"),
                    ("Ready to show", f"{PARAMETERS} AND parameter_id IN (SELECT parameter_id FROM v_best_practice)")]),
]


# ---- core: plain values in, plain values out -------------------------------------------------------------------------

def kind_of(s, counted_origins):
    if s["deferred_reason"] is not None:
        return "notrun"
    if not s["ran"]:
        return "failed"
    return "searched" if s["origin"] in counted_origins and s["mined_ref_id"] is None else "followup"


def cell(entries):
    """The state of one cell and its distinct sources. entries: (kind, returned something, refs)."""
    refs = {r for _, _, rs in entries for r in rs}
    kind = min((k for k, _, _ in entries), key=KINDS.index)
    if kind == "searched":
        kind = "admitted" if refs else "found" if any(f for k, f, _ in entries if k == "searched") else "none"
    return kind, len(refs)


def columns_of(scope, searches, jurisdictions):
    """The three sets of columns, the `all` column first. pairs = how many in-scope pairs a column stands for."""
    pairs = {(p["jurisdiction"], p["language"]): p["role"] for p in scope}
    seen = set(pairs) | {(s["jur"], s["lang"]) for s in searches}
    in_scope = lambda i, v: sum(p[i] == v for p in pairs)                                      # noqa: E731

    def group(jur, n):
        return "none" if jur == NO_JUR else (jurisdictions.get(jur, {}).get("research_priority") or "unranked") if n else "out"

    def order(c):
        # after the ranked groups: in scope but unranked, no jurisdiction named, out of scope
        rank = {"unranked": "a", "none": "b", "out": "c"}.get(c["group"], c["group"])
        return (rank, jurisdictions.get(c["jur"], {}).get("name_en") or c["jur"],
                pairs.get((c["jur"], c["lang"]), "Z"), c["lang"])

    pair = [{"key": f"{j}|{l}", "jur": j, "lang": l, "pairs": int((j, l) in pairs), "group": group(j, (j, l) in pairs)}
            for j, l in seen]
    jur = [{"key": j, "jur": j, "lang": "", "pairs": in_scope(0, j), "group": group(j, in_scope(0, j))}
           for j in {j for j, _ in seen}]
    lang = [{"key": l, "jur": "", "lang": l, "pairs": in_scope(1, l), "group": "language" if in_scope(1, l) else "out"}
            for l in {l for _, l in seen}]
    whole = {"key": "*", "jur": "", "lang": "", "pairs": len(pairs), "group": "all"}
    return {"pair": [whole, *sorted(pair, key=order)], "jurisdiction": [whole, *sorted(jur, key=order)],
            "language": [whole, *sorted(lang, key=lambda c: (c["group"] == "out", -c["pairs"], c["lang"]))]}


def matrix_row(key, name, entries, scope_pairs, units=0, **more):
    """One row. entries: (search, kind, returned something, refs, unit), unit = the slug or parameter the entry is for.
    units = how many slugs or parameters in the row a search is owed for; a cell's third number is how many
    (unit, in-scope pair) combinations were searched, of the units x pairs it stands for."""
    held = defaultdict(list)
    for e in entries:
        s = e[0]
        for mode, col in (("pair", f"{s['jur']}|{s['lang']}"), ("jurisdiction", s["jur"]), ("language", s["lang"]), ("*", "*")):
            held[mode, col].append(e)
    cells = {m: {} for m in ("pair", "jurisdiction", "language")}
    for (mode, col), es in held.items():
        state, n = cell([(k, f, r) for _, k, f, r, _ in es])
        done = {(u, s["jur"], s["lang"]) for s, k, _, _, u in es
                if k == "searched" and u is not None and (s["jur"], s["lang"]) in scope_pairs}
        out = [state, n, len(done), sorted({s["exec_id"] for s, *_ in es})]
        for m in (cells if mode == "*" else (mode,)):
            cells[m][col] = out
    return {"key": key, "name": name, "units": units, "cells": cells, **more}


def grouped_rows(groups, by_leaf, scope_pairs, everything):
    """The `all` row, then each group followed by its leaves. groups: (key, name, [(leaf key, name, owed, extra)])."""
    rows, total = [], 0
    for gkey, gname, leaves in groups:
        kids = [matrix_row(k, n, by_leaf.get(k, []), scope_pairs, int(owed), parent=gkey, **extra)
                for k, n, owed, extra in leaves]
        units = sum(k["units"] for k in kids)
        total += units
        rows += [matrix_row(gkey, gname, [e for k, *_ in leaves for e in by_leaf.get(k, [])], scope_pairs, units,
                            slugs=len(kids)), *kids]
    return [matrix_row("*", everything, [e for es in by_leaf.values() for e in es], scope_pairs, total), *rows]


def topic_rows(searches, slugs, parameters, scope_pairs, set_aside):
    by_leaf = defaultdict(list)
    for s in searches:
        leaf = s["slug"] or (f"parameter {s['parameter_id']}" if s["parameter_id"] else "source")
        by_leaf[leaf].append((s, s["kind"], s["returned"], s["refs"], s["slug"] if s["slug"] in slugs and not set_aside(slugs[s["slug"]]) else None))
    merged = defaultdict(list)
    for s in slugs.values():
        if s["merged_into"]:
            merged[s["merged_into"]].append(s["slug"])
    groups = [(f"topic {t}", t, [(s["slug"], s["slug"], not set_aside(s),
                                 {"merged": merged[s["slug"]], "aside": set_aside(s)})
                                for s in slugs.values() if s["topic_directory"] == t and not s["merged_into"]])
              for t in sorted({s["topic_directory"] for s in slugs.values()})]
    loose = sorted((k for k in by_leaf if k not in slugs), key=lambda k: (k == "source", parameters.get(k.removeprefix("parameter "), {}).get("name", "")))
    groups.append(("loose", "Searches that name no slug", [
        (k, "Follow up a source, for no parameter" if k == "source" else "For the parameter " + parameters[k.removeprefix("parameter ")]["name"], False, {}) for k in loose]))
    return grouped_rows(groups, by_leaf, scope_pairs, "All topics")


def parameter_rows(searches, parameters, reached, scope_pairs):
    """A search belongs to each parameter it was for (s["params"]: the one it names, and any whose recorded name it
    used), and, as a follow-up, to each other parameter a source it admitted has a live extraction for (reached:
    ref_id -> parameter ids)."""
    by_leaf = defaultdict(list)
    for s in searches:
        named = set(s["params"])
        hit = {p for r in s["refs"] for p in reached.get(r, ())}
        for p in s["params"]:
            by_leaf[p].append((s, s["kind"], s["returned"], s["refs"], p))
        for p in sorted(hit - named):
            by_leaf[p].append((s, "followup", True, [r for r in s["refs"] if p in reached.get(r, ())], None))
        if not named and not hit:
            by_leaf["none"].append((s, s["kind"], s["returned"], s["refs"], None))
    live = [p for p in parameters.values() if p["status"] == "active"]
    groups = [(f"domain {d}", d or "no domain recorded",
               [(str(p["parameter_id"]), p["name"], True, {}) for p in sorted(live, key=lambda p: p["name"].lower()) if (p["domain"] or "") == d])
              for d in sorted({p["domain"] or "" for p in live}, key=lambda d: (d == "", d))]
    groups.append(("loose", "Searches that reach no parameter", [("none", "No parameter named, none reached", False, {})]))
    return grouped_rows(groups, by_leaf, scope_pairs, "All parameters")


def is_retired(row, live_links):
    """Retired or superseded: retired_at or a superseded_by_* pointer is set, the row's status says RETIRED, or it is a
    disability-lens link that v_live_lens_links (live_links) no longer holds, its extraction being retired."""
    return (row.get("retired_at") is not None or str(row.get("status")).upper() == "RETIRED"
            or any(v is not None for c, v in row.items() if c.startswith("superseded_by_"))
            or ("extraction_id" in row and "link_id" in row and row["link_id"] not in live_links))


def day(stamp):
    return stamp.replace("T", " ")[:16]


def table_extent(name, stage, rows, retired_row):
    """Every `<x>_by_session` names a session that wrote; its date is the `<x>_at` beside it."""
    acts = [c[:-len("_by_session")] for c in (rows[0] if rows else ()) if c.endswith("_by_session")]
    when = sorted(day(r[a + "_at"]) for r in rows for a in acts if r.get(a + "_at"))
    retired = sum(map(retired_row, rows))
    return {"table": name, "stage": stage, "rows": len(rows), "live": len(rows) - retired, "retired": retired,
            "sessions": len({r[a + "_by_session"] for r in rows for a in acts} - {None}),
            "first": when[0] if when else None, "last": when[-1] if when else None}


def topic_extent(T, searches, slug_of, param_of, slugs, states, retired_row):
    """For each measure, which slugs each piece of work belongs to: a search by the slug it names; a source by the slugs
    it is linked to or was admitted under; an extraction, lens link, connection, convergence or specification by the
    source it rests on. A conflict, and a connection that names no extraction, names parameters only: no slug."""
    live = lambda t: [r for r in T[t] if not retired_row(r)]                                     # noqa: E731
    src = defaultdict(set)
    for r in T["source_slug_links"]:
        src[r["ref_id"]].add(slug_of(r["slug"]))
    for s in searches:
        for ref in s["refs"] if s["slug"] else ():
            src[ref].add(s["slug"])
    ex, par = {}, defaultdict(set)
    for x in live("source_value_extractions"):
        ex[x["extraction_id"]] = src[x["ref_id"]] | ({slug_of(x["slug"])} if x["slug"] else set())
        if x["parameter_id"]:
            par[param_of(x["parameter_id"])] |= ex[x["extraction_id"]]
    all_ex = {x["extraction_id"]: src[x["ref_id"]] for x in T["source_value_extractions"]}
    con = {r["con_id"]: set() for r in live("connections")}
    for t in T["connection_targets"]:
        if t["con_id"] in con:
            con[t["con_id"]] |= all_ex.get(t["extraction_id"], set()) | ({slug_of(t["slug"])} if t["slug"] else set())
    conv = {r["convergence_id"]: set() for r in live("convergence_assessment")}
    for r in T["convergence_sources"]:
        if r["convergence_id"] in conv:
            conv[r["convergence_id"]] |= src[r["ref_id"]]
    spec = {r["specification_id"]: set() for r in T["specifications"]}
    for r in T["specification_extraction_roles"]:
        spec[r["specification_id"]] |= all_ex.get(r["extraction_id"], set())
    full = {r["ref_id"] for r in T["source_scans"] if r["text_scope"] == "full" and r["method"] == "full-read"}
    part = {r["ref_id"] for r in T["source_scans"]} - full
    admitted = defaultdict(set)
    for s in searches:
        for ref in s["refs"]:
            admitted[ref] |= {s["slug"]} - {None}
    measures = [
        ("Searches logged", "research", {s["exec_id"]: {s["slug"]} - {None} for s in searches}),
        ("Searches that ran", "research", {s["exec_id"]: {s["slug"]} - {None} for s in searches if s["ran"]}),
        ("Sources admitted by its searches", "research", admitted),
        ("Sources held for it", "evidence", {r["ref_id"]: src[r["ref_id"]] for r in T["evidence_sources"]}),
        ("Sources read in full", "evidence", {r: src[r] for r in full}),
        ("Sources read in part", "evidence", {r: src[r] for r in part}),
        ("Extractions", "judgment", ex),
        ("Parameters reached", "judgment", par),
        ("Disability-lens links", "judgment", {r["link_id"]: ex[r["extraction_id"]] for r in live("extraction_lens_links") if r["extraction_id"] in ex}),
        ("Connections", "synthesis", con),
        ("Conflicts", "synthesis", {r["conflict_id"]: set() for r in live("conflicts")}),
        ("Convergence assessments", "synthesis", conv),
        *((f"Specifications: {st.replace('_', ' ')}", "specification",
           {r["specification_id"]: spec[r["specification_id"]] for r in live("specifications") if r["state"] == st}) for st in states),
        ("Specifications: retired", "specification", {r["specification_id"]: spec[r["specification_id"]] for r in T["specifications"] if retired_row(r)}),
    ]
    count = lambda keep: [sum(1 for ss in ids.values() if keep(ss)) for _, _, ids in measures]    # noqa: E731
    mine = [s for s in slugs.values() if not s["merged_into"]]
    topics = sorted({s["topic_directory"] for s in mine})
    return {"measures": [[n, st] for n, st, _ in measures],
            "slugs": [[s["slug"], s["topic_directory"], count(lambda ss: s["slug"] in ss)] for s in mine],
            "topics": [[t, t, count(lambda ss, own={s["slug"] for s in mine if s["topic_directory"] == t}: ss & own)] for t in topics],
            "loose": count(lambda ss: not ss), "total": count(lambda ss: True)}


def credit(t):
    if t["status"] == "requested":
        return "An English translation has been asked for and is not yet written."
    who = f"Translated by {t['translator_name'] or 'a translator not named'} ({t['translator_kind'] or 'kind not recorded'}); "
    return who + (f"reviewed by {t['reviewed_by_name']} on {day(t['reviewed_at'])}." if t["status"] == "reviewed" else "not yet reviewed.")


def packed(values):
    """One column: as it is, or as a list of its distinct values and an index per row when that is shorter."""
    distinct = list(dict.fromkeys(values))
    if len(distinct) * 2 > len(values):
        return {"v": values}
    at = {v: i for i, v in enumerate(distinct)}
    return {"d": distinct, "v": [at[v] for v in values]}


def record_file(table, key, rows, pointers, names, english, retired_row):
    """The rows of one table for the Records view: columns that hold something, ids with their names, English beside."""
    credits, cols, empty = {}, [], []
    for c in rows[0]:
        values = [r[c] for r in rows]
        if all(v is None for v in values):
            empty.append(c)
            continue
        col = {"n": c, **packed(values)}
        parent = pointers.get(c)
        if parent == "evidence_sources":
            col["source"] = 1
        elif parent in names:
            used = {str(v) for v in values if v is not None}
            col["names"] = {k: v for k, v in names[parent].items() if k in used}
        said = {i: english[table, c, str(r[key])] for i, r in enumerate(rows) if key and (table, c, str(r[key])) in english}
        if said:
            col["en"] = {i: [t["translated_text"], credits.setdefault(credit(t), len(credits))] for i, t in said.items()}
        cols.append(col)
    return {"key": key, "cols": cols, "empty": empty, "credits": list(credits), "retired": [i for i, r in enumerate(rows) if retired_row(r)]}


def reconciliation(searches, sources, withdrawn, loose_candidates, unlisted_pairs):
    kinds = defaultdict(int)
    for s in searches:
        kinds[s["kind"]] += 1
    through = {r for s in searches for r in s["refs"]}
    bare = [s for s in searches if s["results_admitted"] > len(s["refs"]) + len(s["withdrawn"])]
    return {"logged": len(searches), "kinds": kinds, "sources": len(sources), "through": len(through),
            "unlinked": sorted(set(sources) - through), "admissions": sum(len(s["refs"]) for s in searches), "withdrawn": withdrawn,
            "bare": len(bare), "bareSources": sum(s["results_admitted"] - len(s["refs"]) - len(s["withdrawn"]) for s in bare),
            "looseCandidates": loose_candidates, "unlistedPairs": unlisted_pairs}


# ---- edges: git, the database, files ---------------------------------------------------------------------------------

def rows_of(conn, sql):
    return [dict(r) for r in conn.execute(sql)]


def load_searches(conn, ran_sql, counted_origins, slug_of, param_of):
    refs, withdrawn = defaultdict(list), defaultdict(list)
    for a in rows_of(conn, "SELECT exec_id, ref_id, retired_at FROM search_admissions ORDER BY 1, 2"):
        (withdrawn if a["retired_at"] else refs)[a["exec_id"]].append(a["ref_id"])
    fired = defaultdict(list)
    for f in rows_of(conn, "SELECT x.exec_id, p.parameter_id FROM search_execution_forms x JOIN term_aliases a USING "
                           "(form_id) JOIN base_parameters p USING (term_id) ORDER BY 1, 2"):
        fired[f["exec_id"]].append(f["parameter_id"])
    out = rows_of(conn, f"SELECT se.*, {ran_sql} AS ran, COALESCE(b.parent_code, se.jurisdiction, '{NO_JUR}') AS jur, "
                        "UPPER(se.language) AS lang FROM search_executions se LEFT JOIN base_jurisdictions b "
                        "ON b.jurisdiction_code = se.jurisdiction ORDER BY se.exec_id")
    for s in out:
        s.update(refs=refs[s["exec_id"]], withdrawn=withdrawn[s["exec_id"]], slug=slug_of(s["slug"]), logged_slug=s["slug"],
                 parameter_id=param_of(s["parameter_id"]), kind=kind_of(s, counted_origins),
                 returned=s["results_found"] > 0 or s["results_admitted"] > 0)
        s["params"] = sorted({str(param_of(p)) for p in (s["parameter_id"], *fired[s["exec_id"]]) if p})
    return out


def pointers_of(conn, table):
    """Which table each column points into: its foreign keys, and two pointers the schema does not declare."""
    out = {f["from"]: f["table"] for f in rows_of(conn, f'PRAGMA foreign_key_list("{table}")')}
    for c in rows_of(conn, f'PRAGMA table_info("{table}")'):
        if c["name"].endswith("ref_id") or c["name"] == "source_ref":
            out.setdefault(c["name"], "evidence_sources")
        if c["name"] == "jurisdiction":
            out.setdefault(c["name"], "base_jurisdictions")
    return out


def evaluate(conn, db, dbcore, stage_ids, stage_map, coverage, scope):
    """The state of each stage: its measures, and apart from them the ids behind each (a list a page loads on demand)."""
    # The parameters whose judged direction the engine would use today (`dbcore.judgment_bar`, its one definition).
    judged = [p for p, d in conn.execute("SELECT parameter_id, accessibility_direction FROM base_parameters WHERE "
                                         "accessibility_direction IS NOT NULL AND direction_ref_id IS NULL")
              if not dbcore.judgment_bar(conn, p, d)]
    fill = {"ran": db._SEARCH_RAN, "open_gap": db._OPEN_GAP, "research_gap": db.RESEARCH_GAP_CATEGORY,
            "judged": ",".join(map(str, judged))}
    ids = lambda sql: {r[0] for r in conn.execute(sql.format(**fill))}                          # noqa: E731
    behind, out = {}, {s: [] for s in (*stage_ids, "across")}

    def add(stage, ask, label, means, n, of, key=False, **more):
        out[stage].append({"id": f"{stage} {label}", "ask": ask, "label": label, "means": means, "n": n, "of": of, "key": key, **more})

    def counted(stage, ask, label, table, got, of, means, key=False):
        got, of = ids(got), of and ids(of)
        if of is not None and not got <= of:
            raise SystemExit(f"coverage_dashboard_build: {label!r} counts rows outside what it is counted out of")
        behind[f"{stage} {label}"] = {"got": sorted(got), "rest": sorted((of or got) - got)}
        add(stage, ask, label, means, len(got), of if of is None else len(of), key, table=table)

    whole = coverage["rows"]["topics"][0]
    add("research", ARRIVED, "Combinations of slug, jurisdiction and language searched at least once",
        "Out of every slug in every jurisdiction and language in scope, not counting slugs set aside for now. Opens the coverage table.",
        whole["cells"]["pair"]["*"][2], whole["units"] * len(scope), True, go="coverage")
    left = db.next_run()["left"]        # "24 of 32": still to do, of all
    for what, label, how in (
            ("jurisdictions", "Pairs of jurisdiction and main language finished", "when each required kind of source has been searched for once in the "
             "jurisdiction's own instruments. A jurisdiction with two main languages counts twice."),
            ("topics", "Slugs finished in a language", "when each required kind of source has been searched for once for the slug in that language, "
             "whatever country the search named or if it named none.")):
        todo, of = map(int, left[what].split(" of "))
        add("research", DONE, label, "By the rule the research queue follows: finished " + how, of - todo, of, False)
    units = db._research_units(conn, db.research_config())     # every unit, finished and capped ones too
    tally, states = defaultdict(int), defaultdict(lambda: [0, 0])      # parameter -> [with a name, without]
    for u in units:
        tally[u["state"]] += 1
        states[u["parameter_id"]][not u["attested_forms_required"]] += 1
    every, named = len(units), sum(with_name for with_name, _ in states.values())
    add("base", ON, "Combinations of parameter, jurisdiction and language with a name to search by",
        "A written form of the parameter's name, in that language, found in a source from that jurisdiction or tied to none. Without one the research "
        "queue can only try a proposed wording or the topic's English label: what such a search finds counts, an empty result does not.",
        named, every, True, list={"heads": ["Parameter", "With a name", "Without"], "rows": [
            [coverage["parameters"][str(p)], *s] for p, s in states.items()]})
    add("research", ON, "Combinations of parameter, jurisdiction and language where searches stopped finding anything new",
        "Your test for when research is done. The queue counts only searches that used a name recorded from a source and saved their results, so the "
        f"coverage table shows searches this measure does not count. {tally['stopped_at_cap']:,} more were stopped at the limit on attempts.",
        tally["saturated"], every, False)
    pairs = rows_of(conn, "SELECT l.ref_id, count(*) AS n, sum(l.status = 'BLOCKED') AS blocked, sum(o.ref_id IS NOT NULL) AS owed "
                          "FROM v_scan_ledger l LEFT JOIN v_reading_owed o USING (ref_id, parameter_id) GROUP BY 1")
    add("evidence", OWED, "Pairs of source and parameter still to be read",
        "Every source is to be read in full for every parameter in use, so that silence is a finding and not an oversight.",
        sum(p["owed"] for p in pairs), sum(p["n"] for p in pairs), True,
        list={"heads": ["Source", "Owed", "Of", "Text out of reach"], "rows": [[p["ref_id"], p["owed"], p["n"], p["blocked"]] for p in pairs], "sources": 1})
    for m in MEASURES:
        counted(*m)
    for s in stage_ids:
        there = ",".join(f"'{t}'" for t, st in stage_map.items() if st == s)
        counted(s, DOUBT, "Reviewers' objections still standing", "adversarial_findings", STANDING.format(" AND COALESCE(disposition, 'PROVISIONAL-DISPUTED') = 'PROVISIONAL-DISPUTED'", f"subject_table IN ({there})"),
                STANDING.format("", f"subject_table IN ({there})"), STANDING_MEANS)
    for m in ACROSS:
        counted(*m)
    counted("across", DOUBT, "Reviewers' objections still standing, every stage", "adversarial_findings",
            STANDING.format(" AND COALESCE(disposition, 'PROVISIONAL-DISPUTED') = 'PROVISIONAL-DISPUTED'", "1"), STANDING.format("", "1"),
            STANDING_MEANS + " Some name no table, or one that belongs to no single stage.", True)
    chains = [{"name": name, "table": table, "steps": [[label, len(ids(sql))] for label, sql in steps]} for name, table, steps in CHAINS]
    for (name, _, steps) in CHAINS:
        for label, sql in steps:
            behind[f"{name} {label}"] = {"got": sorted(ids(sql)), "rest": sorted(ids(steps[0][1]) - ids(sql))}
    return {"stages": [{"id": s, "ours": INTENT[s][0], "quotes": INTENT[s][1], "measures": out[s],
                        "unrecorded": [t for st, t, sql in UNRECORDED if st == s and not (sql and ids(sql))]} for s in stage_ids],
            "across": out["across"], "chains": chains}, behind


def build(conn, root, db, dbcore, commit):
    """Every output file as {relative path: value}."""
    gov = lambda n: yaml.safe_load((root / "governance" / n).read_text(encoding="utf-8"))       # noqa: E731
    stage_ids = [s["id"] for s in gov("pipeline-contract.yaml")["stages"]]
    stage_map, queue = gov("stage-map.yaml")["tables"], gov("research-contract.yaml")["coverage"]
    live_tables = {r["name"] for r in rows_of(conn, "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'")}
    if unmapped := sorted(live_tables - set(stage_map)):
        print(f"coverage_dashboard_build: tables governance/stage-map.yaml does not place: {unmapped}", file=sys.stderr)
    with_rows = {m[3] for m in (*MEASURES, *ACROSS)}
    shown = {t: stage_map.get(t, "no stage recorded") for t in sorted(live_tables)
             if stage_map.get(t) in (*stage_ids, "cross-stage", None) or t in with_rows}
    info = {t: rows_of(conn, f'PRAGMA table_info("{t}")') for t in shown}
    T = {t: rows_of(conn, "SELECT {} FROM \"{}\"".format(", ".join(
        f'"{c["name"]}"' for c in info[t] if c["name"] not in dbcore.NOT_SHOWN.get(t, ())), t)) for t in shown}
    live_links = {r["link_id"] for r in rows_of(conn, "SELECT link_id FROM v_live_lens_links")}
    retired_row = lambda r: is_retired(r, live_links)                                           # noqa: E731

    slugs = {s["slug"]: s for s in rows_of(conn, "SELECT slug, topic_directory, merged_into FROM slugs ORDER BY slug")}
    slug_of = lambda s: s and (slugs[s]["merged_into"] or s)                                    # noqa: E731
    parameters = {str(p["parameter_id"]): p for p in rows_of(
        conn, "SELECT parameter_id, status, merged_into, canonical_en AS name, domain FROM base_parameters JOIN terms USING (term_id)")}
    param_of = lambda p: p and (parameters[str(p)]["merged_into"] or p)                         # noqa: E731
    jurisdictions = {j["jurisdiction_code"]: j for j in rows_of(conn, "SELECT jurisdiction_code, name_en, research_priority FROM base_jurisdictions")}
    scope = rows_of(conn, "SELECT language, jurisdiction, role FROM v_research_scope")
    scope_pairs = {(p["jurisdiction"], p["language"]) for p in scope}
    searches = load_searches(conn, db._SEARCH_RAN, db._COUNTED_ORIGINS, slug_of, param_of)
    reached = defaultdict(set)
    for x in T["source_value_extractions"]:
        if x["parameter_id"] and not retired_row(x):
            reached[x["ref_id"]].add(str(param_of(x["parameter_id"])))
    columns = columns_of(scope, searches, jurisdictions)
    set_aside = lambda s: s["topic_directory"] in queue["excluded_directories"] or s["slug"] in queue["excluded_slugs"]  # noqa: E731

    # The current English rendering of a cell, else the request for one that is still open.
    english = {(t["source_table"], t["source_column"], t["source_row_key"]): t for sql in (
        "SELECT * FROM translations WHERE status = 'requested' AND target_language = 'EN'",
        "SELECT * FROM v_translations_current WHERE target_language = 'EN'") for t in rows_of(conn, sql)}
    said = lambda table, column, key: (t := english.get((table, column, str(key)))) and [t["translated_text"], credit(t)]  # noqa: E731
    sources = {r["ref_id"]: {**r, "en": said("evidence_sources", "pub_title", r["ref_id"])} for r in rows_of(
        conn, "SELECT e.ref_id, a.author_display AS author, a.contributor_display AS contributors, e.pub_year AS year, "
              "e.pub_title AS title, e.lang_detected AS lang, e.tier FROM evidence_sources e JOIN v_evidence_authors a USING (ref_id) ORDER BY 1")}
    candidates = defaultdict(list)
    for c in rows_of(conn, "SELECT candidate_id, exec_id, title, locator, disposition, why_not_admitted AS why FROM search_candidates ORDER BY 1"):
        candidates[c["exec_id"]].append({**c, "en": said("search_candidates", "title", c["candidate_id"])})
    names = {t: {str(k): v for k, v in conn.execute(sql) if v} for t, sql in NAMES.items()}
    unlisted = conn.execute("SELECT count(*) FROM lang_jur_map").fetchone()[0] - sum(
        (r["jurisdiction"], r["language"]) in {(c["jur"], c["lang"]) for c in columns["pair"]}
        for r in rows_of(conn, "SELECT jurisdiction, language FROM lang_jur_map"))

    extent = [table_extent(t, st, T[t], retired_row) for t, st in shown.items()]
    keep = ("exec_id", "jur", "logged_slug", "parameter_id", "params", "jurisdiction", "lang", "query_text", "engine", "origin", "kind", "absence_class",
            "deferred_reason", "results_found", "results_screened", "results_admitted", "refs", "withdrawn", "findings_note", "mined_ref_id")
    files = {
        "data/coverage.json": {
            "commit": commit, "columns": columns, "scope": sorted(scope_pairs),
            "jurisdictions": {k: v["name_en"] for k, v in jurisdictions.items()},
            "parameters": {k: v["name"] for k, v in parameters.items()},
            "rows": {"topics": topic_rows(searches, slugs, parameters, scope_pairs, set_aside),
                     "parameters": parameter_rows(searches, parameters, reached, scope_pairs)},
            "check": reconciliation(searches, sources, sum(len(s["withdrawn"]) for s in searches), len(candidates[None]), unlisted)},
        "data/searches.json": [{**{k: s[k] for k in keep}, "date": day(s["created_at"]), "candidates": candidates[s["exec_id"]]} for s in searches],
        "data/sources.json": sources,
        "data/extent.json": {"tables": extent, "topics": topic_extent(
            T, searches, slug_of, param_of, slugs, sorted(dbcore.check_values(conn, "specifications", "state")), retired_row)}}
    evaluation, behind = evaluate(conn, db, dbcore, stage_ids, stage_map, files["data/coverage.json"], scope)
    ledger = (root / "references" / "project-standards.md").read_text(encoding="utf-8")
    for sid, (ours, quotes) in INTENT.items():
        for quote, _ in quotes:
            if not dbcore.count_ledger_quote(ledger, quote):
                raise SystemExit(f"coverage_dashboard_build: the owner's words shown for {sid} are not in references/project-standards.md: {quote!r}")
    files["data/extent.json"]["readable"] = [t for t, st in shown.items() if T[t] and (st in stage_ids or t in with_rows)]
    files["data/stages.json"] = evaluation
    files["data/behind.json"] = behind
    for t in files["data/extent.json"]["readable"]:
        keys = [c["name"] for c in info[t] if c["pk"]]
        files[f"data/rows/{t}.json"] = record_file(t, keys[0] if len(keys) == 1 else None, T[t], pointers_of(conn, t), names, english, retired_row)
    return files


def git(*args):
    return subprocess.run(["git", "-C", str(REPO), *args], check=True, stdout=subprocess.PIPE).stdout


def squeezed(value):
    raw = json.dumps(value, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    return json.dumps({"gz": base64.b64encode(gzip.compress(raw, mtime=0)).decode("ascii")})


def write(out, files):
    shutil.copyfile(HERE / "coverage_dashboard.html", out / "index.html")
    for old in (out / "data").rglob("*.json"):      # a table that is gone leaves no file behind
        old.unlink()
    for name, value in files.items():
        path = out / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(squeezed(value), encoding="utf-8")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--ref", default="origin/main")
    ap.add_argument("--db", type=Path)
    a = ap.parse_args(argv)
    out = a.out.resolve()
    if out.is_relative_to(REPO):
        print("coverage_dashboard_build: --out is inside the repository; a rendered page is never committed", file=sys.stderr)
        return 2
    out.mkdir(parents=True, exist_ok=True)
    sha, stamp = git("show", "-s", "--format=%H %cI", f"{a.ref}^{{commit}}").decode().split()
    when = datetime.datetime.fromisoformat(stamp).astimezone(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        tar = root / "ref.tar"
        git("archive", "-o", str(tar), sha, "governance", "scripts", "schemas", "references/project-standards.md")
        with tarfile.open(tar) as t:
            t.extractall(root, filter="data")
        # A subprocess, because `dbcore` below is the ref's own and this checkout's must not shadow it.
        subprocess.run([sys.executable, str(REPO / "scripts" / "dbcore.py"), "--db-at", sha,
                        str(root / "data" / "guidebook.db")], check=True)
        data = (a.db or root / "data" / "guidebook.db").resolve()
        os.environ["GUIDEBOOK_DB_PATH"] = str(data)      # db.next_run and db.worklist open the database themselves
        sys.path.insert(0, str(root / "scripts"))
        import db                                                                               # noqa: E402
        import dbcore                                                                           # noqa: E402
        conn = sqlite3.connect(f"{data.as_uri()}?mode=ro", uri=True)
        conn.row_factory = sqlite3.Row
        files = build(conn, root, db, dbcore, {"sha": sha, "date": when, "test": bool(a.db)})
        conn.close()
    write(out, files)
    for p in sorted(out.rglob("*.*"), key=lambda p: -p.stat().st_size)[:8]:
        print(f"{p.stat().st_size:>10,}  {p.relative_to(out)}")
    total = sum(p.stat().st_size for p in out.rglob("*.*"))
    print(f"{total:>10,}  in all, from {sha[:12]} of {when}")
    if total > LIMIT:
        print(f"coverage_dashboard_build: over the {LIMIT:,} bytes a published page may hold", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
