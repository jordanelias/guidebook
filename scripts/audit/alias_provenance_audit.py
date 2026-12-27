#!/usr/bin/env python3
"""
scripts/audit/alias_provenance_audit.py — provenance + verification surface for
the controlled vocabulary (terms / term_aliases).

Why this exists. `term_aliases` drives multilingual retrieval via
the (now deleted) query generator, but nothing recorded *where an alias came
from*. Provenance lived in a freeform `notes` string when it was recorded at
all, so a reader could not distinguish a term lifted from a national standards
glossary from one a model produced. On 2026-07-25, 789 non-English aliases
carried no marker of any kind.

That is a trust problem, not a formatting one: retrieval built on unverified
terminology can silently miss the literature it was meant to find, and nobody
downstream can tell which rows to distrust.

What it enforces. Every alias created on or after CUTOFF_SESSION_DATE must
carry a recognised provenance marker. Earlier rows are grandfathered and
reported as UNKNOWN — the same backfill-on-touch convention the attestation
system uses, so this lands as a forward commitment rather than a demand to
retro-document 881 legacy rows before anything else can move.

The verification markers come from references/native-alias-verification.md, so
there is a defined route out of MODEL-GENERATED rather than a permanent label:

    MODEL-GENERATED  -> VERIFIED-GLOSSARY  (national standards body glossary)
                     -> VERIFIED-NATIVE    (qualified native-speaker review)
                     -> VERIFIED-CROSS     (corroborated across published sources)

It also reports languages that lang_jur_map requires but for which no alias
exists at all — those cannot be searched, whatever the coverage tables say.

It also READS (does not fail) the forms each completed zero-result search fired
(search_execution_forms, T-026): the sixth statement calls a zero-result search on a word no
instrument uses "an empty search on an invented word", and a search that fired no attested
form is that shape. Recording the forms is opt-in (log-search --form-id), so a search that
omitted it is not detectable here and reads as "no form recorded".

Read-only. Exit 1 on an unmarked post-cutoff alias; exit 2 (NOT RUN, no EXAMINED line) when the zero-result
search read cannot run; exit 0 otherwise.
"""
import os
import sqlite3
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent.parent
DB_PATH = Path(os.environ.get("GUIDEBOOK_DB_PATH", REPO / "data" / "guidebook.db"))

# Sessions from this date forward must record provenance. Earlier cohorts
# (session_2026-05-09-terms, -terms-2, session_2026-05-10f-term-alias-expansion)
# predate the convention and are reported, not failed.
CUTOFF_SESSION_DATE = "2026-07-24"

VERIFIED_MARKERS = ("VERIFIED-GLOSSARY", "VERIFIED-NATIVE", "VERIFIED-CROSS")
# "source-attested", added 2026-10-09 (tooling T1): written by `db.py add-alias`, which
# takes the alias from an adjudicated observation whose quote is in the source's own saved
# text (catalogue-plan-v2 section 3.9). A distinct class, because a phrase one admitted
# source uses is neither a model's guess nor a glossary's verification -- and reporting it
# as either would overstate or understate it.
PROVENANCE_MARKERS = ("model-generated", "curated", "repo shorthand",
                      "source-attested") + VERIFIED_MARKERS


def classify(notes, observation_id=None, attestation="unrecorded"):
    """The typed `attestation` column (migration 130) is read first: instrument and
    other_source are SOURCE-ATTESTED, model_seed is MODEL-GENERATED, owner_supplied is
    OWNER-SUPPLIED. Only an `unrecorded` row falls back to the notes markers below, so the
    curated, repo-shorthand and VERIFIED-* classes survive until T-107 re-attests them.

    The fallback keeps the older rule: attestation is the pointer to an observation (migration
    125), not a substring of the notes; a row whose free text merely says "source-attested" is
    not attested."""
    if attestation in ("instrument", "other_source"):
        return "SOURCE-ATTESTED"
    if attestation == "model_seed":
        return "MODEL-GENERATED"
    if attestation == "owner_supplied":
        return "OWNER-SUPPLIED"
    n = notes or ""
    for m in VERIFIED_MARKERS:
        if m in n:
            return m
    if observation_id is not None:
        return "SOURCE-ATTESTED"
    if "model-generated" in n:
        return "MODEL-GENERATED"
    if "curated" in n:
        return "CURATED-EN"
    if "repo shorthand" in n:
        return "PROJECT-CODE"
    return "UNKNOWN"


