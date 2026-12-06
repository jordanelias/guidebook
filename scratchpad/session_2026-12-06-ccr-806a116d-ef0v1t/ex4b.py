import subprocess,re
STEM="session_2026-12-06-ccr-806a116d-ef0v1t"
ids={}
def ex(key,ref,par,val,unit,claim,loc,jur,setting,comp,sec,para,bt,reason,icf="d465",need="A-REACH",vaw=None,idn="MOB"):
    cmd=["python3","scripts/db.py","add-extraction","--ref-id",ref,"--parameter-id",str(par),"--identity",idn,"--icf",icf,"--needs",need,"--lens-basis","context","--lens-basis-text",bt,"--lens-basis-reason",reason,"--claim-type","numerical","--claimed-value",val,"--claimed-unit",unit,"--claim-text",claim,"--source-section",loc,"--jurisdiction",jur,"--setting",setting,"--extraction-method","full-read","--extraction-status","preliminary","--figure-role","claim","--comparator",comp,"--relation","none","--locator-scheme","section","--loc-section",sec,"--session",STEM]
    if para: cmd+=["--loc-paragraph",para]
    if vaw: cmd+=["--value-as-written",vaw]
    r=subprocess.run(cmd,capture_output=True,text=True); o=r.stdout+r.stderr
    m=re.search(r'"extraction_id": (\d+)',o); ids[key]=m.group(1) if m else None
    print(key,val,unit,"->",ids[key] or o[-300:].replace("\n"," "))
W="REF-01046"; F="REF-01047"
rw="the chapter regulates access for persons with reduced mobility and a ramp's gradient governs moving around using equipment"
b="path of access from street or car park to a building open to the public"
for k,run,u,q,vaw in (("r12","50","cm","12 % maximum pour une longueur maximale de 50 centimètres",None),("r30","30","cm","30 % maximum pour une longueur maximale de 30 centimètres",None)):
    ex(k,W,12,run,u,q,"RGB art. 415/1, 3°","BE",b+" (maximum length of the slope)","<=","Article 415/1","3°","longueur maximale",rw+"; a limit on the length of one run bears on sustained effort",icf="d445",need="A-EFFORT",vaw=vaw)
ex("head",W,11,"2.2","m","sur une hauteur minimale de 2,2 mètres mesurée à partir du sol","RGB art. 415/16, 1°","BE","pavements and public spaces serving the buildings",">=","Article 415/16","1°","hauteur minimale","the clause states an unobstructed height over a walking route in a chapter on persons with reduced mobility",icf="d450")
ex("f8",F,3,"8","%","Om höjdskillnaden är högst 1 000 millimeter får rampens lutning dock vara högst åtta procent.","Tillgänglighetsförordningen 2 §, 2 mom.","FI","outdoor connecting route and its ramp; only where the height difference is at most 1 000 mm","<=","2 §","2 mom.","högst åtta procent","the guidance implements accessibility rules for persons with reduced mobility or function and the clause governs a ramp, so moving around using equipment",vaw="högst åtta procent")
