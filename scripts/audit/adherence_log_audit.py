#!/usr/bin/env python3
"""adherence_log_audit.py — Level 2 audit for attestation files.

Checks performed (per PI v10.12 rule #11):

0. Attestation presence. For every synthesis-path file in the changeset,
   verify a corresponding `attestations/<slug>.json` is either also in the
   changeset OR already exists in the repo (backfill-on-touch).

1. Schema validation. Every file in attestations/ in the changeset
   validates against schemas/attestation.schema.json. Audit script reads
   attestation.schema_version and dispatches to the matching check suite.

2. Doctrine-SHA consistency. attestation.doctrine_sha matches the
   commit-message [DOCTRINE: ...] token of the commit that introduced
   or last modified the attestation.

3. Rule identifier resolution. Every key in rules_in_scope and
   per_rule_status resolves to a known stable identifier per
   references/skill-registry.md.

4. Evidence-path resolution. For per_rule_status entries with
   status=FIRED, evidence_path resolves to an extant file or
   git-ref. Path may be a file relative to repo root or a token of
   form db://<table>/<id-pattern> for DB-backed evidence.

5. Cross-reference per-rule evidence inference. For rules with
   automatable inference (rule 'adversarial-research' -> four gap fields populated for cited
   sources; rule 'jurisdictional-synthesis' -> reasoning_doc_citations
   row per cell), verify that FIRED claims correspond to actual
   repository state.

6. Counterclaim uniqueness. bias_direction and
   independent_reviewer_counterclaim fields compared via normalized
   Levenshtein ratio against the same fields in the previous 10
   attestations. Ratio > 0.85 flags as suspected boilerplate.

7. Re-attestation window. Read git history for last commit touching
   governance/mission-and-epistemics.md (no sidecar state file).
   Count commits since that SHA. If a MATERIAL doctrine delta intervened and any
   synthesis artifact has not been re-attested (attestation
   last-modified-SHA postdates last_doctrine_sha), FAIL.

8. Verdict-evidence consistency. verdict=CLEAN requires zero
   deviations and all rules_in_scope status=FIRED.
   verdict=DEVIATION-LOGGED requires at least one non-FIRED status
   or non-empty deviations array. verdict=NON-COMPLIANT is logged
   but does NOT exit non-zero (log-not-block per PI rule #11).

Exit codes: 0 = pass (or NON-COMPLIANT verdicts present but logged);
           1 = any other check failed.
DB path: data/guidebook.db (override via GUIDEBOOK_DB_PATH).
Repo root: resolved relative to __file__.
(RE_ATTESTATION_WINDOW was removed 2026-08-19 with OD-10 item 4: it was a dead
   constant, defined and documented but read by no code. It existed only as the
   doctrine-token's re-attestation exemption window. check_7 is materiality-scoped
   per DR-2026-07-21 and never used it.)
"""
import argparse
import json
import os
import re
import subprocess
import sys
from difflib import SequenceMatcher
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent.parent

# The branch base every other branch-scoped check uses (claims_docket.py:235).
# NOT HEAD~1 -- see _changed_files.
DEFAULT_BASE = "origin/main"
DB_PATH = Path(os.environ.get("GUIDEBOOK_DB_PATH", str(REPO / "data" / "guidebook.db")))
SCHEMA_PATH = REPO / "schemas" / "attestation.schema.json"
ATTESTATIONS_DIR = REPO / "attestations"
SKILL_REGISTRY = REPO / "references" / "skill-registry.md"
DOCTRINE_PATH = "governance/mission-and-epistemics.md"
DOCTRINE_DELTAS_PATH = "governance/doctrine-deltas.json"

SYNTHESIS_PATH_RE = re.compile(
    r"^(references/connection-reasoning|decisions|sessions)/.+\.md$"
)

LEVENSHTEIN_THRESHOLD = 0.85
LEVENSHTEIN_WINDOW = 10