def session_date(session):
    """Extract YYYY-MM-DD from a session slug like session_2026-07-25-foo."""
    parts = (session or "").split("_", 1)
    tail = parts[1] if len(parts) > 1 else ""
    return tail[:10]


def main():
    if not DB_PATH.exists():
        print(f"database not found: {DB_PATH}", file=sys.stderr)
        return 2
    con = sqlite3.connect(f"file:{DB_PATH}?mode=ro", uri=True)
    con.row_factory = sqlite3.Row

    rows = con.execute(
        "SELECT term_id, alias, language, notes, created_by_session, observation_id, attestation "
        "FROM term_aliases"
    ).fetchall()

    by_lang = {}
    offenders = []
    for r in rows:
        cls = classify(r["notes"], r["observation_id"], r["attestation"])
        d = by_lang.setdefault(r["language"], {})
        d[cls] = d.get(cls, 0) + 1
        if cls == "UNKNOWN" and session_date(r["created_by_session"]) >= CUTOFF_SESSION_DATE:
            offenders.append(r)

    print("=" * 74)
    print("alias_provenance_audit.py — controlled-vocabulary provenance")
    print("=" * 74)
    print(f"database: {DB_PATH}")
    print(f"aliases:  {len(rows)}")
    # Completed (not deferred) searches that found nothing, and the forms each recorded firing.
    try:
        zero = con.execute(
            "SELECT s.exec_id, s.language, COUNT(f.exec_id) AS forms, "
            "COALESCE(SUM(a.attestation IN ('instrument','other_source')), 0) AS attested "
            "FROM search_executions s "
            "LEFT JOIN search_execution_forms f ON f.exec_id = s.exec_id "
            "LEFT JOIN term_aliases a ON a.form_id = f.form_id "
            "WHERE s.results_found = 0 AND s.deferred_reason IS NULL "
            "GROUP BY s.exec_id ORDER BY s.exec_id").fetchall()
    except sqlite3.OperationalError as exc:
        # A query that cannot run read nothing: NOT RUN, never an empty subject (T-028 repair).
        print(f"NOT RUN: the zero-result searches and the forms each fired could not be read ({exc}); "
              f"nothing is reported as examined.")
        return 2
    print(f"zero-result searches: {len(zero)}")
    print(f"EXAMINED: {len(rows) + len(zero)}\n")

    hdr = (f"{'lang':<6}{'total':>7}{'verified':>10}{'attested':>10}{'model-gen':>11}"
           f"{'owner':>7}{'curated':>9}{'code':>6}{'UNKNOWN':>9}")
    print(hdr)
    print("-" * len(hdr))
    tot_unknown = tot_verified = 0
    for lang in sorted(by_lang):
        d = by_lang[lang]
        ver = sum(d.get(m, 0) for m in VERIFIED_MARKERS)
        tot = sum(d.values())
        unk = d.get("UNKNOWN", 0)
        tot_unknown += unk
        tot_verified += ver
        print(f"{lang:<6}{tot:>7}{ver:>10}{d.get('SOURCE-ATTESTED',0):>10}"
              f"{d.get('MODEL-GENERATED',0):>11}{d.get('OWNER-SUPPLIED',0):>7}"
              f"{d.get('CURATED-EN',0):>9}{d.get('PROJECT-CODE',0):>6}{unk:>9}")
    print("-" * len(hdr))
    print(f"{'all':<6}{len(rows):>7}{tot_verified:>10}"
          f"{sum(d.get('SOURCE-ATTESTED',0) for d in by_lang.values()):>10}"
          f"{sum(d.get('MODEL-GENERATED',0) for d in by_lang.values()):>11}"
          f"{sum(d.get('OWNER-SUPPLIED',0) for d in by_lang.values()):>7}"
          f"{sum(d.get('CURATED-EN',0) for d in by_lang.values()):>9}"
          f"{sum(d.get('PROJECT-CODE',0) for d in by_lang.values()):>6}{tot_unknown:>9}")

    # Languages required by lang_jur_map that have no vocabulary at all.
    try:
        missing = [r[0] for r in con.execute(
            "SELECT DISTINCT language FROM lang_jur_map WHERE lower(language) NOT IN "
            "(SELECT DISTINCT lower(language) FROM term_aliases) ORDER BY 1")]
    except sqlite3.OperationalError:
        missing = []
    if missing:
        print(f"\nREQUIRED BUT UNSEARCHABLE — no aliases at all: {', '.join(missing)}")
        print("  lang_jur_map requires these; a per-language query builder cannot emit a")
        print("  query without vocabulary, so their search coverage is structurally zero.")
        print("  Build from published glossaries (references/native-alias-verification.md).")

    print(f"\nZERO-RESULT SEARCHES AND THE FORMS THEY FIRED (read, not failed): {len(zero)} search(es)")
    print("  A zero-result search with no attested form is 'an empty search on an invented word'.")
    print("  Omitting --form-id is not detectable (the junction is opt-in): 'no form recorded'")
    print("  means none was named, not that none was fired.")
    for exec_id, lang, forms, attested in zero:
        print(f"  exec {exec_id} ({lang}): {forms} form(s) recorded, {attested} attested"
              + ("" if attested else "  <- no attested form"))

    if tot_verified == 0:
        print(f"\nNOTE: no alias has reached {'/'.join(VERIFIED_MARKERS)} yet.")
        print("  Non-English retrieval currently rests entirely on unreviewed terminology.")

    if tot_unknown:
        print(f"\n{tot_unknown} grandfathered alias(es) predate the provenance convention "
              f"(before {CUTOFF_SESSION_DATE}).")
        print("  Reported, not failed — record provenance on next touch.")

    # AN ALIAS RESTS ON THE LATEST ADJUDICATION OF ITS OBSERVATION (T-074): add-alias refuses at write when the
    # latest does not name the term, but a later adjudication can overturn it, and no verb withdraws an alias. The
    # row then stands under a judgment that rejects it; this is where that is seen.
    rejudged = [r for r in con.execute(
        "SELECT a.term_id, a.alias, a.language, a.observation_id, "
        "(SELECT t.term_id FROM term_adjudications t WHERE t.observation_id = a.observation_id "
        " ORDER BY t.adjudication_id DESC LIMIT 1) AS latest "
        "FROM term_aliases a WHERE a.observation_id IS NOT NULL").fetchall() if r["latest"] != r["term_id"]]
    print(f"aliases resting on an observation: {sum(1 for r in rows if r['observation_id'] is not None)}"
          f"; re-judged since: {len(rejudged)}")
    if rejudged:
        print(f"\nFAIL: {len(rejudged)} alias(es) whose observation's latest adjudication no longer names their term:")
        for r in rejudged[:20]:
            print(f"  {r['term_id']}  {r['language']}  {r['alias']}  observation {r['observation_id']} "
                  f"latest names {r['latest'] or 'no term'}")
        print("\n  Re-adjudicate the observation (db.py adjudicate-term) or retire the alias; no verb retires one yet.")

    if offenders:
        print(f"\nFAIL: {len(offenders)} alias(es) created on/after {CUTOFF_SESSION_DATE} "
              f"carry no provenance marker:")
        for r in offenders[:20]:
            print(f"  {r['term_id']}  {r['language']}  {r['alias']}  "
                  f"({r['created_by_session']})")
        if len(offenders) > 20:
            print(f"  ... and {len(offenders) - 20} more")
        print("\n  Record the form's attestation (db.py add-alias: an observation, a locator or --seed),")
        print(f"  or, for a row not yet re-attested, one of: {', '.join(PROVENANCE_MARKERS)} in term_aliases.notes.")
        return 1
    if rejudged:
        return 1

    print(f"\nRESULTS: all post-{CUTOFF_SESSION_DATE} aliases carry provenance")
    return 0


if __name__ == "__main__":
    import pathlib, sys
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
    import dbcore
    dbcore.unpack_db()
    sys.exit(main())
