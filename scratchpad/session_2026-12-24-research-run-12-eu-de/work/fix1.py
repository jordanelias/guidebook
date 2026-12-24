"""The second readers' corrections (review_part_1 to 4), put into rows_s.txt before the rebuild. Run once: refuses when already applied."""
import re
from quotes import R, S
p = f"{R}/scratchpad/{S}/work/rows_s.txt"; L = [l.split(" § ") for l in open(p, encoding="utf8").read().rstrip("\n").split("\n")]
D = {l[0]: l for l in L}; assert "rchst" not in D, "already applied"
def f(tag, s=None, g=None, t=None, q=None, c=None, o=None, sub=None):
    l = D[tag]
    if c: l[1] = c
    if q: l[2] = q
    if s: l[3] = s
    if g: l[4] = g
    if t: l[5] = t
    if sub:
        assert sub[0] in l[5], (tag, sub); l[5] = l[5].replace(*sub)
    if o:
        if len(l) < 7: l.append(o)
        else: l[6] += " " + o
for t in ("passw", "passb", "passp"): f(t, o="rec")
f("tempalt", "approach, entrance, route, feature or facility closed, blocked or altered for a time in a pandemic or crisis", "W P B", "V:clos:an alternative in accordance with the provisions of this Code must be provided. In addition, signage must be provided to direct users to this alternative")
f("diag", g="W P"); f("alshel", "at least one of the places where people get in and out of cars, taxi shelters included")
f("altgsi", sub=("125=300", "N:tset=300")); f("krt", sub=("125=300", "N:tset=300")); f("alaisle", sub=("97>=4500", "48>=4500"))
f("alband", "kerb at a place where people get in and out of cars, where there is a difference in level")
f("alramp", t="T140:one kerb ramp in accordance with clause 4.5.3; or (ii) two kerb ramps in accordance with clause 4.5.3 where it is a taxi shelter")
f("pkcross", "way from the parking bay for disabled people to the entrance", c="Figure 13, note", t="T332:should not cross vehicular paths, including driveways and spaces where vehicles may be backing out, unless clearly designated as a pedestrian crossing", o="rec")
f("fldrop", sub=("T194", "T090")); f("flwall", t="T450:contrast with the walls in tone and colour, or have skirtings providing a clear distinction between the floor and wall")
f("carpet", t="T137:be securely fixed, have a firm cushion, pad or backing and have any exposed edges fastened to the floor surfaces with trims"); f("grgap", g="W P B")
f("gate", "where turnstiles or gantries are provided, at least one gate or gantry"); f("till", "where checkout lanes are provided, at least one lane")
f("prwhy", "object on a wall beside an accessible route that stands out more than 100 mm, its leading edge 580 mm or more above the floor")
f("bollit", t="T195:be well lit and the light fitting must be positioned in such a manner that will not cause glare")
f("rest", "accessible route of 50 m or more; not the passages of transport stations"); f("walkcov", "outdoor walkway over which a shelter is provided", "SR")
f("alshel", g="SR"); f("hroof", g="SR")
f("walkarm", "seats in a resting area along an accessible route", c="Figure 20, note"); f("walkh", "seats in a resting area along an accessible route, height", c="Figure 20, note")
f("drdet", sub=("T133", "V:safe")); f("visaut", sub=("T133", "V:safe")); f("drsl", "sliding or folding door worked by hand, when fully open"); f("vis", g="VW VD")
f("rband", "ramp with a rise of 15 mm or more and steeper than 1:25, not a kerb ramp; one of two ways, a contrasting band at its top and foot or the whole ramp in a contrasting colour")
X = "; not in residential developments (housing blocks and their shared parts), schools below college, factories, workshops, industrial buildings and workers' dormitories"
f("rsign", "ramp between storeys" + X); f("ssign", "stairs between storeys" + X); f("redge", "open side of a ramp steeper than 1:25, or of its landing, one of three ways")
H = "; not inside a home"; WD = "; not in workers' dormitories"
f("snose", "stairs, slope of the riser backwards" + H)
for t in ("sstrip", "sncol"): f(t, "stairs" + H)
f("swall", "stairs, treads against walls" + H); f("srail", "handrail of a stair, from the pitch line" + H)
f("sralc", "handrail of a stair; not where the landing leads to another way, nor at the blast door of a storey shelter" + H); f("srext", "handrail of a stair" + WD + H)
f("stgsi", "stairs, at the top, the bottom and landings that lead to another way; the distance may be slightly more where the blast door of a storey shelter is in the way" + WD + H); f("stgsc", "paving that warns at the head, foot and landings of stairs" + WD + H)
f("lbut", sub=("T378", "V:fcon")); f("ldest", g="B D"); f("lkey", sub=("T260", "V:lord"))
f("lgrab", "rail in a lift car; it need not run across a vertical control panel where it would hinder upkeep of the panel", sub=("T008", "T134")); f("lgrab", t=D["lgrab"][5].replace("mm;", "mm@top of the rail;"))
f("lmir", "car of a lift for wheelchair users, wall across from the door; not in a lift with doors on opposite sides that serves only two landings"); f("lpan", g="R B D")
f("slhelp", t="T441:provide information or a means to contact the building management, Town Council or the relevant authority")
f("slpark", t="T198:must not obstruct the required clear width of a stairway, pose a hazard for persons with visual impairment using the stairway or adjoining landings, or interfere with the use of handrails")
f("wcall", "each group of toilets in a building; factories, workshops and warehouses need one on every floor with toilets; not bathrooms in homes, guest rooms, hospital wards, nursing homes and workers' living quarters", t="T009:at least one accessible individual washroom in accordance with clause 5.2 must be provided at every toilet cluster")
f("wcsch", "school, with its hostels and halls of residence, that does not have a toilet room for disabled people at every group of toilets; the room must also serve every area of that floor and be signposted from each", o="role=condition")
f("wcamb", t="T009:at least one water closet cubicle for persons with ambulant mobility impairment as described in clause 5.4 must be provided for every four numbers of water closet cubicles or part thereof")
f("wcacr", "shopping centres of 20,000 square metres or more, sports buildings and public pools, theme parks, amusement centres, community and country clubs, major transport terminals, hospitals and clinics; a room with a changing bed, for which a hoist is only recommended", "TB CB", sub=("T058", "T289"))
f("cbed", g="TB CB"); f("choist", g="TB CB"); f("csize", g="TB CB")
f("whook", t="25=1500 mm@upper hook, about; 25=1100 mm@lower hook, about"); f("arail", "rails in a toilet cubicle for people who walk with difficulty, both alike", t=D["arail"][5].replace("400 mm;", "400 mm@from the middle line of the toilet;"))
f("arail2", "L-shaped rail in a toilet cubicle for people who walk with difficulty; a folding rail may be used instead"); f("aspace", "toilet cubicle for people who walk with difficulty with a door that opens outwards, between the toilet and the closed door")
f("ubar", t="87<=800 mm@lower end; 87>=1400 mm@upper end; 105=120 mm@from the wall behind, for which the drawing (Figure 49) says at least 120 mm; N:ubsp<>500 to 650 mm"); f("uflush", g="P H")
f("sfloor", t="48>=900 mm@width; 48>=1500 mm@length", g="TR", q="have a minimum clear floor space of 900 mm by 1500 mm for transfer;")
f("bfloor", "in front of a bath for wheelchair users; a washbasin may take up to 300 mm of it if knees and feet fit under it", q="There must be a clear floor space of at least 900 mm by 1500 mm in front of the bathtub.|under the wash basin.")
f("bslip", g="FS")
f("tdout", t="T192:swing outwards in accordance with clause 5.8.1.2, or be designed as a sliding/folding door"); f("tdlock", t="6<=22 N; T167:operable with one hand and activated by a force of not more than 22 N"); f("tdlock", g="H R")
M = ", measured to the middle of the rail"
f("grh", D["grh"][3] + M); f("grlen", D["grlen"][3] + M); f("grver", "upright rail on the wall beside a toilet for wheelchair users", t="57<>350 to 450 mm@from the front edge of the seat to the middle of the rail; 127>=450 mm")
f("encl", q="Enclosures for bathtubs and showers must not: (a) obstruct controls; (b) interfere with a person transferring from a wheelchair;", t="V:encl:must not: (a) obstruct controls; (b) interfere with a person transferring from a wheelchair")
f("hear", "rooms above 75 square metres for meetings, lessons and shows, and main public counters; not in homes, parks and open spaces, markets, food courts and restaurants, classrooms below university, factories, workshops, industrial buildings, offices and showrooms in warehouses, and workers' dormitories", q="A hearing enhancement system must be provided:|and the like;", t="T399:A hearing enhancement system must be provided")
f("sgcon", t="T378:have colours and tones that contrast with the following background: (i) within the signs; and (ii) with the surrounding or substrate; T139:be glare free")
f("wflush", t="25<>800 to 1100 mm; T167:where it is hand-operated, must be located on the transfer side of the water closet")
f("shrail", sub=("87<>700 to 800 mm@above the shower floor", "N:shh<>700 to 800 mm")); f("bside", t="N:bax>=460 mm"); f("wspring", t="V:spr:have no spring-activated seats")
l = D["tapc"]; l[4] = "HT"; l[5] = "T023:a pressure-equalising valve or an automatic, thermostatically controlled valve"
f("famsep", o="rec", t="T009:family-friendly facilities should not be integrated with accessible individual washrooms"); f("ctle", sub=("T284", "T086"), g="C CD"); f("sgfloor", t="N:tsign=300 mm")
f("famcom", "family toilet joined with one for disabled people, allowed only when existing toilets are altered and in exceptional circumstances", q="For alteration works to existing toilets with exceptional|2300 mm.", o="role=condition")
f("barail2", "upright rail at the tap end of a bath for wheelchair users", t="127>=1200 mm; N:brim<>180 to 280 mm@its lower end"); f("bknee", sub=("47>=230 mm@feet", "47>=230 mm@feet, further depth behind the knee space"))
f("bfl", "at a washbasin for disabled people", t="48>=750 mm@width; 48>=1200 mm@depth, of which at most 480 mm may lie under the washbasin"); f("cntfl", "at a service counter for wheelchair users", t="48>=900 mm@width; 48>=1200 mm@length, of which at most 480 mm may lie under the counter where users face it")
for t in ("acch", "accc"): f(t, "towel, soap and hand-dryer units, litter bins and other accessories in a toilet room for disabled people")
f("hsw", "switches and sockets in homes and in rooms for disabled guests, their middle; not dedicated ones that are not readily accessible, nor kitchen ones for appliances that stay connected")
ONE = "the one bathroom of each home that is laid out to be fitted later for a wheelchair user"
f("hway", "inside a home, from its entrance to " + ONE); f("hbfl", "in front of the door of " + ONE + ", in the middle of the doorway"); f("hblev", "doorway of " + ONE); f("hbway", "in " + ONE + ", from the door to toilet and washbasin")
f("hbwc", "in front of the toilet in " + ONE); f("hbax", "toilet in " + ONE + ", on one side"); f("hbwall", "walls of " + ONE)
f("callh", t="25<>400 to 600 mm"); f("callo", g="T"); f("sgseat", g="W HL"); f("sgsimple", g="C CD")
f("ctl", t="89>=350 mm; 48>=900 mm@beside the control, width; 48>=1200 mm@beside the control, length")
f("hdoor", "entrance door of a home in a block, and of a room for a disabled guest"); f("hdsp", "entrance door of a home in a block, and of a room for a disabled guest")
l = D["pksize"]; l[5] += "; 96>=3600 mm@parallel parking where a car cannot reverse in or the ends are blocked, width"
NEW = """rchst § Figure 5 § 250 min Stretch § lowest reach to the side of a person in a wheelchair who stretches § R § 25>=250 mm
entsg § 3.1.3 § Directional signs bearing the Symbol of Access|accessible entrance. § entrances that disabled people cannot use § W § T028:must be displayed at all other non-accessible entrances to direct persons with disabilities to the accessible entrance
flush § 3.1.5 § driveways, pavements, and footways must be flush|common level § where people pass between a road for cars and a way on foot § W P § T022:must be flush, ramped, or blended to a common level
lvwarn § 4.1.1(d) § where there is a change in level, have contrasting colour|clause 4.5. § floors along accessible routes § B § T450:have contrasting colour bands or warning TGSI to alert users
krslip § 4.5.3.2(f) § be slip-resistant. § kerb ramp § P § T263:be slip-resistant
krfull § 4.5.3.3(a) § must be fitted with warning TGSI that: (a) spans the full width of the kerb ramp § kerb ramp at a pedestrian crossing § B § T010:spans the full width of the kerb ramp
sret § 4.7.3.1(e) § bottom steps; and (e) return to the wall, floor or post. § handrail of a stair; not inside a home § P B § T134:return to the wall, floor or post
stwh § 4.7.4.1(a) § be provided at the top, bottom and intermediate landings leading to another path of travel; § stairs; not in workers' dormitories; not inside a home § B § T010:be provided at the top, bottom and intermediate landings leading to another path of travel
lposv § 4.8.1.5 § Lift car must have visible signals|doors open. § lift § D § V:lvis:visible signals indicating its position
lgap § 4.8.3.1(c) § where the grab bars are not continuous at corners|150 mm. § rail in a lift car, at a corner § P § T134:the gap between grab bars must not exceed 150 mm
urn § 5.1.6 § Where urinals are provided, at least one urinal|must be provided. § rooms with urinals; not children's toilets or workers' dormitories § P § T446:at least one urinal for persons with ambulant mobility impairment
shn § 5.1.8 § Where shower facilities are provided, at least one|shower facilities. § groups of toilets with showers; not hospital wards, nursing homes and workers' living quarters § SH § V:shw:at least one accessible individual shower facility
sgn1 § 5.1.10 § Tactile and Braille signs at accessible individual washrooms|clause 5.8.11. § toilet, changing and shower rooms for disabled people; not in housing blocks, schools below college, nursing homes, factories and workers' dormitories § B § T221:Tactile and Braille signs at accessible individual washrooms
sgn2 § 5.1.11 § tactile and Braille signs must be provided at entrances|clause 5.8.11. § ordinary toilets for men and women; not in housing blocks, schools below college, nursing homes, factories and workers' dormitories § B § T221:tactile and Braille signs must be provided at entrances to male and female toilets
ainw § 5.4.3(a)(iii) § swing inwards with a minimum clear space of 500 mm|door swing; § toilet cubicle for people who walk with difficulty with a door that opens inwards, circle between the toilet and the swing of the door § P § 48>=500 mm
nodrop § Figure 43 § No drop or slope at doorway § doorway of a toilet room for disabled people § W P § T022:No drop or slope at doorway
qbasin § 5.6.2 § At least one wash basin and washroom accessories|closet cubicles. § group of toilets with a cubicle for wheelchair users § TW § T009:At least one wash basin and washroom accessories in accordance with clauses 5.2.2(c) and 5.2.2(e) must be provided in the toilet cluster
sslip § 5.7.1.3(b) § have floor that is slip-resistant; § shower for wheelchair users § FS § T263:have floor that is slip-resistant
sseatp § 5.7.1.3(e)(ii) § is installed on the wall nearest to the controls; § seat in a shower for wheelchair users § SH § T254:installed on the wall nearest to the controls
grfold § 5.8.2.1(e) § must be able to remain in a vertical position when not in use. When lowered|to the water closet; § rail on the open side of a toilet for wheelchair users § T § T008:must be able to remain in a vertical position when not in use
whookp § 5.2.2(g) § The hooks must not project more than 40 mm from the wall; § coat hooks in a toilet room for disabled people § B § 77<=40 mm
callcol § 5.8.4.2(b) § have a colour that contrasts with the background; and § button or cord for help in toilet, changing and shower rooms § B § V:fcon:have a colour that contrasts with the background
callno § 5.8.4.2(c) § have a notice stating “Emergency Call”|pull-cord. § button or cord for help in toilet, changing and shower rooms § T § T417:have a notice stating “Emergency Call” prominently affixed
tapsg § 5.8.8.1(d) § have clearly visible colour contrast and embossed|supply; § taps of showers and baths for disabled people § B § V:hot:clearly visible colour contrast and embossed signs indicating hot and cold-water supply
ctlr § 9.2.2(b) § located at a height of between 450 mm|floor level; § switches, controls and other devices § R HL § 25<>450 to 1200 mm
ctlf § 9.2.2(d) § operable with a force of 22 N or less; § switches, controls and other devices § R H § 6<=22 N
ctlc § 9.2.3(e) § contrast in colour with their background. § control of a power-operated swing door § B § V:fcon:contrast in colour with their background
ctlsl § Advisory to 9.2 § Where it is mounted on the sliding door|floor level. § control mounted on a power-operated sliding door, where it should not be § R § 25<>800 to 1000 mm § rec
gbslip § 9.4.1 § have adequate resistance to hand slippage; (b) be free of any sharp or abrasive elements; (c) be installed to resist a force of at least 1.3 kN applied at any position and in any direction without deformation or loosening or rotation of the fastenings or fittings; (d) have a diameter § grab bars § P § T008:have adequate resistance to hand slippage
tgsl § 9.7.1(e) § are slip-resistant. § paving that warns through the feet § P § T263:are slip-resistant"""
L += [x.split(" § ") for x in NEW.split("\n")]
open(p, "w", encoding="utf8").write("\n".join(" § ".join(l) for l in L) + "\n")
