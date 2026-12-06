import subprocess,re
STEM="session_2026-12-06-ccr-806a116d-ef0v1t"
def run(*a):
    r=subprocess.run(["python3","scripts/db.py",*a,"--session",STEM],capture_output=True,text=True); o=r.stdout+r.stderr
    ok=r.returncode==0
    m=re.search(r'"(?:extraction_id|observation_id|candidate_id|gap_id)": "?([A-Za-z0-9-]+)',o)
    print(("OK  " if ok else "REF "),a[0],a[1:4],(m.group(1) if (ok and m) else ""),"" if ok else o[-260:].replace("\n"," "))
    return o
q={255:("L’inclinaison de la rampe est de maximum 5 % pour une longueur maximale de 10 m.",259),
   256:("maximum 7 % pour une longueur maximum d’un tenant de 5 m ;",260),
   257:("maximum 8 % pour une longueur maximum d’un tenant de 2 m ;",261),
   258:("maximum 12 % pour une longueur maximum d’un tenant de 0,50 m.",262)}
for f,(quote,t) in q.items():
    run("relate-extraction","--from",str(f),"--relation","condition_on","--to-extraction",str(t),"--quote",quote,"--notes","The gradient limit is stated with the run length it holds for (RRU Titre IV art. 5 §1); the figure holds only under that run length.")
M=["MOB"]
def ex(ref,par,val,unit,claim,loc,jur,setting,comp,locs,bt,need="A-REACH",reason="the clause states a clearance or width, so moving around using equipment"):
    return run("add-extraction","--ref-id",ref,"--parameter-id",str(par),"--identity","MOB","--icf","d465","--needs",need,"--lens-basis","context","--lens-basis-text",bt,"--lens-basis-reason",reason,"--claim-type","numerical","--claimed-value",val,"--claimed-unit",unit,"--claim-text",claim,"--source-section",loc,"--jurisdiction",jur,"--setting",setting,"--extraction-method","full-read","--extraction-status","preliminary","--figure-role","claim","--comparator",comp,"--relation","none",*locs)
S=lambda a:["--locator-scheme","section","--loc-section",a]
T="REF-01045"
ex(T,13,"75","cm","206.3.2 中間平台：坡道每高差75公分，應設置長度150公分以上且坡度不得大於1/50之平台","無障礙設施設計規範 206.3.2","TW","rise between intermediate landings on a ramp","<=",S("206.3.2"),"每高差75公分",need="A-EFFORT",reason="a landing at each stated rise gives rest on a ramp; the clause names no group, so the wheelchair default is by context")
ex(T,3,"1:10","rise:run ratio","超過5公分未達20公分者 超過3公分未達5公分者 坡度 1/10 1/5","無障礙設施設計規範 表206.2.3","TW","ramp where the level difference is over 5 cm and under 20 cm (relaxation of the 1/12 limit)","<=",S("表206.2.3"),"坡度")
ex(T,3,"1:5","rise:run ratio","超過5公分未達20公分者 超過3公分未達5公分者 坡度 1/10 1/5","無障礙設施設計規範 表206.2.3","TW","ramp where the level difference is over 3 cm and under 5 cm (relaxation of the 1/12 limit)","<=",S("表206.2.3"),"坡度")
ex(T,9,"80","cm","另橫向拉門、折疊門開啟後之淨寬度不得小於80公分","無障礙設施設計規範 205.2.3","TW","sliding and folding indoor doors, clear width once open",">=",S("205.2.3"),"淨寬度")
ex("REF-00078",4,"1.20","m","pour les constructions de la catégorie II, la largeur minimum du couloir de 1,20 m est requise","SIA 500 interprétations A08 (ch. 3.7)","CH","corridor in category II buildings, in front of a lift",">=",S("A08")+["--loc-note","interpretation of SIA 500:2009 clause 3.7"],"largeur minimum du couloir")
ex("REF-01044",4,"1.20","m","les couloirs peuvent être réduits à un minimum de 1,20 m de largeur","RRU Titre IV, art. 9","BE","corridor stretch without crossing or turning, at most 15 m long and visible along its length",">=",S("Article 9"),"largeur")
# observations
obs=[("REF-01044","largeur","FR","Article 9, PDF page 12","Les couloirs ont au minimum 1,50 m de largeur.","TERM-002","the source's word for the width of a corridor"),
("REF-01044","libre passage","FR","Article 6 §1, PDF page 10","Au moins une porte d’entrée assure un libre passage de minimum 0,95 m.","TERM-021","the source's word for the clear opening of a door"),
("REF-01044","résistance à l’ouverture","FR","Article 10, PDF page 13","la résistance à l’ouverture doit être de 3 kilos (30 N) maximum","TERM-005","the source's word for the force to open a door"),
("REF-01044","aire de rotation","FR","Article 11 §2 4°, PDF page 14","le palier a une aire de rotation de minimum 1,50 m de diamètre","TERM-003","defined at art. 2 2° as the surface for pivoting a wheelchair, the quantity TERM-003 names"),
("REF-01045","走廊寬度","ZH","204.2.2, PDF page 9","204.2.2 室內通路走廊寬度：室內通路走廊寬度不得小於120公分","TERM-002","the source's word for the width of an indoor corridor"),
("REF-01045","迴轉空間","ZH","204.2.4, PDF page 10","應設置直徑150公分以上之迴轉空間","TERM-003","the source's word for the turning space of a wheelchair"),
("REF-01045","淨高度","ZH","204.2.3, PDF page 9","204.2.3 室內通路走廊突出物限制：室內通路走廊淨高度不得小於190公分","TERM-061","the source's word for the vertical clear height of a corridor"),
("REF-00078","Largeur des portes","FR","A01, PDF page 3","Largeur des portes","TERM-021","the interpretation's heading for door width")]
for ref,sf,lang,loc,quote,term,why in obs:
    o=run("observe-term","--ref-id",ref,"--surface-form",sf,"--language",lang,"--locator",loc,"--context-quote",quote)
    m=re.search(r'"observation_id": (\d+)',o)
    if m: run("adjudicate-term","--observation-id",m.group(1),"--outcome","NAMES-EXISTING","--term-id",term,"--rationale","The phrase is "+why+"; figures it governs are written to the parameter of "+term+".")
o=run("observe-term","--ref-id","REF-01045","--surface-form","門框間之距離","--language","ZH","--locator","205.2.3, PDF page 11","--context-quote","門框間之距離不得小於90公分")
m=re.search(r'"observation_id": (\d+)',o)
if m: run("adjudicate-term","--observation-id",m.group(1),"--outcome","DEFERRED","--rationale","The phrase is the distance between door frames, which may or may not be the clear opening that TERM-021 names; the same sentence gives 淨寬度 (clear width) separately for sliding doors. Not decided here.")
