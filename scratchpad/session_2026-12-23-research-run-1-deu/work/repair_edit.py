"""Edit terms.py and rows.py once for what the independent critic sustained; prints the extraction ids to retire."""
import json,re,sys
W='/home/user/guidebook/scratchpad/session_2026-12-23-research-run-1-deu/work/'
rid={v['id']:k for k,v in json.load(open(W+'row_ids.json')).items() if 'id' in v}
s=open(W+'rows.py').read(); old=s; retire=[]
def line(i):
    ref,tgt,val,comp,setting=rid[i].split('|',4)
    ls=[l for l in s.split('\n') if json.dumps(setting,ensure_ascii=False) in l and '"%s"'%val in l]
    assert len(ls)==1,(i,len(ls)); return ls[0]
for i in (459,460,461,464,468,469,470,471,478,479,480,484,485,510,511,528,534,546,547,548,549):
    l=line(i); assert l.startswith(' (A,5,'),l[:40]; s=s.replace(l,l.replace(' (A,5,',' (A,"@move",',1)); retire.append(i)
l=line(527); n=l.replace('N,"0.26","m",">",','"framework","größer als 0,26 m",None,None,').replace('role="condition"','trigger=1'); assert n!=l; s=s.replace(l,n); retire.append(527)
for i in (612,613,614,600):
    l=line(i); n=re.sub(r',\s*rel=\(.*?\)\s*(?=[,)])','',l)
    n=n.rstrip(); assert n.endswith(')),') ,n[-40:]
    n=n[:-3]+',echo="%s")),'%('DIN 4109' if i in(612,613) else 'DIN 18041')
    if i in (614,600): n=n[:-3]+',contested=1)),'
    n=n.replace('(as','(as'); s=s.replace(l,n); retire.append(i)
