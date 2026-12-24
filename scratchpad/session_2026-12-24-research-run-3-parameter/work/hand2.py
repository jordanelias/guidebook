"""Hand fix of two word forms (see the issue alias-of-rejudged-observation)."""
import sys; sys.argv=['x']; src=open('scratchpad/session_2026-12-24-research-run-3-parameter/work/hand.py').read(); exec(src[:src.index('D = "Critic')])
K="alias-of-rejudged-observation"; Y="Critic, pass 24: in REF-01126 the word names the slope of a path, not of a ramp"
n=c.execute("select notes from term_aliases where form_id=2584").fetchone()[0]
fix(K,"term_aliases","form_id",2584,"observation_id",410,"Second occurrence in the same source, so that two rows do not stand for one place")
fix(K,"term_aliases","form_id",2584,"notes",n.replace("observation 359, REF-01126 at 'Kriterienkatalog HMG 1, U 2, S. 159'","observation 410, REF-01126 at 'Kriterienkatalog HMG 3, U 2, S. 179'"),"Follows the pointer")
fix(K,"term_aliases","form_id",2541,"term_id","TERM-199",Y)
fix(K,"term_aliases","form_id",2541,"alias_type","SYNONYM",Y+"; for a path the word is the plain name")
fix("resolution-pointer-stays","search_candidates","candidate_id",395,"resolved_ref_id",None,"The candidate is not the one the source was admitted from; the pointer outlived the change of disposition")
c.commit()
