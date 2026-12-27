#!/usr/bin/env python3
"""
scripts/run_checks.py — the single entry point for every ecosystem check.

Reads governance/check-registry.yaml, works out which checks the current change
actually warrants, runs them, and reports. CI and scripts/preflight.sh both call
this, so there is one list of checks in the repo rather than four hand-kept ones
that drift apart.

WHAT "GATING" MEANS HERE
------------------------
Each check declares the WORK KINDS it is relevant to (data / schema / synthesis /
governance / render / tooling, or `always`). This script classifies a diff into
kinds and runs the intersection. A docs-only change runs the always-on checks; a
data change runs the DB, schema and freshness batteries; a synthesis change runs
the judgment and attestation batteries.

Checks:
  C1  registry parses and every check id is unique
  C2  every referenced battery is declared
  C3  every check's executable exists on disk (catches a rename that skipped its
      caller sweep — architecture v2.3 <migration_and_growth>)
  C4  path classification maps representative paths to the expected kinds
  C5  selection honours kinds, batteries and `always`
  (These cases are the --selftest. A gate nobody has watched fire is not a gate.)

Usage:
    python3 scripts/run_checks.py --changed-from origin/main   # gate a branch
    python3 scripts/run_checks.py --all                        # everything
    python3 scripts/run_checks.py --kinds data,schema          # explicit kinds
    python3 scripts/run_checks.py --battery schema --kinds data
    python3 scripts/run_checks.py --list                       # registry table
    python3 scripts/run_checks.py --explain --changed-from HEAD~1
    python3 scripts/run_checks.py --selftest

THE BASE. A registered cmd may name `@BASE@`; it becomes the ref given to --changed-from (or to
--base, which sets it alone for --all and --kinds runs), else origin/main. That is how a
changeset-scoped check (research_tooling_separation, the attestation checks) diffs the base the
gate was given rather than a literal in the registry.

The summary names, apart from the verdict, what a green run does not show: SKIPPED (did not run),
NOTHING-IN-SCOPE (ran, examined nothing) and NO-EXAMINED (ran, printed no count the runner can read).

Exit codes:
    0  no blocking check failed
    1  at least one blocking check failed
    2  the runner itself could not run (bad registry, bad arguments, an unknown --battery or --level,
       or a selection that matched no check: nothing ran, so nothing passed)

Honours GUIDEBOOK_DB_PATH (default data/guidebook.db), per the repo-wide contract
enforced by scripts/audit/db_path_env_audit.py.
"""

import argparse
import os
import re
import sqlite3
import subprocess
import sys
import tempfile
import time

try:
    import yaml
except ImportError:
    print("run_checks: PyYAML is required (install it on its own; see `batteries:` in governance/check-registry.yaml)", file=sys.stderr)
    sys.exit(2)

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO_ROOT, "scripts"))
import dbcore                                                      # noqa: E402
REGISTRY = os.path.join(REPO_ROOT, "governance", "check-registry.yaml")
# Two pointers, because one name was being asked to mean two different objects.
#
# `LATEST` answered "where did work leave off" (continuity) AND "which session's
# research should the mining gate check". Those diverge: on 2026-08-06 LATEST named
# a June continuity session while the most recent session that actually mined
# citations was 2026-07-26. The blocking `citation_mining_session` gate therefore
# scoped itself to a session that touched no sources and reported
# `Outstanding: 0` at 4.7% coverage — passing by having nothing in scope.
# CLAUDE.md §2(a) calls both states meaningless, and it is right: left stale the
# gate validates a closed set, advanced to the newest session it reports zero by
# having nothing to check. (Pointer corrected 2026-08-22: was CLAUDE.md §10,
# a section the 2026-08-19 rewrite removed.)
#
# A check declares which pointer it means via `session_pointer:` in the registry;
# the default is LATEST.
SESSION_POINTERS = {
    "LATEST":          os.path.join(REPO_ROOT, "sessions", "LATEST"),
    "LATEST-RESEARCH": os.path.join(REPO_ROOT, "sessions", "LATEST-RESEARCH"),
    # scratchpad/CURRENT moves at OPEN, not at CLOSE, so it names the session running
    # NOW rather than the previous one (CLAUDE.md section 7). Added 2026-09-27 for
    # adversarial_pass_recorded (RC4) — registering `session_pointer: CURRENT` without
    # this entry would silently SKIP the check, because read_pointer() catches KeyError.
    "CURRENT":         os.path.join(REPO_ROOT, "scratchpad", "CURRENT"),
}
DEFAULT_SESSION_POINTER = "LATEST"

LEVELS = ("blocking", "advisory", "informational")

# What `@BASE@` becomes in a registered cmd when the run was given no base. It is the default
# every changeset-scoped script already carries, so a run without --changed-from/--base (CI's
# battery jobs) behaves as it always did.
DEFAULT_BASE = "origin/main"


# ---------------------------------------------------------------- registry ---

def load_registry(path=REGISTRY):
    with open(path, encoding="utf-8") as fh:
        reg = yaml.safe_load(fh)
    for key in ("kinds", "batteries", "checks"):
        if key not in reg:
            raise ValueError(f"check-registry.yaml missing top-level key: {key}")
    return reg


def glob_to_re(pattern):
    """Translate a registry path glob to a regex.

    `**` crosses directory separators; `*` and `?` do not. fnmatch is not usable
    here because its `*` also crosses separators, which would make `t/*.html`
    match `t/nested/x.html`.
    """
    out, i = [], 0
    while i < len(pattern):
        ch = pattern[i]
        if pattern.startswith("**", i):
            out.append(".*")
            i += 2
        elif ch == "*":
            out.append("[^/]*")
            i += 1
        elif ch == "?":
            out.append("[^/]")
            i += 1
        else:
            out.append(re.escape(ch))
            i += 1
    return re.compile("^" + "".join(out) + "$")


def classify(paths, reg):
    """Map changed paths to work kinds. First matching kind wins per path."""
    compiled = [
        (name, [glob_to_re(p) for p in spec.get("paths", [])])
        for name, spec in reg["kinds"].items()
    ]
    kinds, attribution = set(), {}
    for path in paths:
        path = path.strip()
        # Strip a leading "./" PREFIX only. `lstrip("./")` strips those two
        # characters in any order, which silently turns ".github/workflows/ci.yml"
        # into "github/workflows/ci.yml" and misclassifies every workflow edit.
        if path.startswith("./"):
            path = path[2:]
        if not path:
            continue
        for name, regexes in compiled:
            if any(rx.match(path) for rx in regexes):
                kinds.add(name)
                attribution.setdefault(name, []).append(path)
                break
        else:
            attribution.setdefault("(unclassified)", []).append(path)
    return kinds, attribution


def changed_paths(base):
    """Files changed between `base` and the working tree."""
    merge_base = base
    probe = subprocess.run(
        ["git", "merge-base", base, "HEAD"],
        cwd=REPO_ROOT, capture_output=True, text=True,
    )
    if probe.returncode == 0 and probe.stdout.strip():
        merge_base = probe.stdout.strip()
    result = subprocess.run(
        ["git", "diff", "--name-only", merge_base],
        cwd=REPO_ROOT, capture_output=True, text=True,
    )
    if result.returncode != 0:
        raise RuntimeError(f"git diff against {base!r} failed: {result.stderr.strip()}")
    untracked = subprocess.run(
        ["git", "ls-files", "--others", "--exclude-standard"],
        cwd=REPO_ROOT, capture_output=True, text=True,
    ).stdout
    return [p for p in (result.stdout + untracked).splitlines() if p.strip()]


def latest_writing_session(db=None):
    """The session of the newest data migration the database records, or ''. Stands in for
    scratchpad/CURRENT where that file does not exist: it is untracked, so CI never had it and
    both checks that name it were skipped on every pull request.

    DERIVED from the migration's id, `data_<timestamp>_<slug>` (owner, 2026-12-05: the session a
    gate examines comes from the changeset's data migrations). Not from `applied_by_session`,
    which is empty on most rows. The newest migration is a research pull request's own unless
    main was merged into it afterwards; a pull request that writes none re-examines the last
    session that did."""
    db = db or os.environ.get("GUIDEBOOK_DB_PATH") or "data/guidebook.db"
    try:
        con = sqlite3.connect(f"file:{os.path.join(REPO_ROOT, db)}?mode=ro", uri=True)
        try:
            ids = con.execute("SELECT migration_id FROM data_migrations WHERE migration_id GLOB 'data_[0-9]*' "
                              "ORDER BY migration_id DESC LIMIT 1").fetchone()
        finally:
            con.close()
    except sqlite3.Error:
        return ""
    named = re.fullmatch(r"data_\d{14}_(.+)", ids[0]) if ids else None
    return f"session_{named.group(1)}" if named else ""


