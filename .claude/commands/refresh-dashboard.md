---
description: Bring the owner's research coverage dashboard up to date with main
---

The owner reads research coverage and the state of each pipeline stage on a private artifact (owner, 2026-12-25):
https://claude.ai/artifact/XZ3DoyTg9VL2gNe6bfXjRP (this file is the one home of that link).

Its page cannot read GitHub, so it is only as current as the last session that ran this. Run it after anything has
merged to `main`, from a branch that holds `main`'s copy of `scripts/generate/coverage_dashboard*`.

1. Build from `main` (the script reads the database and governance files as committed at `origin/main`, never the working
   copy), into a folder outside the repository:

   ```
   git fetch -q origin main && bash .claude/hooks/ensure-deps.sh
   python3 scripts/generate/coverage_dashboard_build.py --out <scratchpad>/dashboard
   (cd <scratchpad>/dashboard && find . -type f | sed 's|^\./||' | sort | xargs sha256sum)
   ```

2. With the artifact tools, read the live version of the artifact at the link above and the list of its files with
   their sha256.
3. Republish it from the build, on that version, naming **only the files whose sha256 differs** (each served at the path
   printed above) and removing any live file the build no longer wrote. Create no second artifact and change no sharing.
   If nothing differs, publish nothing.
4. Say which commit of `main` the page now shows.

If the artifact tools are not in the session, or the publish is refused, say so and carry on: nothing else depends on it.
