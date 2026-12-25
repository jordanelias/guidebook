"""One-time edit after the last reading (again_1, again_2), as fix1.py."""
import sys, os, runpy
src = open(os.path.dirname(os.path.abspath(__file__)) + "/fix1.py").read(); __file__ = os.path.abspath(__file__)
exec(src[:src.index("t, q, p =")])
RX = "; some relaxation may be accepted in conservation areas and near listed buildings, after talks with local groups of vision impaired people, never to red (section 1.5.4)"
t, u, p, v = "rows_t", "rows_u", "rows_p", "rows_v"
ed(t, "offd", ("whole off-street railway platform;", "whole off-street railway, underground or tram platform;"))
ed(t, "gpcol", ("§ guidance path surface §", f"§ guidance path surface{RX} §"))
ed(p, "cal", ("role=claim", "role=claim echo=guidelines_for_autism-friendly_buildings"))
ed(u, "rail", ("as the case may be §", "as the case may be; where a long stretch is raised, only at the main crossing points and not along its full length §"))
ed(u, "cordc", ("§ corduroy surface §", f"§ corduroy surface{RX} §"))
ed(u, "lozc", ("light rail platforms §", f"light rail platforms{RX} §"))
ed(u, "ladc", ("walking and cycling §", f"walking and cycling{RX} §"))
ed(u, "offc", ("tram platforms §", f"tram platforms{RX} §"))
ed(u, "high", ("people on foot and cyclists §", "people on foot and cyclists; where it cannot be avoided, shared use may be right if well designed and where very few people walk §"))
ed(u, "inl", ("§ guidance path surface §", "§ guidance path surface; wherever possible, and where not, the surface is laid into the cover §"))
ed(u, "clear", ("removed by, for example, the repair|sited", "Hazards should be|sited"), ("; the sentence runs on from the page before", ""))
ed(v, "ents", ("buildings in general", "buildings, for less noise; from a review of design for autistic people, not tested here"), ("T462:", "N:ents:"))