def read_pointer(name=DEFAULT_SESSION_POINTER):
    """Session named by one of the pointers, or '' when it is absent. CURRENT, absent, is derived."""
    try:
        with open(SESSION_POINTERS[name], encoding="utf-8") as fh:
            return fh.read().strip()
    except KeyError:
        return ""
    except OSError:
        return latest_writing_session() if name == "CURRENT" else ""


def select(reg, kinds, batteries=None, levels=None, run_all=False):
    """Choose checks. Returns [(check, selected: bool, why: str)]."""
    chosen = []
    for check in reg["checks"]:
        ck = set(check.get("kinds", []))
        if run_all:
            ok, why = True, "--all"
        elif "always" in ck:
            ok, why = True, "always"
        elif ck & kinds:
            ok, why = True, "kind:" + ",".join(sorted(ck & kinds))
        else:
            ok, why = False, "no matching kind (declares " + ",".join(sorted(ck)) + ")"
        if ok and batteries and check.get("battery") not in batteries:
            ok, why = False, f"battery {check.get('battery')!r} not requested"
        if ok and levels and check.get("level", "blocking") not in levels:
            ok, why = False, f"level {check.get('level')!r} not requested"
        chosen.append((check, ok, why))
    return chosen


# ------------------------------------------------------------------- runner ---

def expand(cmd, session, base=DEFAULT_BASE):
    """Fill the two run-time facts a registered cmd may name: `@SESSION@` (the continuity
    pointer) and `@BASE@` (the ref the gate was given). The base is a fact of THIS run, so it is
    never written into the registry as a literal."""
    return [part.replace("@SESSION@", session).replace("@BASE@", base) for part in cmd]


def run_check(check, session, env, base=DEFAULT_BASE):
    """Run one check. Returns (status, seconds, output) with status in
    PASS / FAIL / SKIP / ERROR.

    `session` is the continuity pointer. A check that means a different one
    declares `session_pointer:` in the registry and gets that instead — see the
    SESSION_POINTERS comment for why one name could not serve both.
    """
    pointer = check.get("session_pointer", DEFAULT_SESSION_POINTER)
    subject = session if pointer == DEFAULT_SESSION_POINTER else read_pointer(pointer)
    cmd = expand(check["cmd"], subject, base)
    if check.get("requires_session") and not subject:
        # A BLOCKING check with no subject FAILS. It used to SKIP, and SKIP is
        # excluded from the verdict even at blocking level — so deleting one
        # 60-byte pointer file silently switched off a blocking gate, and the run
        # still reported green. That is the disarming-by-omission this repo has
        # now produced five times, and it was living inside the dispatcher that
        # every other check depends on.
        #
        # Advisory checks still SKIP: an advisory result changes no verdict, so
        # failing one only adds noise. The severity of a missing subject is the
        # severity of the check that wanted it.
        if check.get("level", "blocking") == "blocking":
            return "FAIL", 0.0, (
                f"no sessions/{pointer} pointer, and this check is BLOCKING. "
                f"Its subject is missing, so it cannot report on anything — "
                f"which is a failure, not a pass. Restore the pointer or point "
                f"it at a session that exists.")
        return "SKIP", 0.0, (f"no sessions/{pointer} pointer — session-scoped check "
                             f"skipped")
    exe = cmd[1] if cmd[0] in ("python3", "python", "node") else cmd[0]
    if not os.path.exists(os.path.join(REPO_ROOT, exe)):
        return "ERROR", 0.0, f"executable not found: {exe}"

    started = time.time()
    try:
        proc = subprocess.run(
            cmd, cwd=REPO_ROOT, capture_output=True, text=True, env=env, timeout=900
        )
    except subprocess.TimeoutExpired:
        return "ERROR", time.time() - started, "timed out after 900s"
    except FileNotFoundError as exc:
        return "ERROR", time.time() - started, f"could not launch: {exc}"

    elapsed = time.time() - started
    output = (proc.stdout + proc.stderr).strip()
    if proc.returncode == 0:
        vacuity = vacuity_failure(check, output)
        if vacuity:
            return "FAIL", elapsed, f"{output}\n\nVACUITY GUARD: {vacuity}"
        if nothing_in_scope(output):
            return "NONE", elapsed, output
        return "PASS", elapsed, output
    return "FAIL", elapsed, output


# Leading whitespace allowed. The anchor was column 0, which silently excluded
# every check that prints an indented summary block — `source_slug_links_
# duplicates` declared min_items, printed `  EXAMINED: 1011`, and was failed for
# "printing no EXAMINED line". A formatting convention is not what this contract
# is about; still anchored to line start so a mid-sentence "examined" cannot match.
# `EXAMINED: <n>` is a WHOLE-CHECK contract, not a per-subject one. It says how
# many items THIS CHECK looked at; a check whose EXAMINED lines are all zero is
# rendered NOTHING-IN-SCOPE. So a multi-subject check must never spend the token
# on one of its subjects: test_db_integrity runs many checks over the live DB and
# briefly printed `EXAMINED: 0` for the one subject that is empty
# (evidence_sources.tier), which relabelled the whole blocking gate as vacuous.
# A sub-check reports its subject in its own words.
EXAMINED_RE = re.compile(r"^\s*EXAMINED:\s*(\d+)\b", re.MULTILINE)

# The `VERDICT:` prefix is REQUIRED, not optional. Line-start anchoring alone
# only stopped mid-sentence mentions: a line *beginning* with the phrase still
# matched, so "NOTHING-IN-SCOPE is what we avoid here" relabelled a check that
# examined 900 rows — and worse, this runner's own summary line reads
# "NOTHING-IN-SCOPE (5): a, b, c", so nesting a run inside a check, or a check
# quoting a transcript, relabelled itself. The live emitters
# (citation_mining_completeness.py among them) print the verdict form, so
# requiring it costs nothing and closes the whole class.
NOTHING_IN_SCOPE_RE = re.compile(r"^\s*VERDICT:\s*NOTHING-IN-SCOPE\b", re.MULTILINE)


def vacuity_failure(check, output):
    """A check that examined nothing has not passed — it has abstained.

    `validate_schema` was BLOCKING and named six data/ subdirectories that have
    never existed. It found zero files, printed "No entity files found to
    validate." and exited 0, so the entity-schema gate reported green for its
    whole life while examining nothing. That is worse than no gate, because it is
    counted as coverage.

    Opt-in per check via `min_items:` in the registry, because some corpora are
    legitimately empty. A declared check must print `EXAMINED: <n>`; if it does
    not, that is itself the failure — an unverifiable count cannot be trusted to
    be non-zero. Deliberately a FAIL and not a SKIP: SKIP is excluded from the
    verdict even at blocking level, which would hide exactly what this catches.
    """
    minimum = check.get("min_items")
    if not minimum:
        return None
    if not isinstance(minimum, int) or isinstance(minimum, bool) or minimum < 1:
        # C8 rejects these at registration; this is the runtime backstop, because
        # `min_items: "lots"` used to reach the `seen < minimum` comparison below
        # and raise TypeError, aborting the entire run and losing every check
        # after the offending one. A malformed floor is a registry defect, so it
        # is reported as a failure of the check that declares it — never a crash,
        # and never a silent pass.
        return (f"declares a malformed min_items ({minimum!r}); a floor must be a "
                "positive integer, so this check's vacuity guard is not armed")
    match = EXAMINED_RE.search(output or "")
    if not match:
        return (f"declares min_items={minimum} but printed no 'EXAMINED: <n>' line, "
                "so the number of items it looked at cannot be established")
    seen = int(match.group(1))
    if seen < minimum:
        return (f"examined {seen} item(s), below the declared minimum of {minimum} — "
                "the check passed by having nothing to look at")
    return None


