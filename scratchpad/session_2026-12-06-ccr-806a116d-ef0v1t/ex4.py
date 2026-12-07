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
g=[("g5","5","cm/m","10","Lorsqu’une pente en long est nécessaire, elle est idéalement inférieure ou égale à 5 centimètres par mètre pour une longueur maximale de 10 mètres.","<="),
   ("g7","7","%","5","7 % maximum pour une longueur maximale de 5 mètres","<="),
   ("g8","8","%","2","8 % maximum pour une longueur maximale de 2 mètres","<="),
   ("g12","12","%","0.5","12 % maximum pour une longueur maximale de 50 centimètres","<="),
   ("g30","30","%","0.3","30 % maximum pour une longueur maximale de 30 centimètres","<=")]
for k,v,u,run,q,c in g:
    ex(k,W,3,v,u,q,"RGB art. 415/1, 3°","BE",b+("; ideal slope" if k=="g5" else "; exceptional slope tolerated only where a gentler one is technically impossible"),c,"Article 415/1","3°","personnes à mobilité réduite",rw)
    ex("r"+k[1:],W,12,run,"m",q,"RGB art. 415/1, 3°","BE",b+" (maximum length of the slope)",'<=',"Article 415/1","3°","longueur maximale",rw+"; a limit on the length of one run bears on sustained effort",icf="d445",need="A-EFFORT")
ex("door",W,9,"85","cm","Toutes les portes extérieures et intérieures des locaux présentent un libre passage de 85 centimètres minimum.","RGB art. 415/2","BE","all exterior and interior doors of rooms",">=","Article 415/2","1er alinéa","libre passage","the clause states a clear passage width, so moving around using equipment")
ex("route",W,4,"120","cm","la largeur minimale est de 120 centimètres","RGB art. 415/1, 1°","BE",b,">=","Article 415/1","1°","largeur minimale","the clause states a route width, so moving around using equipment")
ex("turn",W,5,"1.5","m","Les sas, les couloirs et les dégagements présentent une aire de rotation de 1,5 mètre minimum hors débattement de porte éventuel.","RGB art. 415/2","BE","lobbies, corridors and clearances",">=","Article 415/2","3e alinéa","aire de rotation","the clause states a rotation area, so moving around using equipment")
ex("head",W,11,"2.2","m","sur une hauteur minimale de 2,2 mètres mesurée à partir du sol","RGB art. 415/16, 1°","BE","pavements and public spaces serving the buildings",">=","Article 415/16","1°","hauteur minimale","the clause states an unobstructed height over the route",need="A-REACH",idn="BLIND",icf="d4602")
# Finnish
rf="the guidance implements accessibility rules for persons with reduced mobility or function and the clause governs a ramp, so moving around using equipment"
fb="outdoor connecting route and its ramp"
ex("f5",F,3,"5","%","En ramp får ha en lutning på högst fem procent.","Tillgänglighetsförordningen 2 §, 2 mom.","FI",fb,"<=","2 §","2 mom.","högst fem procent",rf,vaw="högst fem procent")
ex("f8",F,3,"8","%","Om höjdskillnaden är högst 1 000 millimeter får rampens lutning dock vara högst åtta procent.","Tillgänglighetsförordningen 2 §, 2 mom.","FI",fb+"; only where the height difference is at most 1 000 mm","<=","2 §","2 mom.","högst åtta procent",rf)
ex("frise",F,13,"500","mm","I detta fall får en sammanhängande ramp ha en höjdskillnad på högst 500 millimeter","Tillgänglighetsförordningen 2 §, 2 mom.","FI",fb+" at the 8 % gradient","<=","2 §","2 mom.","höjdskillnad på högst",rf+"; the rise of one continuous ramp between landings",icf="d445",need="A-EFFORT")
ex("froute",F,4,"1200","mm","förbindelseled som är minst 1 200 millimeter bred","Tillgänglighetsförordningen 2 §, 1 mom.","FI","connecting route to a building",">=","2 §","1 mom.","minst 1 200 millimeter bred","the clause states a route width, so moving around using equipment")
ex("fd850",F,9,"850","mm","ska vara minst 850 millimeter","Tillgänglighetsförordningen 4 §, 1 mom.","FI","doors and openings on connecting routes inside buildings, doors from stairwell to dwellings",">=","4 §","1 mom.","fria bredden","the clause states a clear door width, so moving around using equipment")
ex("fd800",F,9,"800","mm","ska vara minst  800 millimeter".replace("  "," "),"Tillgänglighetsförordningen 4 §, 2 mom.","FI","doors to rooms in non-residential buildings and dwelling rooms",">=","4 §","2 mom.","fria bredden","the clause states a clear door width, so moving around using equipment")
ex("fturn",F,5,"1500","mm","ett vändutrymme motsvarande en cirkel med en diameter på minst 1 500 millimeter","Tillgänglighetsförordningen 5 §, 2 mom.","FI","interior connecting route narrower than 1 500 mm, at intervals of at most 15 m",">=","5 §","2 mom.","vändutrymme","the clause states a turning space, so moving around using equipment")
ex("fturn13",F,5,"1300","mm","ett vändutrymme motsvarande en cirkel med en diameter på minst 1 300 millimeter","Tillgänglighetsförordningen 6 §, 2 mom.","FI","hall and kitchen of a dwelling in a building that also needs a lift",">=","6 §","2 mom.","vändutrymme","the clause states a turning space, so moving around using equipment")
print(ids)
