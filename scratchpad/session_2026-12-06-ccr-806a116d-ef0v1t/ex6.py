import subprocess,re
STEM="session_2026-12-06-ccr-806a116d-ef0v1t"
ids={}
R="REF-01048"
def ex(key,par,val,unit,claim,loc,sec,para,setting,comp,bt,reason,icf="d465",need="A-REACH",idn="MOB"):
    cmd=["python3","scripts/db.py","add-extraction","--ref-id",R,"--parameter-id",str(par),"--identity",idn,"--icf",icf,"--needs",need,"--lens-basis","context","--lens-basis-text",bt,"--lens-basis-reason",reason,"--claim-type","numerical","--claimed-value",val,"--claimed-unit",unit,"--claim-text",claim,"--source-section",loc,"--jurisdiction","CA","--setting",setting,"--extraction-method","full-read","--extraction-status","preliminary","--figure-role","claim","--comparator",comp,"--relation","none","--locator-scheme","section","--loc-section",sec,"--session",STEM]
    if para: cmd+=["--loc-paragraph",para]
    r=subprocess.run(cmd,capture_output=True,text=True); o=r.stdout+r.stderr
    m=re.search(r'"extraction_id": (\d+)',o); ids[key]=m.group(1) if m else None
    print(key,val,unit,"->",ids[key] or o[-300:].replace("\n"," "))
S="the guide reproduces a Quebec Construction Code rule on a barrier-free route, which governs moving around using equipment"
G="Guide RBQ 2022, art. 3.8.3.5"
ex("g12",3,"1:12","rise:run ratio","b) une pente d’au plus 1 : 12",G+" 1)b)","3.8.3.5","1)b)","ramp on a barrier-free path of travel","<=","pente",S)
ex("g20",3,"1:20","rise:run ratio","ayant une pente supérieure à 1 : 20 doivent être conçus comme des rampes",G+" 6)","3.8.3.5","6)","floor or outdoor walk on a barrier-free path; a slope steeper than 1:20 must be designed as a ramp","<=","pente",S)
ex("run9",12,"9","m","i) à des intervalles d’au plus 9 m en longueur",G+" 1)d)","3.8.3.5","1)d)","ramp: a landing of at least 1200 mm length at intervals of at most 9 m of length","<=","intervalles",S+"; a limit on the length of one run bears on sustained effort",icf="d465",need="A-EFFORT")
ex("land",5,"1500","mm","c) un palier d’au moins 1500 sur 1500 mm au haut et au bas",G+" 1)c)","3.8.3.5","1)c)","landing at top, bottom and intermediate levels of a ramp leading to a door",">=","palier",S)
ex("walk",4,"1100","mm","b) une largeur d’au moins 1100 mm","Guide RBQ 2022, art. 3.8.3.3 1)b)","3.8.3.3","1)b)","exterior walk forming part of a barrier-free path of travel",">=","largeur",S)
ex("route",4,"920","mm","a) avoir une largeur libre d’au moins 920 mm","Guide RBQ 2022, art. 3.8.3.2 1)a)","3.8.3.2","1)a)","barrier-free path of travel",">=","largeur libre",S)
ex("turn",5,"1500","mm","une aire de manœuvre d’au moins 1500 mm de diamètre de chaque côté de toute porte","Guide RBQ 2022, art. 3.8.3.2 1)b)","3.8.3.2","1)b)","each side of any door giving access to a suite of art. 3.8.2.12 (circle)",">=","aire de manœuvre",S)
ex("door",9,"800","mm","une largeur libre d’au moins 800 mm lorsque la porte est ouverte","Guide RBQ 2022, art. 3.8.3.6 2)","3.8.3.6","2)","door opening on a barrier-free path of travel, measured with the door open",">=","largeur libre",S)
F="the clause limits the push needed to open a door, which is hand and arm use"
ex("f38",6,"38","N","a) d’au plus 38 N pour les portes battantes donnant sur l’extérieur","Guide RBQ 2022, art. 3.8.3.6 8)a)","3.8.3.6","8)a)","exterior swing door on a barrier-free path, once unlocked","<=","poussée",F,icf="d445",need="A-EFFORT")
ex("f22i",6,"22","N","b) d’au plus 22 N pour les portes battantes intérieures","Guide RBQ 2022, art. 3.8.3.6 8)b)","3.8.3.6","8)b)","interior swing door on a barrier-free path, once unlocked","<=","poussée",F,icf="d445",need="A-EFFORT")
ex("f22s",6,"22","N","c) d’au plus 22 N pour les portes coulissantes","Guide RBQ 2022, art. 3.8.3.6 8)c)","3.8.3.6","8)c)","sliding door on a barrier-free path, once unlocked","<=","poussée",F,icf="d445",need="A-EFFORT")
ex("head",11,"2300","mm","avoir une hauteur de passage libre d’au moins 2300 mm","Guide RBQ 2022, art. 3.8.3.4 2)c)","3.8.3.4","2)c)","interior parking area: clear height above barrier-free stalls and along access and exit routes",">=","hauteur de passage libre","the clause states an unobstructed vertical clearance over a route",icf="d450")
print(ids)