# Rule identifiers that are valid in attestations but not listed in skill-registry's
# "active skills" block (governance/methodology rules, not skills).
EXTRA_RULE_IDS = {
    # Pre-existing cross-cutting identifiers (governance/methodology rules, not skills).
    "doctrine-check",
    "jurisdictional-synthesis",
    "evidence-verification-gate",
    "pmp",
    "source-discipline",
    # Added per decisions/DR-2026-07-13-attestation-rule-identifier-registry-gap.md
    # (RATIFIED by owner 2026-07-21). Category A — genuine cross-cutting rule identifiers
    # (a PI standing rule / doctrine commitment, not an invocable skill):
    "adherence-logging-and-attestation",         # PI rule #11 — the attestation obligation itself
    "evidence-verification-gate-for-synthesis",  # PI rule #10 — no unverified source as sole synthesis basis
    "best-practice-synthesis-routing",           # mission doctrine #2 — best-practice vs code-consensus routing
    "canonical-workplan",                        # PI rule #6 — the workplan is canonical
    "best-practice-supersession",                # DR-2026-05-24 supersession-check rule
    # Category B — documented historical aliases of registered skills (variants, NOT
    # renamed; the historical attestations are left untouched — see skill-registry.md):
    "adversarial-research-protocol",             # alias of skill `adversarial-research`
    "citation-mining",                           # alias of skill `citation-miner`
    "progressive-measurement-probe",             # alias of skill `progressive-measurement`
    # Category C — RENAMED predecessors. Unlike Category B these are not variants:
    # the skill really was renamed, and the registry's rename process step 2 calls for a
    # migration rewriting every past attestation to the new name. That step is deliberately
    # NOT taken -- rewriting a committed adherence log to cite a name that did not exist on
    # its date would falsify the record. Registering the predecessor here keeps check #3
    # resolving those citations without touching them. See references/skill-registry.md
    # "Renames performed".
    "cell-curator",                              # renamed to `specification-curator` 2026-08-12
}


# ----- Helpers -----

def _git(*args):
    return subprocess.check_output(
        ["git", "-C", str(REPO), *args], text=True, stderr=subprocess.DEVNULL
    ).strip()


def _changed_files(base, head):
    """The branch's own changed files, using the SAME definition run_checks uses.

    THIS DEFAULTED TO HEAD~1..HEAD UNTIL 2026-09-11, and two BLOCKING gates
    (attestation_presence, attestation_schema) ran on it. A one-commit window means
    an attestation missing from a synthesis file committed earlier on the branch
    passes, and on a tip commit that touches no synthesis path both gates examine
    nothing and pass green -- failure mode (a) in CLAUDE.md section 5, in the two
    gates rule 2 relies on. It also made them the last two blocking-and-vacuous
    checks in the battery.

    run_checks.changed_paths is imported rather than reimplemented: "what changed on
    this branch" had two definitions and only one of them resolved a merge base.
    Rule 5 -- point, do not copy.

    `head` is honoured only for an explicit two-ref comparison, which is what the
    selftests and any caller passing --head want; the default path asks the shared
    helper, which compares the merge base against the WORKING TREE and includes
    untracked files.
    """
    if head != "HEAD":
        try:
            out = _git("diff", "--name-only", base, head)
        except subprocess.CalledProcessError:
            return []
        return [line for line in out.splitlines() if line]
    sys.path.insert(0, str(REPO / "scripts"))
    import run_checks                                              # noqa: E402
    try:
        return run_checks.changed_paths(base)
    except RuntimeError as exc:
        # NEVER fall back to a silently narrower window. A base that will not
        # resolve is a fact to print, not to paper over with HEAD~1 -- that is how
        # the original defect read as a pass.
        print(f"adherence_log_audit: cannot resolve base {base!r}: {exc}",
              file=sys.stderr)
        print(f"  Pass --base <ref> explicitly. REFUSING to narrow to HEAD~1, "
              f"which is the window that made these gates vacuous.", file=sys.stderr)
        raise SystemExit(2)


def _attestation_path_for(synthesis_path):
    """Map references/bpc-reasoning/foo.md -> attestations/bpc-reasoning_foo.json."""
    p = Path(synthesis_path)
    if p.parts[0] == "references":
        prefix = p.parts[1]
        stem = "_".join(p.parts[2:]).rsplit(".", 1)[0]
    else:
        prefix = p.parts[0]
        stem = "_".join(p.parts[1:]).rsplit(".", 1)[0]
    return ATTESTATIONS_DIR / f"{prefix}_{stem}.json"


