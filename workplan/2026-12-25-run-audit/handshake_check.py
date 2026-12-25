#!/usr/bin/env python3
"""The handshake between the two passes of the audit, checked.

    python3 workplan/2026-12-25-run-audit/handshake_check.py

handshake.json:
  {"root_causes": [{"id": "RC-1", "title": "..", "topdown": ["T-1"], "causes": ["A-1", "B-9"],
                    "plan": ["P-1"]},                      # or "no_change": "why"
                   ...],
   "reassigned": {"GAP-000": "RC-2"}}                      # optional: an item the passes put wrongly

Fails unless every bottom-up cause and no-change group sits under exactly one root cause, every item
of the collation (and of pass C's new items) is thereby covered, every top-down cause is answered,
and every plan part named exists in PLAN.md and every part of PLAN.md is named.
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def check(items, passes, topdown_ids, handshake, plan_text):
    """(problems, item -> root cause). Pure."""
    problems, groups = [], {}
    for p in passes:
        for g in p.get("causes", []) + p.get("no_change", []):
            groups[g["key"]] = g["items"]
    roots = handshake["root_causes"]
    used = Counter(k for r in roots for k in r.get("causes", []))
    problems += [f"group {k} is under {used[k]} root causes" for k in groups if used[k] != 1]
    problems += [f"unknown group {k}" for k in used if k not in groups]
    owner = {i: r["id"] for r in roots for k in r.get("causes", []) for i in groups.get(k, [])}
    for item, root in handshake.get("reassigned", {}).items():
        if item not in items or root not in {r["id"] for r in roots}:
            problems.append(f"reassigned {item} -> {root}: unknown item or root cause")
        owner[item] = root
    problems += [f"item {i} is covered by no root cause" for i in sorted(items - set(owner))]
    answered = {t for r in roots for t in r.get("topdown", [])}
    problems += [f"top-down cause {t} is answered nowhere" for t in sorted(topdown_ids - answered)]
    problems += [f"unknown top-down cause {t}" for t in sorted(answered - topdown_ids)]
    named = {p for r in roots for p in r.get("plan", [])}
    planned = set(re.findall(r"^#{2,3} (P-\d+)\b", plan_text, re.M))
    problems += [f"{p} is named but PLAN.md has no such part" for p in sorted(named - planned)]
    problems += [f"{p} is in PLAN.md but no root cause names it" for p in sorted(planned - named)]
    problems += [f"{r['id']} has neither a plan part nor a reason for no change"
                 for r in roots if not r.get("plan") and not str(r.get("no_change", "")).strip()]
    return problems, owner


def main():
    text = lambda name: (HERE / name).read_text(encoding="utf-8")
    items = {json.loads(line)["id"] for line in text("derived/items.jsonl").splitlines()}
    passes = [json.loads(text(f"passes/bottomup_{n}.json")) for n in ("open", "closed", "findings")]
    items |= {n["id"] for p in passes for n in p.get("new_items", [])}
    topdown_ids = set(re.findall(r"^#{1,4} .*?\b(T-\d+)\b", text("passes/topdown.md"), re.M))
    problems, owner = check(items, passes, topdown_ids, json.loads(text("handshake.json")), text("PLAN.md"))
    for p in problems[:40]:
        print("PROBLEM", p)
    print(f"EXAMINED: {len(items)} items, {len(topdown_ids)} top-down causes; "
          f"{len(set(owner) & items)} items covered; {len(problems)} problems")
    return 1 if problems or not items or not topdown_ids else 0


if __name__ == "__main__":
    sys.exit(main())
