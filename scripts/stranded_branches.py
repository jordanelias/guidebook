#!/usr/bin/env python3
"""List commits on a branch that its merged pull request did not include.

A commit pushed after a pull request merged reaches main only if someone opens another one, and nothing
says so: owner answers sat unread that way for weeks. Read by /orient. Needs `gh`; prints what it could
not check, and exits 2 when it could not list at all, so silence never stands for "none".
"""
import json
import subprocess
import sys

EXHAUST = ("transcripts/", "scratchpad/")
FILE_CAP = 300  # the compare endpoint lists no more; a fuller diff is reported without reading it


def candidates(branches, closed, open_heads):
    """[(branch, pr_number)] whose tip differs from the head of its newest merged PR and that has no open PR.
    `branches` is {name: tip_sha}; `closed` is [(head_ref, number, head_sha, merged_at)]."""
    merged = {}
    for ref, number, sha, merged_at in closed:
        if merged_at and number > merged.get(ref, (0, None))[0]:
            merged[ref] = (number, sha)
    return sorted((b, merged[b][0]) for b, tip in branches.items()
                  if b in merged and b not in open_heads and tip != merged[b][1])


def stranded(compare):
    """How many commits are ahead of main, or 0 when all they changed is session logs."""
    files = [f["filename"] for f in compare.get("files", [])]
    real = len(files) >= FILE_CAP or any(not f.startswith(EXHAUST) for f in files)
    return compare["ahead_by"] if real else 0


def api(path):
    done = subprocess.run(["gh", "api", f"repos/{{owner}}/{{repo}}/{path}"], capture_output=True, text=True)
    if done.returncode:
        raise RuntimeError(f"{path}: {done.stderr.strip()[:200]}")
    return json.loads(done.stdout)


def pages(path):
    """Every page, asked for by number: `gh --paginate` can stop after the first without saying so."""
    out, page = [], 1
    while True:
        got = api(f"{path}{'&' if '?' in path else '?'}per_page=100&page={page}")
        out += got
        if len(got) < 100:
            return out
        page += 1


def main():
    try:
        branches = {b["name"]: b["commit"]["sha"] for b in pages("branches")}
        closed = [(p["head"]["ref"], p["number"], p["head"]["sha"], p["merged_at"])
                  for p in pages("pulls?state=closed")]
        open_heads = {p["head"]["ref"] for p in pages("pulls?state=open")}
    except (RuntimeError, OSError) as exc:
        print(f"COULD NOT CHECK for stranded commits: {exc}")
        return 2
    todo = candidates(branches, closed, open_heads)
    for branch, number in todo:
        try:
            n = stranded(api(f"compare/main...{branch}"))
        except RuntimeError as exc:
            print(f"COULD NOT CHECK {branch}: {exc}")
            continue
        if n:
            print(f"STRANDED {branch}: {n} commit(s) not on main, not in merged PR #{number}")
    print(f"EXAMINED: {len(branches)} branches, {len(closed)} closed pull requests, "
          f"{len(todo)} branch(es) that moved past their merged one")
    return 0


if __name__ == "__main__":
    sys.exit(main())
