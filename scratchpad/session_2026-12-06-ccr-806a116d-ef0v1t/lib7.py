import subprocess,re
STEM="session_2026-12-06-ccr-806a116d-ef0v1t"
ids={}
def ex(key,ref,par,val,unit,claim,loc,jur,setting,comp,sec,para,bt,reason,icf="d465",need="A-REACH",idn="MOB"):
    cmd=["python3","scripts/db.py","add-extraction","--ref-id",ref,"--parameter-id",str(par),"--identity",idn,"--icf",icf,"--needs",need,"--lens-basis","context","--lens-basis-text",bt,"--lens-basis-reason",reason,"--claim-type","numerical","--claimed-value",val,"--claimed-unit",unit,"--claim-text",claim,"--source-section",loc,"--jurisdiction",jur,"--setting",setting,"--extraction-method","full-read","--extraction-status","preliminary","--figure-role","claim","--comparator",comp,"--relation","none","--locator-scheme","section","--loc-section",sec,"--session",STEM]
    if para: cmd+=["--loc-paragraph",para]
    r=subprocess.run(cmd,capture_output=True,text=True); o=r.stdout+r.stderr
    m=re.search(r'"extraction_id": (\d+)',o); ids[key]=m.group(1) if m else None
    print(key,ref,par,val,unit,"->",ids[key] or o[-300:].replace("\n"," "))
def rel(f,t,quote,notes="The gradient is stated with the length it holds for; the figure holds only under that length."):
    r=subprocess.run(["python3","scripts/db.py","relate-extraction","--from",str(ids[f]),"--relation","condition_on","--to-extraction",str(ids[t]),"--stated","named","--quote",quote,"--notes",notes,"--session",STEM],capture_output=True,text=True)
    print("rel",f,t,r.returncode,(r.stdout+r.stderr)[-150:].replace("\n"," ") if r.returncode else "")
EFF="a limit on the length of one run bears on sustained effort, the reason parameter 12's direction rationale gives"
