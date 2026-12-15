#!/usr/bin/env bash
# preflight.sh — run the gates CI will apply, LOCALLY, before you push.
#
# This is now a thin wrapper over scripts/run_checks.py, which reads
# governance/check-registry.yaml. It used to be a second hand-kept list of checks
# alongside ci.yml, audit.yml and research-contract.yml — and the four lists had  [RETIRED-VOCAB-OK]
# already drifted: preflight ran validate_axes and validate_verification_consistency
# that no workflow ran, ci.yml ran validate_jurisdiction and validate_temporal that
# preflight didn't, and the migration-reproducibility invariant existed as two
# separately-maintained inline heredocs. One registry means preflight and CI
# cannot disagree about what a check is.
#
# BY DEFAULT it gates on WHAT YOU CHANGED — it classifies your diff against
# origin/main into work kinds (data / schema / synthesis / governance / render /
# tooling) and runs the checks those kinds warrant. Pass --all to run everything.
#
# Lesson (2026-07-24): every real defect that session was caught by a gate (a
# --check, a validator, reproducibility, an independent audit) — none by re-reading
# prose. Run this first; narrative confidence is not a gate.
#
# Read-only: it runs validators, it does NOT regenerate. To fix a staleness
# failure, run python3 scripts/generate/context_map.py.
#
# Needs pydantic + PyYAML (+ jsonschema for the attestation checks); install them
# individually (never pip install -r requirements.txt). `batteries:` in
# governance/check-registry.yaml is the one list of dependencies.
#
# Honours GUIDEBOOK_DB_PATH. Prints [PASS]/[FAIL]/[SKIP] per check, runs them ALL
# rather than stopping at the first failure, and exits non-zero if any BLOCKING
# check fails. Advisory and informational failures are reported but do not fail —
# levels are declared in the registry, not here.
#
# NB (L2 baseline lesson): a [FAIL] here may be PRE-EXISTING owner-gated debt on
# main, not your change. Before assuming you broke it, confirm the delta — e.g.
# run the same check in a throwaway `git worktree add /tmp/base origin/main` and
# diff. test_db_integrity was red on main as of 2026-08-01 (see
# references/tooling-register.md §4) but passes as of 2026-08-14 — re-verify
# against the live repo rather than trusting either date.
#
# Usage:
#     scripts/preflight.sh                      # gate what you changed vs origin/main
#     scripts/preflight.sh --all                # every registered check
#     scripts/preflight.sh --base HEAD~3        # diff against something else
#     scripts/preflight.sh --explain            # show why each check ran or didn't
#     scripts/preflight.sh --battery schema     # one battery
#   Any further flags are passed straight through to run_checks.py.

set -uo pipefail
cd "$(dirname "$0")/.."

BASE="origin/main"
ARGS=()
MODE_ALL=0
USER_KINDS=0

while [ $# -gt 0 ]; do
  case "$1" in
    --base)  BASE="$2"; shift 2 ;;
    --all)   MODE_ALL=1; shift ;;
    -h|--help)
      awk 'NR > 1 && /^#/ { print; next } NR > 1 { exit }' "$0" | sed 's/^# \{0,1\}//'
      exit 0 ;;
    # An explicit --kinds means the caller has chosen the work kinds themselves,
    # so appending --changed-from would hand run_checks.py two contradictory
    # sources of truth. It refuses that combination (deliberately — silently
    # discarding one of them is how a real diff came to report "0 changed
    # files"), which would have made `preflight.sh --kinds X` permanently exit 2.
    --kinds) USER_KINDS=1; ARGS+=("$1"); shift ;;
    *)       ARGS+=("$1"); shift ;;
  esac
done

if ! python3 -c "import yaml" 2>/dev/null; then
  echo "preflight: PyYAML is required (see batteries: in governance/check-registry.yaml)" >&2
  exit 2
fi

# The registry selftest runs first: it verifies every registered script still
# exists on disk, so a rename that skipped its caller sweep surfaces here rather
# than as a check that has silently stopped running.
echo "===== preflight: registry selftest ====="
python3 scripts/run_checks.py --selftest || exit 1
echo

# --base reaches run_checks.py in EVERY mode: it is the `@BASE@` the changeset-scoped checks
# (research_tooling_separation, the attestation checks) diff against. In --all and --kinds mode
# nothing else carried it, so a check diffed origin/main whatever base you named.
if ! git rev-parse --verify --quiet "$BASE" >/dev/null; then
  echo "preflight: base ref '$BASE' not found; fetching..." >&2
  git fetch origin main --quiet 2>/dev/null || true
  if ! git rev-parse --verify --quiet "$BASE" >/dev/null; then
    echo "PREFLIGHT: NOT RUN — base ref '$BASE' does not exist (a run that names a base it cannot read is not a gate)"
    exit 2
  fi
fi
if [ "$MODE_ALL" -eq 1 ]; then
  python3 scripts/run_checks.py --all --base "$BASE" ${ARGS[@]+"${ARGS[@]}"}
elif [ "$USER_KINDS" -eq 1 ]; then
  python3 scripts/run_checks.py --base "$BASE" ${ARGS[@]+"${ARGS[@]}"}
else
  python3 scripts/run_checks.py --changed-from "$BASE" ${ARGS[@]+"${ARGS[@]}"}
fi
status=$?

echo
if [ "$status" -eq 0 ]; then
  echo "PREFLIGHT: PASS — safe to push."
  echo "  (gated on your diff — run 'scripts/preflight.sh --all' for the full battery.)"
elif [ "$status" -eq 2 ]; then
  # run_checks.py exits 2 when it could not run the selection (an unknown --battery or --level, a
  # selection that matched no check): nothing was gated, so neither PASS nor a list of failures fits.
  echo "PREFLIGHT: NOT RUN — run_checks.py refused the selection (exit 2); read its message above."
else
  echo "PREFLIGHT: FAIL — fix the blocking failures above before pushing."
  echo "  (stale context map? run: python3 scripts/generate/context_map.py)"
fi
exit "$status"
