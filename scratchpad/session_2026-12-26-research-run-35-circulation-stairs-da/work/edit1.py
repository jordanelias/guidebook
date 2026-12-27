"""The rows files as the second readers' faults change them (one edit a fault). Run once; the lines it writes are what load.py then loads."""
import re
W="/home/user/guidebook/scratchpad/session_2026-12-26-research-run-35-circulation-stairs-da/work/"
T={x:open(W+f"rows_{x}.txt",encoding="utf8").read() for x in "ABCDE"}
def blk(f,tag): 
    m=re.search(rf"(?ms)^@{tag} .*?(?=\n\s*\n@|\Z)",T[f]); assert m,(f,tag); return m
def ed(f,tag,*pairs):
    m=blk(f,tag); s=m[0]
    for a,b in pairs: assert a in s,(tag,a); s=s.replace(a,b)
    T[f]=T[f][:m.start()]+s+T[f][m.end():]
def rm(f,tag): m=blk(f,tag); T[f]=T[f][:m.start()]+T[f][m.end():].lstrip("\n")
ed("A","a19",("{C}\n","{C}\nL NDV - A-STIMULUS § c § uden for mange stimuli § Too many stimuli are what the calm place is to keep out § REF-01270\n"))
ed("A","b24",("{W}\n","{V}\n{D}\n{C}\n"))
ed("A","b26",("R {own}","R {fi}"),("{V}\n","{V}\nH a guide line in the middle or at the back of the walking part § med risiko for at mobility stokken svinger ud i cyklisten § unnamed § unnamed\n"))
ed("A","b29",("L MOB d465 A-REACH § n § Personer med fysisk funktionsnedsættelse\n",""))
rm("A","b37"); rm("B","d19")
ed("B","c29",("{V}\n{F}\n","{V}\nL - - A-STABLE § c § skridsikre § A paving that does not slip gives a steady footing § REF-01270\n"))
ed("B","c30",("{V}\n{F}\n","{V}\nL - - A-STABLE § c § glat § A slippery paving gives no steady footing § REF-01270\n"))
for t in ("c35","c36","c37"): ed("B",t,("the handbook lays down no contrast of its own","the handbook lays down no contrast of its own and proposes a tolerance of 5 up or down on the light reflectance values"))
ed("B","c38",("S T048 q","S T:chances q"))
ed("B","d3",("@d3 48 5.7.1","@d3a 48 5.7.1"),("S T026 q § Vibration for døvblinde ved signal for grønt\n",""),("L DEAFBLIND b230 A-TACTILE § n § Vibration for døvblinde\n",""))
T["B"]+="\n@d3b 48 5.7.1\nQ Tryk for blinde og taktilt signal med pilottone. Vibration for døvblinde ved signal for grønt.\nC signalled junctions; advice, not a rule\nR {own}\nS T026 q § Vibration for døvblinde ved signal for grønt\nL DEAFBLIND b230 A-TACTILE § n § Vibration for døvblinde\nE Push button for blind people and tactile signal with a locator tone. Vibration for deafblind people at the green signal.\n"
ed("B","d15",("advice, not a rule","advice, not a rule, though the section notes that part of its list is required by the order on the use of road markings"),("{D}\n","L DEAFBLIND b230 A-NOSOUND § c § nedsat hørelse, herunder døvblinde § The section names people who see badly and also hear badly; a light answers without a sound § REF-01270\n"))
ed("B","d38",("{W}\n","{W}\nL - d450 - § c § dårligt gående § The next sentence names people who walk badly, who may feel unsafe there § REF-01270\n"))
ed("B","d41",("R {own}","R {fi}"),("stærkt svagsynede\nE","stærkt svagsynede\nH a marked crossing § de har svært ved at orientere sig i forhold til de kørende § unnamed § unnamed\nE"))
ed("C","e2",("behind the post of the stop; where","behind the post of the stop; at a stop with a bus platform only if passage along the platform is to be possible; where"))
m=blk("C","e15")[0]; ed("C","e15",("C transport terminals;","C transport terminals; screens where much changing information is given;"))
ed("C","f2",("C ramps and stairs on public ways, but not in terminals","C ramps and stairs on public ways; marking and right angle are asked where there is no room outside the walking line; not in terminals"))
ed("C","f22",("C stairs outdoors on public ways; as far as possible;","C stairs outdoors on public ways; the straight run as far as possible;"))
ed("C","f25",("@f25 74","@f25a 74"),("S P32 r § 60 to 70 § cm § between § § the lower rail, for children and short persons\n",""),("L LPA d445 A-SIZE § n § lave personer\n",""))
T["C"]+="\n"+blk("C","f25a")[0].replace("@f25a","@f25b").replace("S P32 r § 80 to 90 § cm § between § § the upper rail","S P32 r § 60 to 70 § cm § between § § the lower rail, for children and short persons").replace("{W}\n","{W}\nL LPA d445 A-SIZE § n § lave personer\n")+"\n"
ed("C","g7",("77 5.14.1","77 5.14"))
ed("C","h8",("{C}","L ID b164 A-STIMULUS § c § personer med kognitiv funktionsnedsættelse § The sentence before says that the needs of these people are to be met § REF-01270\nL DEM - - § c § personer med kognitiv funktionsnedsættelse § Section 4.3 counts people with dementia among them § REF-01270\nL AUT - - § c § personer med kognitiv funktionsnedsættelse § Section 4.3 counts people on the autism spectrum among them § REF-01270"))
ed("C","h18",("R f §","R c §"),("which the handbook sums up","to which the handbook refers; its rules hold for products traded from 28 June 2025"))
ed("C","h33",("L BLIND b210 A-NOSIGHT § n § synshandicappede\n",""),("C planting in streets and squares","C planting in streets and squares; the same scents can help people with a visual impairment to find the way"))
ed("C","h34",("L ID b164 A-PLAIN","L ID b164 -"))
ed("C","h36",("{V}","L BLIND b210 A-NOSIGHT § c § blindestokke § White canes get stuck in hedges and branches hang at eye level § REF-01270"))
ed("C","k2",("wider by how many people pass","even and slip-resistant paving; the width depends on the amount of traffic in the place"))
ed("C","k3",("C temporary ways past road works","C temporary asphalt ramps at kerb upstands, on temporary ways past road works"))
for t,a,b in (("s1","§ grænset gangbane","§ følbart af- grænset gangbane"),("s2","§ grænset gangbane","§ synligt af- grænset gangbane"),("s6","§ grænset","§ følbart af- grænset"),("s7","§ grænset","§ synligt af- grænset"),("s8","§ grænset","§ følbart af- grænset"),("s9","§ grænset","§ synligt af- grænset"),("s13","§ hedsfelt","§ opmærksom- hedsfelt"),("s15","§ hedsfelt","§ opmærksom- hedsfelt"),("s18","§ hedsfelt","§ opmærksom- hedsfelt"),("s21","§ ring før","§ følbar marke- ring før"),("s22","§ hedsfelt","§ opmærksom- hedsfelt"),("s25","§ hedsfelt","§ opmærksom- hedsfelt"),("s27","§ hedsfelt","§ opmærksom- hedsfelt"),("s30","§ vende","§ retningsgi- vende"),("s34","§ keret","§ stillads mar- keret"),("t1","S T:buscross q § kelsti","S T:buscross q § krydsning af cy- kelsti"),("t2","S T:buscross q § kelsti","S T:buscross q § krydsning af cy- kelsti"),("t3","S T:shunt q § kelshunt","S T:shunt q § krydsning af cy- kelshunt")): ed("D",t,(a,b))
ed("E","u5",("§ fo § cane","§ fo § nd"))
ed("E","u7",("not square and slopes; in Malmö 85 % kept","not square and slopes, with a new direction field whose bars lie along the way of walking; the results spread widely; in Malmö 85 % of 13 people kept"))
ed("E","u9",("S T048","S T:street")); ed("E","v25",("S T048","S T:street")); ed("E","w11",("S T048","S T:street"),("{VB}\n","{VB}\nL DEAFBLIND b230 - § c § funktionsnedsættelse yderligere ud over synet § The list that follows names reduced hearing beside one element\nL ID b164 - § c § funktionsnedsættelse yderligere ud over synet § The list that follows names cognitive impairments beside three elements\n"))
ed("E","v7",("@v7 53","@v7a 53"),("S T217 q § Hvis der findes naturlige ledelinjer, vil det være bedre at udnytte dem\n",""),("{VB}\n","{VB}\nH few guide lines § hvorved billedet kan blive rodet og for- virre personerne med synshandicap § unnamed § unnamed\n"))
T["E"]+="\n@v7b 53 4.3.1\nQ Hvis der findes naturlige ledelinjer, vil det|designede ledelinjer.\nC {r}\nR {sq}\nS T217 q § Hvis der findes naturlige ledelinjer\n{VB}\nE If there are natural guide lines, it will be better to make use of them than to lay designed guide lines.\n"
ed("E","w2",("{VB}\n","{VB}\nL - b250–b279 - § c § nedsat følelse i fødderne § Paving to be felt by the feet does not reach these people\n"))
ed("E","w4",("R {bu}","R c § ca § REF-01072 § Færdselsarealer for alle – Universelt design og tilgængelighed (Vejdirektoratet 2017) § su § nd"))
ed("E","w10",("S T322","S T:inform"))
for x,s in T.items(): open(W+f"rows_{x}.txt","w",encoding="utf8").write(s.rstrip("\n")+"\n")
