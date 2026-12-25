#!/usr/bin/env python3
"""The two decisions of scripts/stranded_branches.py, on plain values."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from stranded_branches import candidates, stranded  # noqa: E402

CLOSED = [("moved", 1, "a", "2026-01-01"), ("still", 2, "b", "2026-01-01"), ("reused", 3, "c", "2026-01-01"),
          ("reused", 9, "d", "2026-01-02"), ("abandoned", 4, "e", None), ("busy", 5, "f", "2026-01-01")]
TIPS = {"moved": "a2", "still": "b", "reused": "d", "abandoned": "e2", "busy": "f2", "no-pr": "g"}

CASES = [
    ("only a branch past its newest merged PR, with none open, is a candidate",
     candidates(TIPS, CLOSED, {"busy"}) == [("moved", 1)]),
    ("work outside the session logs counts",
     stranded({"ahead_by": 3, "files": [{"filename": "transcripts/x"}, {"filename": "references/y.md"}]}) == 3),
    ("session logs alone do not", stranded({"ahead_by": 2, "files": [{"filename": "scratchpad/s/c.jsonl"}]}) == 0),
    ("a diff too long to read is reported",
     stranded({"ahead_by": 7, "files": [{"filename": "transcripts/x"}] * 300}) == 7),
]
for name, ok in CASES:
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}")
print(f"EXAMINED: {len(CASES)}")
sys.exit(0 if all(ok for _, ok in CASES) else 1)