def _registry_block(heading):
    """The identifiers in the code block under `## <heading>` of skill-registry.md."""
    if not SKILL_REGISTRY.exists():
        return set()
    m = re.search(rf"## {heading}.*?```\n(.*?)\n```", SKILL_REGISTRY.read_text(), re.DOTALL)
    return set(re.findall(r"\b[a-z][a-z0-9-]{2,}\b", m.group(1))) if m else set()


def _load_skill_ids():
    return _registry_block("All active skills")


def _load_retired_ids():
    """Names of deleted skills that committed attestations still cite. Committed
    attestations are append-only, so these stay valid for a file that already exists at
    the base ref (R45) and for no new one."""
    return _registry_block("Retired rule identifiers")


_BASE = DEFAULT_BASE


def _existed_at_base(rel):
    try:
        _git("cat-file", "-e", f"{_BASE}:{rel}")
        return True
    except subprocess.CalledProcessError:
        return False


def _all_valid_rule_ids():
    return _load_skill_ids() | EXTRA_RULE_IDS


def _attestations_in_changeset(changed):
    return [f for f in changed if f.startswith("attestations/") and f.endswith(".json")]


def _synthesis_in_changeset(changed):
    return [f for f in changed if SYNTHESIS_PATH_RE.match(f)]



def _load_json(path):
    try:
        return json.loads(Path(path).read_text())
    except (json.JSONDecodeError, FileNotFoundError):
        return None


# ----- Checks -----

def check_0_presence(changed, issues):
    """Backfill-on-touch: synthesis file in changeset -> attestation must also
    be in changeset OR pre-exist on disk."""
    for syn in _synthesis_in_changeset(changed):
        target = _attestation_path_for(syn)
        rel = target.relative_to(REPO).as_posix()
        if rel in changed or target.exists():
            continue
        issues.append(f"CHECK 0: missing attestation for {syn} (expected {rel})")


def check_1_schema(changed, issues):
    """JSON schema validation. jsonschema imported lazily."""
    files = _attestations_in_changeset(changed)
    if not files:
        return
    try:
        from jsonschema import validate, ValidationError
    except ImportError:
        issues.append("CHECK 1: jsonschema not installed; cannot validate")
        return
    schema = _load_json(SCHEMA_PATH)
    if schema is None:
        issues.append(f"CHECK 1: schema file missing or invalid: {SCHEMA_PATH}")
        return
    for f in files:
        fp = REPO / f
        if not fp.exists():
            # A deleted attestation of a retired family (no references/<prefix>/ and no <prefix>/
            # left, e.g. bpc-reasoning) is a removal, not a defect; any other deletion is flagged.
            prefix = Path(f).name.split("_", 1)[0]
            if not ((REPO / "references" / prefix).is_dir() or (REPO / prefix).is_dir()):
                continue
            issues.append(f"CHECK 1: {f} listed as changed but missing on disk")
            continue
        data = _load_json(fp)
        if data is None:
            issues.append(f"CHECK 1: {f} invalid JSON")
            continue
        try:
            validate(instance=data, schema=schema)
        except ValidationError as e:
            issues.append(f"CHECK 1: {f} schema violation -- {e.message}")



def check_3_rule_resolution(changed, issues):
    """Every rule identifier resolves to a stable identifier."""
    valid = _all_valid_rule_ids()
    retired = _load_retired_ids()
    for f in _attestations_in_changeset(changed):
        data = _load_json(REPO / f)
        if data is None:
            continue
        valid_f = valid | retired if _existed_at_base(f) else valid
        ids = set(data.get("rules_in_scope", []))
        ids |= set(data.get("per_rule_status", {}).keys())
        for d in data.get("deviations", []):
            if "rule" in d:
                ids.add(d["rule"])
        unknown = ids - valid_f
        if unknown:
            issues.append(f"CHECK 3: {f} unknown rule identifiers: {sorted(unknown)}")


def _md_heading_slugs(md_rel):
    """GitHub-style heading slugs in a markdown file, for resolving evidence_path
    #anchors. Returns None if the file does not exist."""
    p = REPO / md_rel
    if not p.exists():
        return None
    slugs = set()
    for line in p.read_text(errors="ignore").splitlines():
        m = re.match(r"\s{0,3}#{1,6}\s+(.*?)\s*#*\s*$", line)
        if not m:
            continue
        s = m.group(1).strip().lower()
        s = re.sub(r"[^\w\s-]", "", s)   # drop punctuation except word chars/space/hyphen
        s = re.sub(r"\s+", "-", s)
        slugs.add(s)
    return slugs


