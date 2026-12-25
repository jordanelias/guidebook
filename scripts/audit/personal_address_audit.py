#!/usr/bin/env python3
"""Fail when the changeset adds a committer's personal e-mail address to a file.

The repository is public. The addresses to look for are read from git's own commit
metadata, so no file, command or session ever has to type one, and nothing here
prints one. Machine addresses (noreply, Claude's, hosts with no public domain) are
not looked for. What is matched is the part before the "@", which also catches the
full address.

  --base REF   compare against the merge base of REF and HEAD (default origin/main)
  --redact     replace the matches in changed files under transcripts/ and
               scratchpad/ (session logs only; other files are edited by hand)
"""
import argparse
import re
import subprocess
import sys

REDACTABLE = ("transcripts/", "scratchpad/")
MASK = "[address redacted]"


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True,
                          errors="replace", check=True).stdout


def personal_local_parts(addresses):
    found = set()
    for address in addresses:
        local, _, domain = address.lower().partition("@")
        machine = ("noreply" in address.lower() or local.startswith("claude")
                   or "." not in domain or domain.endswith(".local"))
        if not machine:
            found.add(local)
    return found


def address_pattern(parts):
    return re.compile(
        r"(?:%s)(?:@[a-z0-9.-]+\.[a-z]{2,})?" % "|".join(map(re.escape, sorted(parts))),
        re.IGNORECASE)


def added_lines(diff):
    """(path, text) for every line a zero-context diff adds."""
    path = None
    for line in diff.split("\n"):
        if line.startswith("+++ "):
            path = line[6:] if line.startswith("+++ b/") else None
        elif line.startswith("+") and path:
            yield path, line[1:]


def lines_matching(lines, pattern):
    hits = {}
    for path, text in lines:
        if pattern.search(text):
            hits[path] = hits.get(path, 0) + 1
    return hits


def redact_file(path, pattern):
    opts = dict(encoding="utf-8", errors="surrogateescape", newline="")
    with open(path, **opts) as f:
        text = f.read()
    with open(path, "w", **opts) as f:
        f.write(pattern.sub(MASK, text))


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--base", default="origin/main")
    ap.add_argument("--redact", action="store_true")
    args = ap.parse_args()

    parts = personal_local_parts(git("log", args.base, "HEAD", "--format=%ae%n%ce").splitlines())
    if not parts:
        print("EXAMINED: 0")
        print("FAIL: git history holds no personal address to look for (shallow clone?)")
        return 1
    pattern = address_pattern(parts)
    since = git("merge-base", args.base, "HEAD").strip()
    lines = list(added_lines(git("diff", "--unified=0", "--no-color", "--no-ext-diff",
                                 "--no-textconv", since, "--")))
    hits = lines_matching(lines, pattern)

    if args.redact:
        top = git("rev-parse", "--show-toplevel").strip()
        for path in [p for p in hits if p.startswith(REDACTABLE)]:
            redact_file(f"{top}/{path}", pattern)
            print(f"redacted: {path}")
            del hits[path]

    print(f"EXAMINED: {len(lines)}")
    for path, n in sorted(hits.items()):
        print(f"FAIL: {path}: {n} added line(s) hold a committer's personal address")
    if hits:
        print("Session logs: run this script with --redact. Other files: remove the address.")
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main())