def floor_claim_contradiction(check, output, no_floor_kinds):
    """The vacuity guard pointed the other way: a floorless check that examined something.

    `vacuity_failure` catches a check with a floor that examined too little. This catches
    its mirror — a check that declared it needs NO floor because its subject is empty,
    over a subject that is not empty.

    THE DEFECT THIS EXISTS FOR. A `no_floor` reason is an assertion about the world, and
    nothing verified one until 2026-09-16. Eleven of 33 had gone false; four were BLOCKING
    gates running over live subjects with no floor at all, which is precisely the state
    where a gate can go vacuous later and pass green forever (CLAUDE.md §5a, produced four
    times). `extraction_relations_integrity` had even written its own expiry condition into
    its reason in capitals — "RATCHET BACK TO min_items 1 when the re-run lands its first
    extraction" — and the trigger fired unnoticed, because a sentence cannot evaluate
    itself. That is the argument for doing this in code rather than in prose.

    WHAT IT WILL AND WILL NOT CLAIM. Only the `asserts_empty` kinds make a claim a count can
    refute: the reason says the subject is empty, the check printed a non-zero EXAMINED, and
    those cannot both be true. The other kinds claim things about a check's SHAPE — its
    subject is a diff, a session, its own fixtures, or several unlike things — and no count
    refutes those, so they are surfaced for a human and never failed. Asserting otherwise
    would be manufacturing findings, which is the failure mode on the opposite side of the
    one this function exists to close.

    It is deliberately NOT a guarantee that a reason is honest: a corpus check mislabelled
    `selftest` escapes the test entirely, and two such labels were already wrong when this
    was written. The token turns that from unreadable prose into one greppable word.

    Returns (severity, message) or None. Severity is "STALE" for a contradiction and
    "REVIEW" for a floorless check with a live subject whose kind cannot be falsified.
    """
    reason = check.get("no_floor")
    if not reason:
        return None
    match = EXAMINED_RE.search(output or "")
    if not match:
        # No readable count, so nothing to contradict. Seventeen checks were in this state
        # when this function was written — they print nothing the runner can parse, so it
        # reports PASS whether or not they examined anything. That is a real gap and it is
        # NOT silently swallowed here; `--selftest` C9 reports the population so it stays
        # visible, rather than this function guessing at a count it cannot see.
        return None
    seen = int(match.group(1))
    if seen == 0:
        return None
    token = str(reason).split("—")[0].strip()
    spec = (no_floor_kinds or {}).get(token) or {}
    if spec.get("asserts_empty"):
        return ("STALE",
                f"declares `no_floor: {token}` — an assertion that its subject is empty — "
                f"but printed EXAMINED: {seen}. Both cannot be true. Ratchet it to "
                f"`min_items: 1` (the boundary between examined-something and "
                f"examined-nothing, never {seen}, which would be stale on the next batch), "
                f"or correct the kind if the subject is not what the reason says it is.")
    return ("REVIEW",
            f"is floorless as `{token}` and examined {seen} item(s). That kind makes no "
            f"claim a count can refute, so this is not a failure — but a floorless check "
            f"with a live subject is where the last eleven stale claims came from.")


def nothing_in_scope(output):
    """True when a check exited 0 having examined nothing.

    Such a check has not passed — it abstained. `vacuity_failure` already turns
    that into a FAIL for the checks that declared a floor; this is the other half,
    for checks whose corpus is *legitimately* empty. They are correct, and they are
    still not evidence. Rendering them `[PASS]` is how a green run overstates its
    own coverage: in the 2026-08-14 audit, 13 of 65 checks examined zero records, five of them BLOCKING,
    and the runner reported all thirteen as earned green (derive today's figure with --all).

    The signal is the `EXAMINED:` line the checks already print — this adds no new
    convention and requires no script to change. `NOTHING-IN-SCOPE` is accepted as
    an equivalent verdict because `citation_mining_completeness.py` already speaks
    it, and it must be anchored to line start: the phrase appears in prose (this
    docstring included) and a mid-sentence mention must never relabel a result.

    Deliberately requires EVERY `EXAMINED:` line to be zero, not just the first.
    A check that examined 0 of one thing and 500 of another examined something,
    and calling that vacuous would be the same overstatement in the other
    direction. Narrower than `vacuity_failure`'s first-match rule on purpose: this
    predicate can only ever move a result out of PASS, so it must not guess.
    """
    counts = [int(m) for m in EXAMINED_RE.findall(output or "")]
    if counts:
        return max(counts) == 0
    return bool(NOTHING_IN_SCOPE_RE.search(output or ""))


def no_examined(results):
    """Ids of the checks that RAN and printed no count the runner can read.

    `results` is [(check_id, status, output)]. A check that exited 0 printing neither a
    line-anchored `EXAMINED: <n>` nor the NOTHING-IN-SCOPE verdict is invisible to the vacuity
    guard and to the stale-claim detector: it reports PASS whether it examined 500 rows or none.
    Reported, never failed (see the note under the C11 block: failing a check for its output
    format is the wrong lever). SKIP and ERROR did not run, so they are not listed; NONE matched
    by definition.
    """
    return [cid for cid, status, output in results
            if status in ("PASS", "FAIL")
            and not (EXAMINED_RE.search(output or "") or NOTHING_IN_SCOPE_RE.search(output or ""))]