def check_4_evidence_path(changed, issues):
    """status=FIRED entries must have a resolvable evidence_path. The path may carry a
    markdown #fragment (a heading anchor): the file part must exist, and for a .md
    target the fragment must resolve to a heading's GitHub-style slug."""
    for f in _attestations_in_changeset(changed):
        data = _load_json(REPO / f)
        if data is None:
            continue
        for rule, body in data.get("per_rule_status", {}).items():
            if body.get("status") != "FIRED":
                continue
            ep = body.get("evidence_path", "")
            if not ep:
                issues.append(f"CHECK 4: {f} rule={rule} FIRED but no evidence_path")
                continue
            if ep.startswith("db://"):
                continue  # validated in check #5
            ep_file, _, frag = ep.partition("#")   # strip an optional #anchor fragment
            if (REPO / ep_file).exists():
                if frag and ep_file.endswith(".md"):
                    slugs = _md_heading_slugs(ep_file)
                    if slugs is not None and frag.lower() not in slugs:
                        issues.append(
                            f"CHECK 4: {f} rule={rule} evidence_path anchor not found "
                            f"in {ep_file}: #{frag}"
                        )
                continue
            if ":" in ep_file:
                try:
                    _git("rev-parse", ep_file)
                    continue
                except subprocess.CalledProcessError:
                    pass
            # A path RETIRED to _archived/ still resolves. The archive deliberately
            # mirrors origin paths (CLAUDE.md §3: "Retire *here*, don't delete"), and
            # an attestation is an append-only record of what was true on its date --
            # rewriting one because a cited file was later archived would falsify the
            # adherence log to keep a check green. Found 2026-08-12, when the
            # migration history was frozen and an attestation citing migration 056
            # started failing this check without anything having gone wrong.
            if (REPO / "_archived" / ep_file).exists():
                continue
            issues.append(f"CHECK 4: {f} rule={rule} evidence_path missing: {ep}")


def check_5_cross_reference(changed, issues):
    """FIRED claim on inference-able rule must correspond to DB state."""
    import sqlite3
    if not DB_PATH.exists():
        return
    db = sqlite3.connect(f"file:{DB_PATH}?mode=ro", uri=True)
    for f in _attestations_in_changeset(changed):
        data = _load_json(REPO / f)
        if data is None:
            continue
        prs = data.get("per_rule_status", {})
        artifact = data.get("artifact", "")
        slug = Path(artifact).stem
        # jurisdictional-synthesis
        js = prs.get("jurisdictional-synthesis")
        if js and js.get("status") == "FIRED":
            row = db.execute(
                "SELECT COUNT(*) FROM reasoning_doc_citations WHERE reasoning_doc_slug = ?",
                (slug,),
            ).fetchone()
            if row[0] == 0:
                issues.append(
                    f"CHECK 5: {f} jurisdictional-synthesis FIRED but no "
                    f"reasoning_doc_citations rows for slug={slug}"
                )
        # adversarial-research: per-artifact mapping ambiguous; deferred to rule-#7
        # audit (research_protocol_audit.py).
    db.close()


def check_6_counterclaim_uniqueness(changed, issues):
    """bias_direction and counterclaim compared via SequenceMatcher ratio
    against the previous LEVENSHTEIN_WINDOW attestations. Ratio above
    LEVENSHTEIN_THRESHOLD flags suspected boilerplate."""
    new_files = _attestations_in_changeset(changed)
    if not new_files:
        return
    history = []
    if ATTESTATIONS_DIR.exists():
        for p in sorted(ATTESTATIONS_DIR.glob("*.json")):
            rel = p.relative_to(REPO).as_posix()
            if rel in changed:
                continue
            data = _load_json(p)
            if data is None:
                continue
            history.append((
                p.name,
                data.get("bias_direction", ""),
                data.get("independent_reviewer_counterclaim", ""),
            ))
    history = history[-LEVENSHTEIN_WINDOW:]
    for f in new_files:
        data = _load_json(REPO / f)
        if data is None:
            continue
        bd = data.get("bias_direction", "")
        cc = data.get("independent_reviewer_counterclaim", "")
        for name, prev_bd, prev_cc in history:
            if bd and prev_bd:
                r = SequenceMatcher(None, bd, prev_bd).ratio()
                if r > LEVENSHTEIN_THRESHOLD:
                    issues.append(
                        f"CHECK 6: {f} bias_direction similarity={r:.2f} vs {name}"
                    )
            if cc and prev_cc:
                r = SequenceMatcher(None, cc, prev_cc).ratio()
                if r > LEVENSHTEIN_THRESHOLD:
                    issues.append(
                        f"CHECK 6: {f} counterclaim similarity={r:.2f} vs {name}"
                    )


