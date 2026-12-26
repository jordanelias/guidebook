"""One new term and the phrases of the three sources; each alias type judged on its own line. Resumable: term2_ids.json; term_ids.json for load.py."""
from lib import *
CTX = json.load(open(W + "/ctx.json")); r = Run("term2_ids"); E, H, B = ("E", "REF-01242"), ("H", "REF-01243"), ("B", "REF-01244")
A = [(E, "e1", "hearing loops", "TERM-006", "SYNONYM", "The hearing loop, in the plural."),
 (E, "e2", "assistive listening systems", "TERM-399", "SYNONYM", "The term itself."),
 (E, "e6", "Auracast™ audio streaming", "TERM-399", "NARROWER", "One kind of listening system: sound sent by Bluetooth to the hearing aids of many people."),
 (E, "e1", "telecoil feature", "TERM-006", "-", "The coil in the hearing aid that receives a loop; a part of the aid and not of the building."),
 (E, "e3", "consult with hard of hearing organisations", "TERM-322", "NARROWER", "Planning together with the people concerned, here with one group's organisations."),
 (H, "h4", "hearing loop systems", "TERM-006", "SYNONYM", "The hearing loop."),
 (H, "h6", "SNR", "TERM-374", "SYNONYM", "The usual abbreviation of signal-to-noise ratio, spelled out in the introduction."),
 (H, "h8", "distance", "TERM-396", "BROADER", "Any distance; here that between the person who speaks and the listener."),
 (H, "h10", "electromagnetic interference", "TERM-398", "BROADER", "Disturbance of any device by a field; here of the telecoil of a hearing aid."),
 (B, "b1", "target–background contrast", "TERM-011", "BROADER", "Contrast of any thing with what is behind it, on a scale the article does not define; the term is a difference of reflectance values."),
 (B, "b3", "contrast between the top of the step and the riser", "TERM-536", "SYNONYM", "The upright face of a step against the tread."),
 (B, "b10", "coarse texture pattern on the ground plane", "TERM-153", "NARROWER", "A pattern on the floor; the term holds walls, grilles and fabrics too."),
 (B, "b6", "far-window lighting", "TERM-161", "-", "The name of a setting of the test: a light box in the place of a window; not daylight.")]
def obs(s, tag, ph):
    _, q, loc = CTX[s[0]][tag]
    if ph not in q: raise SystemExit(f"{ph} not in {tag}: {q}")
    return r(f"{s[0]} {tag} {ph}.obs", "observe-term", "--ref-id", s[1], "--surface-form", ph, "--language", "EN", "--locator", loc, "--context-quote", q)
r("w322", "amend-term", "--term-id", "TERM-322", "--field", "definition", "--replacement", "That the people who will live in a home or use a building, or their organisations, plan it together with its designer.", "--reason", "Held of homes only; two sources (REF-01072, REF-01242) say it of public ways and venues, and speak of the organisations of disabled people.")
o0 = obs(B, "b7", "recog- nized ramps and steps")
if o0: r("rec0.adj", "adjudicate-term", "--observation-id", o0["observation_id"], "--outcome", "NOT-OURS", "--rationale", "A clause of the results, broken over a line; the thing itself is named in the abstract as the visibility of ramps and steps.")
o = r("B vis.obs", "observe-term", "--ref-id", "REF-01244", "--surface-form", "visibility of ramps and steps", "--language", "EN", "--locator", "Abstract, p. 288", "--context-quote", "The empirical results provide insight into factors affecting the visibility of ramps and steps for people with low vision.")
if o:
    n = r("recog", "add-term", "--from-observation", o["observation_id"], "--canonical-en", "visibility of ramps and steps", "--rationale", "The terms held are the ramp, the stair, the height between two levels and the marks on them; none says whether a person who sees badly makes out a step or ramp ahead.", "--definition", "Whether a person who sees badly tells a step or a ramp ahead from level ground, and one from the other.", "--domain", "circulation", "--attestation", "other_source", "--distinct-from", "TERM-089", "--distinct-from", "TERM-198", "--distinct-from", "TERM-381", "--distinct-from", "TERM-093")
    if n: r("recog.d", "decline-parameter", "--term-id", n["term_id"], "--reason", "What a person makes out, not a quantity a building can be given."); json.dump({"recog": n["term_id"]}, open(W + "/term_ids.json", "w"))
for s, tag, ph, term, ty, why in A:
    o = obs(s, tag, ph)
    if o and r(f"{tag} {ph}.adj", "adjudicate-term", "--observation-id", o["observation_id"], "--outcome", "NAMES-EXISTING" if ty != "-" else "NOT-OURS", *(["--term-id", term] if ty != "-" else []), "--rationale", why) and ty != "-":
        r(f"{tag} {ph}.al", "add-alias", "--term-id", term, "--observation-id", o["observation_id"], "--alias-type", ty, "--attestation", "other_source")
r.end()