def report_line(check, status, elapsed):
    level = check.get("level", "blocking")
    mark = {"PASS": "[PASS]", "FAIL": "[FAIL]", "SKIP": "[SKIP]",
            "ERROR": "[ERR ]", "NONE": "[NONE]"}[status]
    suffix = "" if level == "blocking" else f"  ({level})"
    return f"{mark} {check['id']:38} {elapsed:6.1f}s{suffix}"


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--changed-from", metavar="REF",
                    help="classify the diff against REF (e.g. origin/main)")
    ap.add_argument("--kinds", help="comma-separated work kinds, or 'auto' with --changed-from")
    ap.add_argument("--all", action="store_true", help="run every active check")
    ap.add_argument("--battery", help="comma-separated batteries to run")
    ap.add_argument("--level", help="comma-separated levels to run (blocking/advisory/informational)")
    ap.add_argument("--list", action="store_true", help="print the registry and exit")
    ap.add_argument("--explain", action="store_true", help="show why each check was or was not selected")
    ap.add_argument("--github", action="store_true", help="emit GitHub Actions annotations and a step summary")
    ap.add_argument("--selftest", action="store_true", help="verify the registry and the classifier")
    ap.add_argument("--print-plan", action="store_true",
                    help="emit ONLY `kinds=`/`batteries=` lines for $GITHUB_OUTPUT, run nothing")
    ap.add_argument("--dry-run", action="store_true",
                    help="print the plan and the selection, run nothing (pairs with --explain)")
    ap.add_argument("--base", metavar="REF",
                    help="the ref changeset-scoped checks diff against (their `@BASE@`); "
                         "defaults to --changed-from's REF, else " + DEFAULT_BASE)
    ap.add_argument("--registry", default=REGISTRY)
    args = ap.parse_args()

    try:
        reg = load_registry(args.registry)
    except Exception as exc:                                   # noqa: BLE001
        print(f"run_checks: cannot load registry: {exc}", file=sys.stderr)
        return 2

    if args.selftest:
        return selftest(reg)

    if args.list:
        return do_list(reg)

    # A name that selects nothing must be refused, not run: a misspelt battery used to select 0
    # checks and print PASS, which is a gate that examined nothing reporting that it passed.
    # The vocabularies are the registry's own (`batteries:`) and LEVELS, never a list kept here.
    for flag, given, known in (("--battery", args.battery, reg["batteries"]),
                               ("--level", args.level, LEVELS)):
        unknown = {n.strip() for n in (given or "").split(",") if n.strip()} - set(known)
        if unknown:
            print(f"run_checks: unknown {flag} name(s): {', '.join(sorted(unknown))}", file=sys.stderr)
            print(f"  known: {', '.join(known)}", file=sys.stderr)
            return 2
    if args.base and args.changed_from and args.base != args.changed_from:
        print(f"run_checks: --base {args.base!r} and --changed-from {args.changed_from!r} name two "
              f"bases; the gate has one.", file=sys.stderr)
        return 2
    base = args.base or args.changed_from or DEFAULT_BASE

    # --- work out kinds -----------------------------------------------------
    kinds, attribution, paths = set(), {}, []
    # `is not None`, not truthiness: `--kinds ""` is the docs-only case (a diff that
    # matched no kind) and must mean "select the always-on checks", which is exactly
    # what select() already does with an empty set. Testing truthiness made an empty
    # --kinds indistinguishable from an absent one, so it fell through to ap.error()
    # and exited 2 — CI passes `--kinds "$KINDS"` unquoted-empty on any docs-only
    # diff, so three battery jobs died on an argparse usage error while the six
    # always-on checks they were supposed to run did not run at all.
    # Explicit kinds and a diff to classify are contradictory: one of them would be
    # silently discarded. It used to be --changed-from, which produced the worst
    # possible output — `--kinds "" --changed-from origin/main` reported "0 changed
    # file(s)" against a 12-file diff and ran 6 checks instead of 39. Fixing the
    # empty-kinds crash created that path, so this is a regression introduced while
    # removing one of the same family. preflight.sh forwards extra flags onto a
    # --changed-from invocation, so `preflight.sh --kinds ""` reaches it. Use
    # `--kinds auto` to mean "classify the diff for me".
    if args.kinds is not None and args.kinds != "auto" and args.changed_from:
        print("run_checks: --kinds and --changed-from are mutually exclusive "
              "(one would be silently ignored).", file=sys.stderr)
        print("  Use --kinds auto --changed-from REF to classify the diff, or pass "
              "--kinds alone.", file=sys.stderr)
        return 2

    if args.kinds is not None and args.kinds != "auto":
        kinds = {k.strip() for k in args.kinds.split(",") if k.strip()}
        unknown = kinds - set(reg["kinds"]) - {"always"}
        if unknown:
            print(f"run_checks: unknown kind(s): {', '.join(sorted(unknown))}", file=sys.stderr)
            print(f"  known: {', '.join(reg['kinds'])}", file=sys.stderr)
            return 2
    elif args.changed_from:
        try:
            paths = changed_paths(args.changed_from)
        except RuntimeError as exc:
            print(f"run_checks: {exc}", file=sys.stderr)
            return 2
        kinds, attribution = classify(paths, reg)
    elif not args.all:
        ap.error("give one of --all, --kinds, or --changed-from")

    batteries = {b.strip() for b in args.battery.split(",")} if args.battery else None
    levels = {l.strip() for l in args.level.split(",")} if args.level else None

    dbcore.unpack_db()      # checks read data/guidebook.db; git holds it packed
    session = read_pointer()
    env = dict(os.environ)
    env.setdefault("GUIDEBOOK_DB_PATH", "data/guidebook.db")

    selection = select(reg, kinds, batteries, levels, run_all=args.all)
    active = [c for c, ok, _ in selection if ok]

    if args.print_plan:
        # Consumed by ci.yml's `classify` job. Battery jobs gate on `batteries` so
        # a job with nothing to do is never spun up at all.
        wanted = sorted({c.get("battery") for c in active if c.get("battery")})
        print(f"kinds={','.join(sorted(kinds))}")
        print(f"batteries={','.join(wanted)}")
        return 0

    # --- header -------------------------------------------------------------
    print("=" * 78)
    if args.all:
        print("run_checks: --all — every active check in the registry")
    elif args.changed_from:
        print(f"run_checks: {len(paths)} changed file(s) vs {args.changed_from}")
        print(f"  work kinds: {', '.join(sorted(kinds)) or '(none — docs-only change)'}")
        for kind, files in sorted(attribution.items()):
            sample = ", ".join(files[:3]) + (f", +{len(files) - 3} more" if len(files) > 3 else "")
            print(f"    {kind:16} {sample}")
    else:
        print(f"run_checks: kinds = {', '.join(sorted(kinds))}")
    if batteries:
        print(f"  batteries: {', '.join(sorted(batteries))}")
    print(f"  base for changeset-scoped checks (@BASE@): {base}")
    print(f"  selected {len(active)} of {len(reg['checks'])} registered checks"
          f"  ({len(reg.get('quarantine', []))} quarantined, never selected)")
    print("=" * 78)

    if args.explain:
        for check, ok, why in selection:
            print(f"  {'RUN ' if ok else 'skip'} {check['id']:38} {why}")
        print("-" * 78)

    if not active:
        # Valid names that match nothing together (a kind no check of that battery declares).
        # Nothing ran, so nothing passed: say so, and do not exit 0 as if a gate had been applied.
        print("RESULT: NOTHING-SELECTED — no registered check matches this selection, so nothing ran "
              "and nothing passed.")
        return 0 if args.dry_run else 2

    if args.dry_run:
        print("--dry-run: nothing was executed.")
        return 0

    # --- run ----------------------------------------------------------------
    failures, errors, skips, vacuous = [], [], [], []
    results = []
    floor_claims = []
    no_floor_kinds = reg.get("no_floor_kinds") or {}
    for check in active:
        if args.github:
            print(f"::group::{check['id']}")
        status, elapsed, output = run_check(check, session, env, base)
        results.append((check["id"], status, output))
        line = report_line(check, status, elapsed)
        level = check.get("level", "blocking")

        if args.github:
            print(output)
            print("::endgroup::")
            print(line)
        else:
            print(line)
            if status in ("FAIL", "ERROR"):
                for tail in output.splitlines()[-8:]:
                    print(f"         {tail}")
            elif status in ("SKIP", "NONE"):
                print(f"         {output.splitlines()[-1] if output else 'skipped'}")

        claim = floor_claim_contradiction(check, output, no_floor_kinds)
        if claim:
            floor_claims.append((check["id"], level, claim[0], claim[1]))
            if args.github and claim[0] == "STALE":
                print(f"::error::{check['id']} declares no_floor over a non-empty subject")

        if status == "SKIP":
            skips.append(check["id"])
        elif status == "NONE":
            vacuous.append((check["id"], level))
            if args.github:
                print(f"::notice::{check['id']} examined nothing ({level}) — "
                      f"clean, but not coverage")
        elif status == "ERROR":
            errors.append((check["id"], level))
        elif status == "FAIL":
            failures.append((check["id"], level))
            if args.github:
                sev = "error" if level == "blocking" else "warning"
                print(f"::{sev}::{check['id']} failed ({level})")

    # --- verdict ------------------------------------------------------------
    # A contradicted floor claim fails AT THE DECLARING CHECK'S OWN LEVEL, not as a
    # separate advisory channel. The eleven stale claims found on 2026-09-16 accumulated
    # precisely because nothing they were attached to ever went red; adding a twelfth
    # advisory line would have reproduced that. This can only turn a run red once a
    # declaration has actually gone false, and every one of them was true when this landed,
    # so it is not red-by-construction — the state CLAUDE.md rule 6 warns teaches its reader
    # to ignore it.
    stale_claims = [(i, lv) for i, lv, sev, _ in floor_claims if sev == "STALE"]
    review_claims = [(i, lv, msg) for i, lv, sev, msg in floor_claims if sev == "REVIEW"]

    blocking_bad = [i for i, lv in failures + errors + stale_claims if lv == "blocking"]
    other_bad = [i for i, lv in failures + errors + stale_claims if lv != "blocking"]

    print("=" * 78)
    if skips:
        print(f"SKIPPED ({len(skips)}): {', '.join(skips)}")
        print("  A skipped check did NOT run. It is not a pass.")
    if vacuous:
        blocking_vacuous = [i for i, lv in vacuous if lv == "blocking"]
        print(f"NOTHING-IN-SCOPE ({len(vacuous)}): {', '.join(i for i, _ in vacuous)}")
        print("  These ran clean and examined nothing. They are not evidence of anything.")
        if blocking_vacuous:
            # The distinction the summary exists to make: a BLOCKING gate that
            # abstained let everything through. Whether that is fine (an empty
            # corpus) or a disarmed gate (a scoping predicate that matches
            # nothing) is a judgement, and it cannot be made if the line reads
            # [PASS]. Declaring `min_items` is how a check says which it is.
            print(f"  BLOCKING and vacuous ({len(blocking_vacuous)}): "
                  f"{', '.join(blocking_vacuous)} — a gate that examined nothing "
                  f"gated nothing.")
    uncounted = no_examined(results)
    if uncounted:
        print(f"NO-EXAMINED ({len(uncounted)}): {', '.join(uncounted)}")
        print("  These ran and printed no 'EXAMINED: <n>' line, so the vacuity guard and the "
              "stale-claim detector cannot see them.")
    if floor_claims:
        stale_msgs = [(i, msg) for i, _, sev, msg in floor_claims if sev == "STALE"]
        if stale_msgs:
            print(f"STALE FLOOR CLAIM ({len(stale_msgs)}): a `no_floor` reason asserting an "
                  f"empty subject, over a subject that is not empty.")
            for ident, msg in stale_msgs:
                print(f"  {ident} {msg}")
        if review_claims:
            print(f"FLOORLESS WITH A LIVE SUBJECT ({len(review_claims)}): not a failure — "
                  f"these kinds make no claim a count can refute.")
            for ident, _, msg in review_claims:
                print(f"  {ident} {msg}")
    if other_bad:
        print(f"NON-BLOCKING failures ({len(other_bad)}): {', '.join(other_bad)}")
    if blocking_bad:
        print(f"BLOCKING failures ({len(blocking_bad)}): {', '.join(blocking_bad)}")
        print("RESULT: FAIL")
        return 1
    print(f"RESULT: PASS — "
          f"{len(active) - len(skips) - len(other_bad) - len(vacuous)} check(s) green"
          f"{', ' + str(len(vacuous)) + ' nothing-in-scope' if vacuous else ''}"
          f"{', ' + str(len(other_bad)) + ' advisory failure(s)' if other_bad else ''}")
    return 0