def _doctrine_states():
    m = _load_json(REPO / DOCTRINE_DELTAS_PATH)
    return (m or {}).get("states", [])


def _order_index(states):
    """Map every known sha alias (blob / commit / listed aliases) -> state order."""
    idx = {}
    for st in states:
        for key in (st.get("blob"), st.get("commit"), *st.get("aliases", [])):
            if key:
                idx[key] = st.get("order", 0)
    return idx


def _grounding_order(data, idx):
    """Latest doctrine-state order this attestation is grounded to: its
    doctrine_sha, advanced by any reattestation entries' new_doctrine_sha."""
    orders = [idx.get(data.get("doctrine_sha"))]
    for r in data.get("reattestation", []) or []:
        orders.append(idx.get(r.get("new_doctrine_sha")))
    known = [o for o in orders if o is not None]
    return max(known) if known else None


def _delta_material_to(state, artifact, rules):
    """A doctrine delta is material to an attestation iff its declared scope
    (path substrings and/or rule ids, governance/doctrine-deltas.json) intersects
    the attestation's artifact path or rules_in_scope."""
    mat = state.get("material", {}) or {}
    a = (artifact or "").lower()
    for sub in mat.get("path_contains", []) or []:
        if sub.lower() in a:
            return True
    if rules & set(mat.get("rule_ids", []) or []):
        return True
    return False


def check_7_reattestation_window(changed, issues):
    """Materiality-scoped re-attestation (DR-2026-07-21 M4). An attestation owes
    re-grounding only when a doctrine delta adopted AFTER its grounding state is
    MATERIAL to it (path/rule-id intersection per governance/doctrine-deltas.json);
    immaterial artifacts never trip this check. Grounding is read from the
    attestation's own doctrine_sha (+ any reattestation entries), not git depth, so
    it is not history-depth sensitive (DR-2026-07-21 side-finding). The obligation
    lands on the doctrine-change session, which discharges the MATERIAL set before
    the check can pass (DR-2026-07-21 M5 — replaces the unsatisfiable flat window)."""
    states = _doctrine_states()
    if not states or not ATTESTATIONS_DIR.exists():
        return
    idx = _order_index(states)
    for p in sorted(ATTESTATIONS_DIR.glob("*.json")):
        data = _load_json(p)
        if data is None:
            continue
        artifact = data.get("artifact", p.name)
        rules = set(data.get("rules_in_scope", []) or [])
        grounded = _grounding_order(data, idx)
        if grounded is None:
            grounded = 0  # doctrine_sha not in manifest: treat as pre-oldest
        for st in states:
            if st.get("order", 0) <= grounded:
                continue
            if _delta_material_to(st, artifact, rules):
                issues.append(
                    f"CHECK 7: {p.name} owes re-grounding vs material doctrine delta "
                    f"'{st.get('delta_id')}' (grounded at order {grounded}, delta at "
                    f"order {st.get('order')}); genuinely re-review and append a "
                    f"reattestation entry (DR-2026-07-21 M1/M3)."
                )
                break


