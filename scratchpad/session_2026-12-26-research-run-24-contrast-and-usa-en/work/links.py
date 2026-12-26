"""Links that stood on context though the study tested the very people: given that basis. Resumable: links_ids.json."""
from lib import *
r = Run("links_ids")
W1 = "spinal cord injury participants propelling their own manual wheelchairs"; B1 = "participants with a vision impairment"
for rows, codes, t in (((7710, 7712, 7784, 7785, 7786), (("--identity", "MOB"), ("--icf", "d465"), ("--needs", "A-EFFORT")), W1), ((7686, 7687), (("--identity", "BLIND"), ("--icf", "b210")), B1)):
    for i in rows:
        for f, c in codes: r(f"{i}.{c}", "add-lens-link", "--extraction-id", i, f, c, "--basis", "study_participants", "--basis-text", t)
r.end()