def do_list(reg):
    print(f"{'id':40} {'battery':12} {'level':14} kinds")
    print("-" * 100)
    for check in reg["checks"]:
        print(f"{check['id']:40} {check.get('battery',''):12} "
              f"{check.get('level','blocking'):14} {','.join(check.get('kinds', []))}")
    print()
    print("QUARANTINED (registered, never selected):")
    for entry in reg.get("quarantine", []):
        reason = " ".join(entry.get("reason", "").split())
        print(f"  {entry['id']:40} {entry.get('status','quarantined'):12} {reason[:120]}")
    return 0


# ----------------------------------------------------------------- selftest ---

def selftest(reg):
    """Proves the registry is coherent and the classifier does what the
    comments claim — the repo's "passes count only after demonstrated firing" norm."""
    failures = []
    ran = [0]   # cases asserted, printed as EXAMINED so a selftest that ran nothing cannot read as PASS

    def check(label, condition, detail=""):
        ran[0] += 1
        if condition:
            print(f"  [PASS] {label}")
        else:
            print(f"  [FAIL] {label}{': ' + detail if detail else ''}")
            failures.append(label)

    print("=" * 78)
    print("run_checks --selftest")
    print("=" * 78)

    # C1 — unique ids
    ids = [c["id"] for c in reg["checks"]]
    dupes = {i for i in ids if ids.count(i) > 1}
    check("C1 check ids are unique", not dupes, ", ".join(sorted(dupes)))

    q_ids = [e["id"] for e in reg.get("quarantine", [])]
    overlap = set(ids) & set(q_ids)
    check("C1b no id is both active and quarantined", not overlap, ", ".join(sorted(overlap)))

    # C2 — batteries declared
    declared = set(reg["batteries"])
    used = {c.get("battery") for c in reg["checks"]}
    check("C2 every referenced battery is declared", used <= declared,
          f"undeclared: {', '.join(sorted(used - declared))}")

    # C3 — executables exist (the caller-sweep guard)
    missing = []
    for entry in reg["checks"] + reg.get("quarantine", []):
        cmd = entry["cmd"]
        exe = cmd[1] if cmd[0] in ("python3", "python", "node") else cmd[0]
        if not os.path.exists(os.path.join(REPO_ROOT, exe)):
            missing.append(f"{entry['id']} -> {exe}")
    check("C3 every registered executable exists on disk", not missing, "; ".join(missing))

    # C4 — classification
    cases = [
        ("data/guidebook.db", "data"),
        ("schemas/enums.py", "schema"),
        ("scripts/migrations/013_x.sql", "schema"),
        ("governance/mission-and-epistemics.md", "governance"),
        ("decisions/DR-2026-08-01-x.md", "governance"),
        ("references/project-standards.md", "governance"),
        ("references/bpc/x.md", "synthesis"),
        ("references/connection-reasoning/CON-1.md", "synthesis"),
        ("sessions/LATEST", "synthesis"),
        ("parts/x/part04.md", "render"),
        ("index.html", "render"),
        ("scripts/db.py", "tooling"),
        (".github/workflows/ci.yml", "tooling"),
        (".claude/hooks/ensure-deps.sh", "tooling"),
    ]
    for path, expected in cases:
        kinds, _ = classify([path], reg)
        check(f"C4 {path} -> {expected}", kinds == {expected}, f"got {kinds or '{}'}")

    # A README at the root is nobody's work kind; it must classify to nothing.
    kinds, _ = classify(["README.md"], reg)
    check("C4 README.md -> no kind (docs-only)", kinds == set(), f"got {kinds}")

    # `**` crosses separators, plain `*` must not.
    check("C4 a single `*` does not cross '/' (glob_to_re)",
          bool(re.fullmatch(glob_to_re("t/*.html"), "t/x.html"))
          and not re.fullmatch(glob_to_re("t/*.html"), "t/n/x.html"))

    # C5 — selection
    sel = {c["id"] for c, ok, _ in select(reg, set()) if ok}
    always = {c["id"] for c in reg["checks"] if "always" in c.get("kinds", [])}
    check("C5 empty kind set selects exactly the always-on checks", sel == always,
          f"got {sorted(sel ^ always)}")

    sel_data = {c["id"] for c, ok, _ in select(reg, {"data"}) if ok}
    check("C5 kind 'data' selects the reproducibility gate",
          "migration_reproducibility" in sel_data)
    # The negative leg, derived from the registry so it has a subject whatever the checks are: a check
    # declaring neither 'data' nor 'always' must stay out of a data-only selection.
    outside = {c["id"] for c in reg["checks"]
               if not ({"data", "always"} & set(c.get("kinds", [])))}
    check(f"C5 kind 'data' selects none of the {len(outside)} checks that declare neither 'data' nor 'always'",
          bool(outside) and not (outside & sel_data), f"{len(outside)} such checks; selected: {sorted(outside & sel_data)}")

    sel_syn = {c["id"] for c, ok, _ in select(reg, {"synthesis"}) if ok}
    check("C5 kind 'synthesis' selects validate_evidence_state (2026-07-23 plan F2)",
          "validate_evidence_state" in sel_syn)
    check("C5 kind 'synthesis' selects the attestation checks",
          {"attestation_presence", "attestation_schema"} <= sel_syn)

    sel_bat = {c["id"] for c, ok, _ in select(reg, {"data"}, batteries={"schema"}) if ok}
    check("C5 battery filter narrows to one battery",
          all(next(c for c in reg["checks"] if c["id"] == i)["battery"] == "schema"
              for i in sel_bat) and sel_bat)

    sel_all = {c["id"] for c, ok, _ in select(reg, set(), run_all=True) if ok}
    check("C5 --all selects every active check", sel_all == set(ids))

    # No quarantined entry is reachable by any selection.
    check("C5 quarantined checks are unreachable by --all", not (sel_all & set(q_ids)))

    # Levels are spelled correctly, or the runner's verdict logic silently mis-sorts.
    bad_levels = {c["id"]: c.get("level") for c in reg["checks"]
                  if c.get("level", "blocking") not in LEVELS}
    check("C5 every level is one of blocking/advisory/informational", not bad_levels,
          str(bad_levels))

    # --- C6: the CLI layer, not just the selector ---------------------------
    # C5 asserted that an empty kind set selects the always-on checks, and it was
    # true — while `--kinds ""` still exited 2 on an argparse usage error, because
    # empty-string kinds were tested for truthiness and so read as "not supplied".
    # Every docs-only diff hit that path in CI. The selector was right and the
    # entry point was wrong, so testing select() in isolation could not see it.
    # These cases drive the real command line.
    def cli(*argv):
        return subprocess.run([sys.executable, os.path.abspath(__file__), *argv],
                              capture_output=True, text=True, timeout=120)

    r = cli("--kinds", "", "--dry-run")
    check("C6 --kinds '' is the docs-only case, not a usage error", r.returncode == 0,
          f"exit {r.returncode}: {r.stderr.strip()[:200]}")

    r = cli("--kinds", "", "--dry-run", "--explain")
    planned = sum(1 for ln in r.stdout.splitlines() if ln.strip().startswith("RUN "))
    always_n = len([c for c in reg["checks"] if "always" in c.get("kinds", [])])
    check("C6 --kinds '' still plans the always-on checks", planned == always_n,
          f"planned {planned}, expected {always_n}")

    r = cli("--dry-run")
    check("C6 omitting all selectors is still a usage error", r.returncode == 2,
          f"exit {r.returncode}")

    # Regression: fixing the empty-kinds crash opened a path where --kinds "" beat
    # --changed-from, so a real diff reported "0 changed file(s)" and ran 6 checks
    # instead of 39 — loud-wrong traded for silent-wrong. Found by adversarial
    # review after the three cases above passed.
    # HEAD, not HEAD~1. A selftest must not depend on how deeply the repo was
    # cloned: with --depth 1 there is no HEAD~1 and this case failed with a git
    # error, so the registry selftest — a BLOCKING CI step — would have reported
    # the checkout depth as a registry defect. It passes today only because the
    # classify job happens to use fetch-depth: 0, an undeclared coupling. HEAD
    # exists in any repo with a commit; the diff is empty, which is all these two
    # cases need. Asserting on "changed file(s) vs" proves the classify path was
    # taken rather than the explicit-kinds one, so `auto` cannot silently become
    # a literal kind name.
    r = cli("--kinds", "", "--changed-from", "HEAD", "--dry-run")
    check("C6 --kinds with --changed-from is refused, not silently resolved",
          r.returncode == 2, f"exit {r.returncode}")

    r = cli("--kinds", "auto", "--changed-from", "HEAD", "--dry-run")
    check("C6 --kinds auto still takes the classify path",
          r.returncode == 0 and "changed file(s) vs" in r.stdout,
          f"exit {r.returncode}: {(r.stderr or r.stdout).strip()[:160]}")

    # --- C7: every check declares the authority it enforces ------------------
    # 51 of 57 checks could not say what they were for. A check with no stated
    # basis cannot be audited for relevance, cannot be retired with confidence,
    # and cannot answer the only question that matters of a governance
    # apparatus: is every contract actually enforced?
    #
    # `basis` is a pipeline-contract criterion id ("stage/criterion"), the literal
    # `hygiene` (encoding, parsing, structural sanity — no doctrinal authority is
    # needed to justify checking that JSON parses), or `unattributed`.
    # `unattributed` is ALLOWED and COUNTED, deliberately: forbidding it would
    # have meant inventing authorities for 29 checks in one sitting, which is how
    # a register fills up with plausible fiction. The count is printed so it can
    # be ratcheted down and so its direction is visible.
    missing = [c["id"] for c in reg["checks"] if not c.get("basis")]
    check("C7 every check declares a basis", not missing, str(missing[:5]))

    contract_ids = set()
    try:
        import yaml as _yaml
        _pc = _yaml.safe_load(open(os.path.join(REPO_ROOT, "governance",
                                                "pipeline-contract.yaml"), encoding="utf-8"))
        for _st in _pc.get("stages", []) or []:
            for _cr in _st.get("criteria", []) or []:
                contract_ids.add(f"{_st['id']}/{_cr['id']}")
        for _cs in _pc.get("cross_stage", []) or []:
            contract_ids.add(f"cross_stage/{_cs['id']}")
    except Exception as exc:  # noqa: BLE001
        contract_ids = None
        check("C7 pipeline contract is readable for basis resolution", False, str(exc))

    if contract_ids is not None:
        # `basis` may be a list: one check often enforces several criteria
        # (validate_evidence_state covers three judgment-stage rules), and
        # claiming only the first is how a criterion silently reads as unenforced.
        def _bases(entry):
            b = entry.get("basis")
            return b if isinstance(b, list) else [b]

        dangling = [(c["id"], b) for c in reg["checks"] for b in _bases(c)
                    if "/" in str(b) and b not in contract_ids]
        check("C7 every contract basis resolves to a real criterion",
              not dangling, str(dangling[:5]))

        # The reverse direction: a criterion whose enforcer is registered must be
        # claimed by that check's basis, or the two maps have drifted apart.
        claimed = {b for c in reg["checks"] for b in _bases(c) if "/" in str(b)}
        unclaimed = sorted(contract_ids - claimed)
        print(f"  [INFO] contract criteria with no check claiming them: "
              f"{len(unclaimed)} of {len(contract_ids)}")
        for cid in unclaimed:
            print(f"           {cid}")

    # --- C8: every check declares its vacuity regime -------------------------
    # A6's sweep declared `min_items` or `no_floor` on every check when written. Without this
    # assertion that sweep is a snapshot: check 66 is added with neither, reports
    # [PASS] on an empty corpus, and the repo runs its named recurring failure mode
    # a fifth time. C8 is the structural half — it makes the declaration a
    # condition of registration rather than a thing someone remembered.
    #
    # `no_floor` carries a REASON, not `true`. "This corpus is legitimately empty"
    # is a claim about the world that someone should have to write down and a
    # reviewer should be able to disagree with; a bare boolean is unfalsifiable.
    undeclared = [c["id"] for c in reg["checks"]
                  if "min_items" not in c and "no_floor" not in c]
    check("C8 every check declares min_items or no_floor", not undeclared,
          f"{len(undeclared)} undeclared: {undeclared[:5]}")

    both = [c["id"] for c in reg["checks"] if "min_items" in c and "no_floor" in c]
    check("C8 no check declares both a floor and no_floor", not both, str(both[:5]))

    # Must be a STRING with something in it. `no_floor: true` is the failure this
    # assertion exists for, and the first version of it passed `true` — YAML parses
    # it to a bool, `str(True)` is a non-empty string, and the guard waved it
    # through while its own comment said it would not. Caught by mutation-testing
    # the assertion rather than by reading it.
    bare = [c["id"] for c in reg["checks"]
            if "no_floor" in c
            and (not isinstance(c["no_floor"], str) or len(c["no_floor"].strip()) < 12)]
    check("C8 every no_floor states a reason, not a bare true", not bare, str(bare[:5]))

    # `min_items: 0` satisfies "declares a floor" while `vacuity_failure`'s
    # `if not minimum` treats it as no floor at all — a declaration that looks
    # like one and is inert, which defeats the exact purpose of C8 and inflates
    # the ratchet metric below. `-5` is meaningless and `"lots"` used to crash
    # the runner. A floor is a positive integer or it is not a floor.
    bad_floor = [c["id"] for c in reg["checks"] if "min_items" in c
                 and (not isinstance(c["min_items"], int)
                      or isinstance(c["min_items"], bool)
                      or c["min_items"] < 1)]
    check("C8 every min_items is a positive integer", not bad_floor, str(bad_floor[:5]))

    # --- C9: every no_floor names a kind the runner can act on ---------------
    # C8 made `no_floor` carry a REASON rather than a bare `true`. That stopped the
    # emptiest form of the declaration and nothing more: a reason is prose, and prose
    # cannot be evaluated, so eleven of the 33 drifted into falsehood unnoticed — three on
    # BLOCKING gates. C9 is the next turn of the same screw. The reason must OPEN with a
    # token from `no_floor_kinds`, which is what `floor_claim_contradiction` reads to decide
    # whether the reason makes a claim a count can refute.
    kinds_declared = reg.get("no_floor_kinds") or {}
    check("C9 the registry declares a no_floor vocabulary", bool(kinds_declared),
          "no_floor_kinds is missing or empty")

    def _token(c):
        return str(c.get("no_floor", "")).split("—")[0].strip()

    untokened = [c["id"] for c in reg["checks"]
                 if c.get("no_floor") and _token(c) not in kinds_declared]
    check("C9 every no_floor opens with a declared kind", not untokened,
          str(untokened[:5]))

    # An `asserts_empty` kind is the only one the runner can falsify, so the flag must be a
    # real boolean — a string "false" is truthy in Python and would silently arm the
    # falsification test on a kind that cannot bear it.
    bad_flag = [k for k, v in kinds_declared.items()
                if not isinstance((v or {}).get("asserts_empty"), bool)]
    check("C9 every no_floor kind states asserts_empty as a boolean", not bad_flag,
          str(bad_flag[:5]))

    floored = [c for c in reg["checks"] if "min_items" in c]
    print(f"  [INFO] checks with a real floor: {len(floored)} of "
          f"{len(reg['checks'])} — every no_floor is a corpus that cannot yet "
          f"falsify its check; ratchet this up as the corpus fills")

    # --- C10: every declared session_pointer is a live key -------------------
    # RC4 (DR-2026-09-26-recurring-defect-shapes-remediation.md section 1.2(b), point 2):
    # `read_pointer` catches KeyError and returns "", so registering
    # `session_pointer: CURRENT` without also adding "CURRENT" to SESSION_POINTERS
    # switches the check off with no error at all — it just SKIPs (advisory) or FAILs
    # with "no sessions/CURRENT pointer" (blocking), neither of which names the real
    # defect. Catch the typo/omission at registration time instead of at run time.
    bad_pointer = sorted({
        c.get("session_pointer") for c in reg["checks"]
        if c.get("session_pointer") and c["session_pointer"] not in SESSION_POINTERS
    })
    check("C10 every session_pointer is a key of SESSION_POINTERS", not bad_pointer,
          str(bad_pointer))

    # An untracked CURRENT is absent in CI. It must be derived from the database, or both
    # checks that name it are skipped on every pull request with a green run.
    with tempfile.TemporaryDirectory() as tmp:
        db = os.path.join(tmp, "ledger.db")
        con = sqlite3.connect(db)
        con.execute("CREATE TABLE data_migrations (migration_id, applied_by_session)")
        con.executemany("INSERT INTO data_migrations VALUES (?,?)",
                        [("data_20260201000000_2026-02-01-b", None),       # newest, and no session recorded
                         ("data_20260101000000_2026-01-01-a", "session_2026-01-01-a"),
                         ("verified_backfill_2026-05-12", "session_2026-05-12-z")])
        con.commit()
        con.close()
        got = latest_writing_session(db)
    check("C10 an absent CURRENT is derived from the newest data migration",
          got == "session_2026-02-01-b" and latest_writing_session("/nonexistent.db") == "",
          repr(got))

    # --- C11: what a check compares, reported never failed -------------------
    # RC1 (DR-2026-09-26-recurring-defect-shapes-remediation.md section 2.2(g)). S01
    # (test_db_integrity) compared two typed pointers and stayed green while the true
    # discovery route sat in prose neither read (candidate 124's own locator named the
    # right search; its exec_id did not) — a real check, comparing the wrong two things.
    # `compares` lets a registration say which shape it is, so the corpus-wide count of
    # `record-record` checks (agreement, not truth) is visible and can be ratcheted down
    # as `record-artefact` checks (agreement WITH the bytes, RC1's own model) replace
    # them, without this file ever asserting a check is wrong. This is the brake, at
    # registration time, on the shape being born a fourth time -- it reports, like C7's
    # unattributed count, and never fails: `compares` is documentation of a check's
    # shape, not a claim a subject count could falsify the way C9's kinds are.
    _COMPARE_SHAPES = frozenset({"record-artefact", "record-record", "shape"})
    bad_compare = [c["id"] for c in reg["checks"]
                  if c.get("compares") and c["compares"] not in _COMPARE_SHAPES]
    check("C11 every declared 'compares' is one of record-artefact/record-record/shape",
          not bad_compare, str(bad_compare[:5]))
    by_shape = {}
    for c in reg["checks"]:
        by_shape.setdefault(c.get("compares") or "undeclared", []).append(c["id"])
    print("  [INFO] C11 what checks compare: " + ", ".join(
        f"{shape}={len(ids)}" for shape, ids in sorted(by_shape.items())))
    if by_shape.get("record-record"):
        print(f"           record-record (agreement, not truth): "
              f"{sorted(by_shape['record-record'])}")

    # The population `floor_claim_contradiction` is structurally blind to. A check that
    # prints no line the runner can parse gets PASS whether it examined 500 rows or none,
    # so neither the floor guard nor the claim detector can see it. Seventeen were in this
    # state on 2026-09-16. Reported rather than failed: emitting EXAMINED is a per-script
    # change and failing the registry for a script's output format would be the wrong lever.
    unreadable = sorted(c["id"] for c in reg["checks"] if c.get("no_floor"))
    print(f"  [INFO] no_floor checks: {len(unreadable)} — any that print no line-anchored "
          f"'EXAMINED: <n>' are invisible to both the vacuity guard and the stale-claim "
          f"detector; the NO-EXAMINED summary line of a run names them")

    # --- C12: the gate reports against the base it was given, and says what each check examined ---
    # T-075. Three things the gate claimed and did not do: a changeset-scoped check diffed against
    # origin/main whatever base the gate was given; a check that printed no count looked like a
    # check that examined something; and a misspelt --battery selected 0 checks and printed PASS.
    # Each case below can go red: `_try` turns a crash of the code under test into a failed case.
    def _try(label, fn):
        try:
            return fn()
        except Exception as exc:  # noqa: BLE001
            check(label, False, f"{type(exc).__name__}: {exc}")
            return None

    # T075-01 — `@BASE@` is substituted like `@SESSION@`; a run with no base gets the default.
    got = _try("C12 T075-01 expand() takes a base",
               lambda: (expand(["x", "--base", "@BASE@", "@SESSION@"], "S", base="R"),
                        expand(["@BASE@"], "S")))
    if got is not None:
        check("C12 T075-01 `@BASE@` becomes the base, `@SESSION@` still the session; no base gives the default",
              got == (["x", "--base", "R", "S"], [DEFAULT_BASE]), str(got))

    # T075-02 — every registered check that diffs a base is given it. The set is DERIVED: a script
    # whose argparse declares --base, or a cmd carrying the default base as a literal (the shape that
    # made research_contract_baseline_ratchet read origin/main whatever the gate was given). An entry
    # may be exempt only with its reason, and an exemption that no longer names a base-taking check
    # is itself a failure.
    # A WITNESS IS NOT A BASE (the critic of T-075): the ratchet compares the baseline file with a ref OUTSIDE the
    # change, so that a committed raise cannot vouch for itself. Giving it `@BASE@` lets the branch under test (or
    # any ref the caller names) be its own witness; it stays the literal default and the selftest holds it there.
    WITNESS_NOT_BASE = {
        "research_contract_baseline_ratchet": "its ref is a WITNESS outside the changeset, not a base to diff: a "
                                              "ratchet that accepts the caller's ref is satisfied by a branch that "
                                              "already carries the raise",
    }
    BASE_NOT_READ = {
        "claims_docket": "its registered mode `check` reads the docket file and ignores --base; "
                         "only `generate` diffs, and that mode is not registered",
    }

    def _declares_base(c):
        exe = next((t for t in c["cmd"] if t.endswith(".py")), None)
        path = os.path.join(REPO_ROOT, exe) if exe else None
        src = open(path, encoding="utf-8").read() if path and os.path.exists(path) else ""
        return bool(re.search(r"""add_argument\(\s*["']--base["']""", src))

    def _takes_base(c):
        return _declares_base(c) or DEFAULT_BASE in c["cmd"]

    def _base_gaps(checks):
        return [c["id"] for c in checks
                if _takes_base(c) and c["id"] not in BASE_NOT_READ and c["id"] not in WITNESS_NOT_BASE
                and not any("@BASE@" in t for t in c["cmd"])]

    gaps = _try("C12 T075-02 base-taking checks derived", lambda: _base_gaps(reg["checks"]))
    if gaps is not None:
        check("C12 T075-02 every registered check that diffs a base is given `@BASE@`", not gaps, str(gaps))
        carrying = [c for c in reg["checks"] if "@BASE@" in c["cmd"]]
        check(f"C12 T075-02 the derivation has a subject ({len(carrying)} check(s) carry `@BASE@`)",
              bool(carrying))
        stale = [i for i in BASE_NOT_READ
                 if not any(c["id"] == i and _takes_base(c) for c in reg["checks"])]
        witness_bad = [i for i in WITNESS_NOT_BASE
                       if not any(c["id"] == i and DEFAULT_BASE in c["cmd"] and not any("@BASE@" in t for t in c["cmd"])
                                  for c in reg["checks"])]
        check("C12 T075-02 a witness stays the literal ref and never takes `@BASE@` (a ratchet its own branch could satisfy)",
              not witness_bad, str(witness_bad))
        check("C12 T075-02 every exemption still names a base-taking check", not stale, str(stale))

        # Seeded defects, over EVERY carrier: each entry rewritten the two ways it could regress.
        def _mutate(checks, vid, fn):
            return [dict(c, cmd=[fn(t) for t in c["cmd"]]) if c["id"] == vid else c for c in checks]

        undetected_literal = [c["id"] for c in carrying if _base_gaps(
            _mutate(reg["checks"], c["id"], lambda t: DEFAULT_BASE if t == "@BASE@" else t)) != [c["id"]]]
        check("C12 T075-02 seeded: the default base written as a literal into any carrier turns the case red",
              not undetected_literal, str(undetected_literal))
        flagged = [c for c in carrying if _declares_base(c)]
        undetected_strip = [c["id"] for c in flagged if _base_gaps(
            _mutate(reg["checks"], c["id"], lambda t: "" if t == "@BASE@" else t)) != [c["id"]]]
        check(f"C12 T075-02 seeded: `@BASE@` removed from any of the {len(flagged)} entries whose script "
              f"declares --base turns the case red", bool(flagged) and not undetected_strip,
              str(undetected_strip))
        # DEFAULT_BASE is what a run with no base substitutes, so it must be the default each such
        # script already carries; a run without --changed-from (CI's battery jobs) then behaves as before.
        off = [c["id"] for c in flagged if DEFAULT_BASE not in open(os.path.join(
            REPO_ROOT, next(t for t in c["cmd"] if t.endswith(".py"))), encoding="utf-8").read()]
        check("C12 T075-02 DEFAULT_BASE is the default every --base-declaring script carries",
              bool(flagged) and not off, str(off))

    # T075-03 — the summary names a check that ran and printed no count, and no other.
    listed = _try("C12 T075-03 no_examined() exists", lambda: no_examined([
        ("a", "PASS", "ok"), ("b", "PASS", "EXAMINED: 3"), ("c", "PASS", "VERDICT: NOTHING-IN-SCOPE"),
        ("d", "SKIP", "skipped"), ("e", "FAIL", "boom"), ("f", "PASS", "  EXAMINED: 0"),
        ("g", "PASS", "we examined: 3 rows"), ("h", "ERROR", "executable not found")]))
    if listed is not None:
        check("C12 T075-03 only a check that RAN with no readable count is listed "
              "(a mid-sentence 'examined' does not count)", listed == ["a", "e", "g"], str(listed))

    # T075-04..08 drive the real command line over a throwaway registry: two checks, one printing
    # a count and one not, each echoing the base it was handed.
    import yaml as _y
    bat = next(iter(reg["batteries"]))
    with tempfile.TemporaryDirectory() as td:
        probe = os.path.join(td, "probe.py")
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("import sys\nprint('EXAMINED: 1' if sys.argv[1] == 'count' else 'ok')\n"
                     "print('BASEWAS=' + sys.argv[2])\n")

        def _registry(name, ids):
            body = dict(reg)
            body["checks"] = [{"id": i, "cmd": ["python3", probe, i, "@BASE@"], "battery": bat,
                               "kinds": ["always"], "level": "blocking", "basis": "hygiene",
                               "no_floor": "selftest — a fixture"} for i in ids]
            body["quarantine"] = []
            path = os.path.join(td, name)
            with open(path, "w", encoding="utf-8") as fh:
                _y.safe_dump(body, fh)
            return path

        two = _registry("two.yaml", ["count", "silent"])
        one = _registry("one.yaml", ["count"])
        none_sel = _registry("none.yaml", [])

        def _bases(*argv, regpath=two):
            r = cli("--registry", regpath, "--github", *argv)
            return r, [ln.split("=", 1)[1] for ln in r.stdout.splitlines() if ln.startswith("BASEWAS=")]

        r, seen = _bases("--changed-from", "HEAD")
        check("C12 T075-04 --changed-from REF reaches every registered cmd as `@BASE@`, and the header says which",
              seen == ["HEAD", "HEAD"] and "(@BASE@): HEAD" in r.stdout, f"{seen} rc={r.returncode}")
        r, seen = _bases("--kinds", "", "--base", "BASEX")
        check("C12 T075-04 --base REF alone reaches them too (preflight --all / --kinds)",
              seen == ["BASEX", "BASEX"], f"{seen} rc={r.returncode}")
        r, seen = _bases("--kinds", "")
        check("C12 T075-04 no base given: the default",
              seen == [DEFAULT_BASE, DEFAULT_BASE], f"{seen} rc={r.returncode}")
        r = cli("--registry", two, "--base", "A", "--changed-from", "HEAD", "--dry-run")
        check("C12 T075-04 two different bases are refused, for that reason",
              r.returncode == 2 and "two bases" in r.stderr, f"rc={r.returncode} {r.stderr.strip()[:100]}")

        r, _ = _bases("--kinds", "")
        line = next((ln for ln in r.stdout.splitlines() if ln.startswith("NO-EXAMINED")), "")
        check("C12 T075-05 the run names the check that printed no count, and only it",
              line == "NO-EXAMINED (1): silent", repr(line))
        r, _ = _bases("--kinds", "", regpath=one)
        check("C12 T075-05 and prints nothing when every check printed one",
              "NO-EXAMINED" not in r.stdout, r.stdout[-300:])

        r = cli("--registry", two, "--battery", bat + "x", "--kinds", "")
        check("C12 T075-06 a misspelt --battery is refused (it used to select 0 and print PASS)",
              r.returncode == 2 and "unknown --battery" in r.stderr and "RESULT: PASS" not in r.stdout,
              f"rc={r.returncode} {r.stderr.strip()[:120]}")
        r = cli("--registry", two, "--level", "blockingx", "--kinds", "")
        check("C12 T075-06 a misspelt --level is refused", r.returncode == 2 and "unknown --level" in r.stderr,
              f"rc={r.returncode}")
        r = cli("--registry", two, "--battery", bat, "--kinds", "")
        check("C12 T075-06 a real battery is not refused", r.returncode == 0 and "RESULT: PASS" in r.stdout,
              f"rc={r.returncode}")

        r = cli("--registry", none_sel, "--kinds", "")
        check("C12 T075-07 a selection that selects nothing exits 2 and says NOTHING-SELECTED, not PASS",
              r.returncode == 2 and "NOTHING-SELECTED" in r.stdout and "RESULT: PASS" not in r.stdout,
              f"rc={r.returncode} {r.stdout[-200:]}")
        r = cli("--registry", none_sel, "--kinds", "", "--dry-run")
        check("C12 T075-07 a dry run of it reports the same and exits 0",
              r.returncode == 0 and "NOTHING-SELECTED" in r.stdout, f"rc={r.returncode}")

    # T075-08 — preflight.sh hands its base to run_checks.py in every mode. `--base` was parsed and
    # then used only to build the --changed-from run, so `--all` and `--kinds` ignored it.
    pre = os.path.join(REPO_ROOT, "scripts", "preflight.sh")
    calls = [ln.strip() for ln in open(pre, encoding="utf-8").read().splitlines()
             if "scripts/run_checks.py" in ln and not ln.lstrip().startswith("#") and "--selftest" not in ln]
    unbased = [ln for ln in calls if '--base "$BASE"' not in ln and '--changed-from "$BASE"' not in ln]
    check(f"C12 T075-08 each of the {len(calls)} run_checks.py invocations in preflight.sh carries the base",
          len(calls) > 1 and not unbased, str(unbased))
    check("C12 T075-08 preflight.sh says NOT RUN when run_checks.py refused the selection (exit 2)",
          "PREFLIGHT: NOT RUN" in open(pre, encoding="utf-8").read())

    unattributed = [c["id"] for c in reg["checks"] if c.get("basis") == "unattributed"]
    print(f"  [INFO] checks with no stated authority: {len(unattributed)} of "
          f"{len(reg['checks'])} — ratchet this down, do not invent authorities")

    print("=" * 78)
    print(f"EXAMINED: {ran[0]} case(s)")
    if failures:
        print(f"SELFTEST: FAIL — {len(failures)} check(s): {', '.join(failures)}")
        return 1
    print("SELFTEST: PASS — registry coherent, classifier and selector behave as documented.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