retire.append(609)
s=s.rstrip()+'''
X += [
 # ================= added after the independent critic
 (A,"@kneed",N,"30","cm",">=","Abb. 2: Überlagerung von Stell- und Bewegungsflächen bei Unterfahrbarkeit von Ausstattungselementen (Maße in cm): ≥30","break rooms: depth rolled under furniture, overlapping the movement space",["wc"],"Fig. 2: Overlap of furniture and movement spaces where furnishings can be rolled under (dimensions in cm): ≥30",dict(needs=["A-REACH"],draw=21,para="(8)")),
 (A,"@kneed",N,"30","cm",">=","Abb. 2: Überlagerung von Stell- und Bewegungsflächen bei Unterfahrbarkeit von Ausstattungselementen (Maße in cm): ≥30","canteens: depth rolled under furniture, overlapping the movement space",["wc"],"Fig. 2: Overlap of furniture and movement spaces where furnishings can be rolled under (dimensions in cm): ≥30",dict(needs=["A-REACH"],draw=26,para="(11)")),
 (A,"@reachh",N,"0.85","m","=","Dabei muss die Not-Auf-Taste in einer Höhe von 0,85 m und mindestens 2,50 m vor der aufschlagenden Tür und 1,50 m in Gegenrichtung angebracht sein.","emergency-open button of a door on an escape route, where the door has electric unlocking because the force limits cannot be kept",["wc"],"The emergency-open button must then be fitted at a height of 0.85 m and at least 2.50 m in front of the opening door and 1.50 m in the opposite direction.",dict(needs=["A-REACH"])),
 (D,"V:TERM-049",Q,"keine geschlossenen Schränke, sondern offene Regale für die Akten vorsehen",None,None,"so sollte man keine geschlossenen Schränke, sondern offene Regale für die Akten vorsehen.","office of a hard-of-hearing employee where files take up the walls that would carry absorbent material; perforated cupboard fronts with absorbent filling are the alternative",["dm"],"one should provide open shelves for the files, not closed cupboards.",dict(needs=["A-NOSOUND"])),
 (D,"V:floorc",Q,"dass die auf harten Böden häufigen Störgeräusche auf Teppich nicht oder nur sehr stark vermindert entstehen",None,None,"dass die auf harten Böden häufigen Störgeräusche auf Teppich nicht oder nur sehr stark vermindert entstehen, so dass der Raum auf diese Weise ruhiger wird.","office of a hard-of-hearing employee; the guide says carpet absorbs less sound than is commonly thought",["dm"],"that the disturbing noises frequent on hard floors do not arise on carpet, or only in much reduced form, so that the room becomes quieter in this way.",dict(needs=["A-NOSOUND"])),
 (D,"V:visitsig",Q,"Eine Blitzleuchte kann man mit einem Bewegungsmelder (oder einer Kontakt-Fußmatte) koppeln",None,None,"Eine Blitzleuchte kann man mit einem Bewegungsmelder (oder einer Kontakt-Fußmatte) koppeln und damit das Eintreten von Personen signalisieren.","office of a hard-of-hearing employee, for people entering; flash lamps for calls and faxes are named too",["dp"],"A flash light can be linked to a motion sensor (or a contact floor mat) and so signal that people are entering.",dict(needs=["A-NOSOUND"])),
 (D,"V:TERM-150",Q,"dass er näher am Fenster liegt, als alle anderen Sitzplätze",None,None,"sollte der Sitzplatz einer hörgeschädigten Person in einem Besprechungsraum so angeordnet werden, dass er näher am Fenster liegt, als alle anderen Sitzplätze, weil die guthörenden Besprechungsteilnehmer leichter auf das Absehen verzichten können als schwerhörende Personen.","meeting room, for lipreading by natural daylight; elsewhere the guide asks for a round or oval table and the back to the window",["dp"],"the seat of a person with a hearing impairment in a meeting room should be placed nearer the window than all other seats, because participants with good hearing can more easily do without lipreading than people who are hard of hearing.",dict(needs=["A-NOSOUND"])),
 (D,"V:quietside",Q,"ein anderer – der Lärmquelle abgewandter – Raum",None,None,"Auch sollte die Lage des Büroraumes im Gebäude geprüft und ggf. für einen Mitarbeiter mit Hörschädigung ein anderer – der Lärmquelle abgewandter – Raum gewählt werden.","office building exposed to outside noise",["dmh"],"The position of the office in the building should also be checked and, where appropriate, another room, facing away from the noise source, chosen for an employee with a hearing impairment.",dict(needs=["A-NOSOUND"])),
 (D,"V:quietside",Q,"keine Türen in den Trennwänden zu Nachbarräumen",None,None,"Auch sollte der Büroraum nur über die Flurtür erschlossen sein, aber keine Türen in den Trennwänden zu Nachbarräumen aufweisen.","office of a hard-of-hearing employee",["dgh"],"The office should also be entered only by the corridor door and have no doors in the partitions to neighbouring rooms.",dict(needs=["A-NOSOUND"])),
 (C,"V:daylight",Q,"natürliches Licht unter Umständen als zu hell empfunden",None,None,"Neben künstlichen Lichtquellen wird aber auch natürliches Licht unter Umständen als zu hell empfunden. Direkte Sonneneinstrahlung sollte entsprechend vermieden werden.","classrooms; stands against the wish of other respondents for natural light where possible",["aut"],"Besides artificial light sources, however, natural light too is in some circumstances felt to be too bright. Direct sunlight should accordingly be avoided.",dict(needs=["A-STIMULUS"])),
 (C,"V:lightchange",Q,"den starken Wechsel unterschiedlicher Lichtverhältnisse als belastend",None,None,"Wiederum andere finden eher den starken Wechsel unterschiedlicher Lichtverhältnisse als belastend und wünschen sich, dass dies vermieden wird.","schools; said by some respondents, where others object to brightness itself",["aut"],"Others again find rather the strong change between different lighting conditions a strain and want it avoided.",dict(needs=["A-STIMULUS"])),
 (C,"V:daylight",Q,"sowohl gegen zu helles als auch gegen diffuses Licht",None,None,"Schließlich gibt es auch manche Befragte, die sich sowohl gegen zu helles als auch gegen diffuses Licht wenden.","schools; said of light in general, natural and artificial, so that indirect or diffuse light does not suit every respondent",["aut"],"Finally, there are also some respondents who object both to light that is too bright and to diffuse light.",dict(needs=["A-STIMULUS"])),
]
WHO.update({"dmh": ("DEAF", ["b230"], "Mitarbeiter mit Hörschädigung"), "dgh": ("DEAF", ["b230"], "Hörgeschädigte")})
'''
open(W+'rows.py','w').write(s)
t=open(W+'terms.py').read()
t=t[:t.rstrip().rfind(']')]+''' # ---- added after the independent critic
 ("move", A, "freie Bewegungsfläche", "Anhang A1.7 (3)", "eine freie Bewegungsfläche sowie eine seitliche", "NEW-P", "movement space",
  dict(definition="Clear floor space in which a person, with the mobility aid they use, transfers to a seat, operates or passes a door, or meets another person, as its length or its width.", domain="circulation", kind="length", kq="ist eine Bewegungsfläche von mindestens 1,50 m x 1,50 m erforderlich", kc="Anhang A1.2 (5)",
       distinct=["TERM-003", "TERM-113", "TERM-142"], why="The rule uses the phrase for spaces to transfer, to open a door and to pass, and speaks of turning (Wendemöglichkeit) apart. TERM-003 is the space for a turn on the spot, TERM-113 the clearance beside a door handle, TERM-142 space beyond the usual allowance.")),
 ("lightchange", C, "Wechsel unterschiedlicher Lichtverhältnisse", "S. 125 (Barriere 24)", "den starken Wechsel unterschiedlicher Lichtverhältnisse als belastend", "NEW-V", "change between lighting conditions",
  dict(definition="Difference in brightness or kind of light met in passing from one place or moment to another.", domain="lighting", decline="No figure is stated.", why="Some respondents object to the change and not to the brightness; no held term names it.")),
 ("visitsig", D, "Blitzleuchte", "S. 14", "Eine Blitzleuchte kann", "NEW-V", "visual signal of a visitor or call",
  dict(definition="A light that shows a person that someone is entering, at the door or calling.", domain="communication", decline="An element, not a quantity; no figure is stated.", distinct=["TERM-013"], why="TERM-013 is the visual alarm for fire; this signal is for everyday information.")),
 ("quietside", D, "der Lärmquelle abgewandter", "S. 9", "ein anderer – der Lärmquelle abgewandter – Raum", "NEW-V", "room position away from noise",
  dict(definition="Where a room lies and which rooms it opens to, chosen so that less noise reaches it.", domain="acoustic", decline="A layout decision, not a quantity.", distinct=["TERM-145", "TERM-148"], why="The guide asks for another room or for no connecting door, not for a better wall or vent.")),
]
'''
open(W+'terms.py','w').write(t)
json.dump(retire,open(W+'repair_retire.json','w')); print(len(retire),retire)
