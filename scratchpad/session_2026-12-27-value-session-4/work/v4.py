"""Stair riser height (71): ties of the figures that will state the answer. Resumable: v4_ids.json."""
src = open("scratchpad/session_2026-12-27-value-session-4/work/v1.py").read().split("DIR = [")[0].replace('Run("v1_ids")', 'Run("v4_ids")')
exec(src)
STRAIN = "The Irish guidance says that high risers strain the knees and hips on the way down, and gives its heights with people who walk with difficulty in mind"
for k in ("MOB", "d450", "A-STABLE"):
    for e in (5430, 8836): tie(e, k, "REF-01018", None, STRAIN)
for k in ("BLIND", "b210", "A-NOSIGHT"):
    tie(5430, k, "REF-01139", None, "The criteria from Québec give a height for steps with people who have a visual impairment in mind")
    tie(11116, k, "REF-01270", "synshandicappede", "The section on stairs says that its advice is above all for people with a physical impairment who use no aid and for people with a visual impairment")
r.end()
