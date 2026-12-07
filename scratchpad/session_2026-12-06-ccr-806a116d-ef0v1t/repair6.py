import subprocess,re
STEM="session_2026-12-06-ccr-806a116d-ef0v1t"
def run(*a):
    r=subprocess.run(["python3","scripts/db.py",*a,"--session",STEM],capture_output=True,text=True); o=r.stdout+r.stderr
    print("OK " if r.returncode==0 else "REF",a[0],a[1:4],"" if r.returncode==0 else o[-230:].replace("\n"," "))
Q="De förpliktande bestämmelserna i MBL och tillgänglighetsförordningen har här samlats i rutor med mörkad bakgrund."
for f in (293,303):
    run("relate-extraction","--from",str(f),"--relation","derived_from","--to-extraction","80","--input-role","base","--stated","named","--quote",Q,"--cross-source","REF-01047 reproduces decree 241/2017 2 § 2 mom. in its shaded boxes; REF-01017 holds the decree itself, so the rows are one constraint, not two (OR-19, presume an echo).","--notes","Echo of REF-01017 row 80.")
bt={282:"pente en long",284:"longueur maximale",286:"longueur maximale",288:"longueur maximale",289:"longueur maximale",293:"En ramp",303:"rampens lutning"}
for e,t in bt.items():
    run("add-lens-link","--extraction-id",str(e),"--needs","A-EFFORT","--basis","context","--basis-text",t,"--basis-reason","parameter 3's direction rationale ties a steeper gradient to sustained effort; the paired run or rise row already carries A-EFFORT")
run("add-extraction","--ref-id","REF-01047","--parameter-id","5","--identity","MOB","--icf","d465","--needs","A-REACH","--lens-basis","context","--lens-basis-text","vändutrymme","--lens-basis-reason","the clause states a turning space, so moving around using equipment","--claim-type","numerical","--claimed-value","1500","--claimed-unit","mm","--claim-text","ska det i tamburen och köket i bostäder som är avsedda för serviceboende eller för stödboende för personer med nedsatt rörelse- eller funktionsförmåga finnas ett vändutrymme motsvarande en cirkel med en diameter på minst 1 500 millimeter.","--source-section","Tillgänglighetsförordningen 6 §, 3 mom.","--jurisdiction","FI","--setting","hall and kitchen of a service or supported dwelling","--extraction-method","full-read","--extraction-status","preliminary","--figure-role","claim","--comparator",">=","--relation","none","--locator-scheme","section","--loc-section","6 §","--loc-paragraph","3 mom.")
