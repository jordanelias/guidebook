#!/usr/bin/env bash
# Make the check suite runnable before a session forms any belief about repo health.
#
# WHY A HOOK AND NOT PROSE, which is this settings file's own stated rationale: an agent
# must CHOOSE to read prose, and attention degrades as context fills. A hook fires on
# every session regardless of what anyone read or remembers.
#
# WHAT IT PREVENTS: without pydantic the whole governance battery fails on untouched
# main (measured 2026-08-25; re-run run_checks.py to see today's figure). A session
# without pydantic sees a red repository it did not break, and CLAUDE.md tells it to
# reproduce a red check before assuming it is theirs. That advice INVERTS here: the
# reproduction succeeds, on main, and the wrong conclusion is available.
#
# THE DEPENDENCY LIST HAS ONE HOME: governance/check-registry.yaml, whose `batteries:`
# block declares `deps:` per battery (rule 5: point, do not copy); fall back to a literal
# list only if it cannot be parsed. PyYAML, which reads that file, is assumed present.
# Packages are installed one at a time, so one that fails does not take the others with it.
#
# CI calls this too, so CI and a session install the same list.
#
# Exits 0 in a session. A dependency installer must never be the thing that stops a
# session starting -- offline, no pip, no network are all survivable; the checks stay red
# and say why. In GitHub Actions a missing package fails the step: there, most checks
# that would miss it are advisory, and an advisory red is read by nobody.

cd "${CLAUDE_PROJECT_DIR:-.}" 2>/dev/null || true

# git holds the database packed: unpack it.
python3 scripts/dbcore.py --unpack >&2 || true

DEPS=$(python3 - <<'PY' 2>/dev/null
try:
    import yaml
    d = yaml.safe_load(open("governance/check-registry.yaml"))
    out = set()
    for b in (d.get("batteries") or {}).values():
        for dep in (b or {}).get("deps") or []:
            out.add(str(dep).strip())
    print(" ".join(sorted(out)))
except Exception:
    pass
PY
)
# Fallback only if the registry could not be read. Keep in step with it if it is ever used.
[ -z "$DEPS" ] && DEPS="pydantic jsonschema"

MISSING=""
for d in $DEPS; do
  python3 -c "import $d" 2>/dev/null || MISSING="$MISSING $d"
done
[ -z "$MISSING" ] && exit 0

echo "[ensure-deps] missing:$MISSING — installing (the check batteries declare them)" >&2
for d in $MISSING; do pip install -q "$d" 2>&1 | tail -1 >&2 || true; done

STILL=""
for d in $DEPS; do python3 -c "import $d" 2>/dev/null || STILL="$STILL $d"; done
if [ -z "$STILL" ]; then
  echo "[ensure-deps] ready" >&2
else
  echo "[ensure-deps] STILL MISSING:$STILL. Blocking checks will fail and it is NOT your change." >&2
  [ -n "${GITHUB_ACTIONS:-}" ] && exit 1
fi
exit 0