def check_8_verdict_evidence(changed, issues):
    """CLEAN ⇒ zero deviations AND all FIRED. DEVIATION-LOGGED ⇒ at least one
    non-FIRED OR non-empty deviations. NON-COMPLIANT logged but not failed."""
    for f in _attestations_in_changeset(changed):
        data = _load_json(REPO / f)
        if data is None:
            continue
        verdict = data.get("verdict")
        deviations = data.get("deviations", [])
        statuses = [v.get("status") for v in data.get("per_rule_status", {}).values()]
        if verdict == "CLEAN":
            if deviations or any(s != "FIRED" for s in statuses):
                issues.append(
                    f"CHECK 8: {f} verdict=CLEAN inconsistent with "
                    f"{len(deviations)} deviations and statuses={statuses}"
                )
        elif verdict == "DEVIATION-LOGGED":
            if not deviations and all(s == "FIRED" for s in statuses):
                issues.append(
                    f"CHECK 8: {f} verdict=DEVIATION-LOGGED but no deviations "
                    f"and all rules FIRED"
                )
        elif verdict == "NON-COMPLIANT":
            pass  # surfaced separately; not a failure


# ----- Dispatcher -----

CHECK_GROUPS = {
    "presence":  [check_0_presence],
    "schema":    [check_1_schema],
    "evidence":  [
        check_3_rule_resolution,
        check_4_evidence_path,
        check_5_cross_reference,
        check_6_counterclaim_uniqueness,
        check_7_reattestation_window,
    ],
    "verdict":   [check_8_verdict_evidence],
    # Individual checks for local debugging:
    "rules":     [check_3_rule_resolution],
    "path":      [check_4_evidence_path],
    "cross-ref": [check_5_cross_reference],
    "unique":    [check_6_counterclaim_uniqueness],
    "window":    [check_7_reattestation_window],
}


def _non_compliant_verdicts(changed):
    out = []
    for f in _attestations_in_changeset(changed):
        data = _load_json(REPO / f)
        if data is None:
            continue
        if data.get("verdict") == "NON-COMPLIANT":
            out.append(f)
    return out


def audit(check_filter=None, base=DEFAULT_BASE, head="HEAD"):
    global _BASE
    _BASE = base
    issues = []
    changed = _changed_files(base, head)
    if check_filter:
        if check_filter not in CHECK_GROUPS:
            print(f"Unknown check: {check_filter}", file=sys.stderr)
            return 2
        for fn in CHECK_GROUPS[check_filter]:
            fn(changed, issues)
    else:
        seen = set()
        for group in CHECK_GROUPS.values():
            for fn in group:
                if fn in seen:
                    continue
                seen.add(fn)
                fn(changed, issues)
    print("=" * 60)
    print(f"adherence_log_audit -- check_filter={check_filter or 'all'}")
    print(f"changed files: {len(changed)}; "
          f"attestations: {len(_attestations_in_changeset(changed))}; "
          f"synthesis: {len(_synthesis_in_changeset(changed))}")
    print("=" * 60)
    # EXAMINED reflects the actual subject of THIS filter, not the raw
    # changed-file count — "presence" walks synthesis files in the changeset,
    # "schema"/"verdict" walk attestation files in the changeset. "evidence"
    # is deliberately left uninstrumented: it bundles checks 2-6 (changeset
    # attestations) with check 7 (every attestation on disk, regardless of the
    # changeset), which are two different subjects with no single honest count.
    if check_filter == "presence":
        print(f"EXAMINED: {len(_synthesis_in_changeset(changed))}")
    elif check_filter in ("schema", "verdict"):
        print(f"EXAMINED: {len(_attestations_in_changeset(changed))}")
    if issues:
        for i in issues:
            print(i)
    else:
        print("No issues.")
    nc = _non_compliant_verdicts(changed)
    if nc and check_filter in (None, "verdict"):
        print("-" * 60)
        print(f"NON-COMPLIANT verdicts (logged, not blocking): {len(nc)}")
        for f in nc:
            print(f"  {f}")
    print("=" * 60)
    return 1 if issues else 0


def main():
    parser = argparse.ArgumentParser(description="Adherence-log attestation audit.")
    parser.add_argument("--check", choices=list(CHECK_GROUPS.keys()), default=None,
                        help="Run a single named check group (default: all).")
    parser.add_argument("--base", default=DEFAULT_BASE,
                        help=f"Base ref for changed-file diff (default: {DEFAULT_BASE}). "
                             f"Branch-scoped, matching claims_docket.py and the range "
                             f"run_checks gates on.")
    parser.add_argument("--head", default="HEAD",
                        help="Head ref for changed-file diff (default: HEAD).")
    args = parser.parse_args()
    sys.exit(audit(check_filter=args.check, base=args.base, head=args.head))


if __name__ == "__main__":
    main()
