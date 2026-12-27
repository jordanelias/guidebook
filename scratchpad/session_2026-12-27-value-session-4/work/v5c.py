"""Findings on headroom, treads and risers: the held source that joins each to its group. Resumable: v5c_ids.json."""
exec(open("scratchpad/session_2026-12-27-value-session-4/work/v1.py").read().split("DIR = [")[0].replace('Run("v1_ids")', 'Run("v5c_ids")'))
for e, ref, ks in ((11241, "REF-01139", ("BLIND", "b210", "A-NOSIGHT")), (6870, "REF-00992", ("MOB", "d450", "A-STABLE")), (9721, "REF-01018", ("MOB", "d450", "A-STABLE")), (10183, "REF-01018", ("MOB", "d450", "A-STABLE")), (7208, "REF-00992", ("MOB", "d450", "A-STABLE", "BLIND", "b210")), (6705, "REF-01270", ("MOB", "d450", "A-EFFORT"))):
    for k in ks: tie(e, k, ref)
r.end()
