import subprocess,re,sys
STEM="session_2026-12-06-ccr-806a116d-ef0v1t"
def run(*a):
    r=subprocess.run(["python3","scripts/db.py",*a,"--session",STEM],capture_output=True,text=True); o=r.stdout+r.stderr
    ok=r.returncode==0
    print(("OK  " if ok else "REF "),a[0],a[1:5] if len(a)>4 else a[1:], "" if ok else o[-230:].replace("\n"," "))
    return o
# F3 relations
for f,t in ((255,259),(256,260),(257,261),(258,262)):
    run("relate-extraction","--from",str(f),"--relation","condition_on","--to-extraction",str(t),"--notes","The gradient limit is stated together with the run length it holds for (RRU Titre IV art. 5 §1); the figure holds only under that run length.")
# F7 lens
mob="personne à mobilité réduite"
for e in (255,256,257,258,259,260,261,262,266,267,268):
    run("add-lens-link","--extraction-id",str(e),"--identity","MOB","--basis","named_in_text","--basis-text",mob)
for e in (259,260,261,262):
    run("add-lens-link","--extraction-id",str(e),"--needs","A-EFFORT","--basis","context","--basis-text","longueur maximum d’un tenant","--basis-reason","a limit on the length of one run of a ramp bears on sustained effort, the reason parameter 12's direction rationale gives")
run("add-lens-link","--extraction-id","270","--identity","MOB","--basis","named_in_text","--basis-text","une personne en chaise roulante")
run("add-lens-link","--extraction-id","271","--identity","MOB","--basis","named_in_text","--basis-text","personnes à mobilité réduite, se déplaçant avec des cannes, obèses")
run("add-lens-link","--extraction-id","275","--identity","BLIND","--basis","named_in_text","--basis-text","視覺障礙者")
for l in (303,304,305):
    run("retire-lens-link","--link-id",str(l),"--reason","The clause 204.2.3 is a protruding-object rule that names people with visual impairment in its own text; the wheelchair-user links were a default that its wording does not support.")
