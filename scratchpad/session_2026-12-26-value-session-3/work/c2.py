"""Three findings of the Norwegian test on people with rollators that no row held; the judgment on room beside the door handle. Resumable: c2_ids.json."""
import sqlite3
from lib import *
r = Run("c2_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True); X = "source_value_extractions"
WHO = "Claude, author instance of value session 3"; T = c.execute("select source_section from source_value_extractions where extraction_id=1862").fetchone()[0].split("; 3.1.2")[0]
i = c.execute("select link_id, basis_text, basis_reason from extraction_lens_links where extraction_id=8849 and icf_code='d450' and retired_at is null").fetchone()
if i[1] != "moeilijk stapt":
    r("bx", "retire-lens-link", "--link-id", i[0], "--reason", "The words first given stopped before the ones that name the group; written again with them")
    r("bn", "add-lens-link", "--extraction-id", 8849, "--icf", "d450", "--basis", "context", "--basis-text", "moeilijk stapt", "--basis-reason", i[2], "--connection-ref", "REF-01035")
def row(k, p, val, txt, setting, sec, en, harm=None, unit=None, vaw=None, cmp=None, para="instrumented_physical_measurement"):
    a = ["add-extraction", "--ref-id", "REF-01161", "--parameter-id", p, "--claim-type", "numerical" if unit else "qualitative", "--claimed-value", val, "--claim-text", txt, "--jurisdiction", "NOR", "--setting", setting, "--extraction-method", "full-read", "--figure-role", "finding", "--root-type", "measurement_primary", "--root-ref-id", "REF-01161", "--measurement-paradigm", para, "--device-class", "walker_rollator", "--source-section", T + "; " + sec, "--icf", "d450", "--identity", "MOB", "--lens-basis", "named_in_text", "--lens-basis-text", "rullator"]
    if unit: a += ["--claimed-unit", unit, "--value-as-written", vaw, "--comparator", cmp]
    a += ["--harm-finding", "--relation", "insufficient", "--to-label", harm, "--to-kind", "own_sample", "--stated", "unnamed", "--quote", txt] if harm else ["--relation", "none"]
    if DRY: a.append("--dry-run")
    if k in r.d: return r.d[k]["extraction_id"]
    rc, o, e = call([*map(str, a), "--session", S]) if DRY else (None,)*3
    if DRY: print(k, rc, (e or o)[-600:]); return
    x = r(k, *a)
    if x: r(k + ".en", "record-translation", "--source-table", X, "--source-column", "claim_text", "--source-row-id", x["extraction_id"], "--target-language", "EN", "--stage", "judgment", "--text", en, "--translator-kind", "model", "--translator-name", WHO)
    return x and x["extraction_id"]
DRY = "dry" in sys.argv
RAMP = "ramp 12 m long outdoors in Norway, set at five slopes from 1:20 to 1:8.57; "
row("speed", 3, "endringen i stigningsforholdet ingen stor betydning for kjørehastigheten", "Vi ser at for rullatorbrukerne og ledsagerne har \nendringen i stigningsforholdet ingen stor betydning for kjørehastigheten.", RAMP + "nine people with a rollator, elderly and with considerable impairments, and helpers pushing a wheelchair; mean speed after 60 metres, of those who finished only; the authors warn against reading much into the means, because those who did not finish are left out", "3.1.2 Testresultat, printed p. 24 (PDF p. 25)", "We see that for the rollator users and the attendants the change in slope is of no great importance for the speed of travel.")
row("slide", 3, "skjøvet forover, selv med bremsene på", "skjøvet forover, selv med bremsene på. Dette skjedde ved stigningen \n1:8,57. Ved stigningen 1:10, var sklilengden mer normal.", "slippery short ramp in Norway, people told to brake hard on the way down; of a person with a rollator: when one leans on it going down and the ground is slippery enough, the rollator is pushed forward even with its brakes on; one of the rollator users slid very far", "3.1.2 Testresultat, printed p. 30 to 31 (PDF p. 31 to 32)", "pushed forward, even with the brakes on. This happened at the slope 1:8.57. At the slope 1:10 the length of the slide was more normal.", harm="the slope 1:8.57, slippery")
row("room", 30, "50", "Det er heller ikke \nplass ved siden av døren til en rullator om avstanden er 50 cm. Det som \nhar betydning, er at det er plass til å skråstille rullatoren slik at brukeren \nkan holde i både rullatoren og dørhåndtaket når døren skal lukkes", "a door without a closer in the middle of a straight corridor, 78 cm clear; the authors' reading of their tests with people with a rollator: 50 cm between door and wall leaves no room for the rollator beside the door, so that room to turn it at an angle is what counts", "3.2.3 Drøfting av testresultat for forsering av dør, printed p. 46 (PDF p. 47)", "Nor is there room for a rollator beside the door if the distance is 50 cm. What matters is that there is room to set the rollator at an angle, so that the user can hold both the rollator and the door handle when the door is to be closed", unit="cm", vaw="50 cm", cmp="=")
J = (2600, 8814, "Both are the free distance, on the handle side of a door that a person opens by hand, from the door to an inside corner or another thing in the way, so that a person in a wheelchair can come beside the door and reach its handle. Both are for doors in general, in or into a building that people with disabilities use, and both are recorded for wheelchair users, for getting about with equipment and for reach. The Belgian guide measures to the handle and the Swedish sheet to the edge of the door, a few centimetres nearer the corner, so the Swedish figure asks for at least that much. The findings held on this measure were looked through: none finds that more room serves anyone worse; the Norwegian tests found that the further the handle is from the wall, the easier it is to reach", "måste dörren sitta minst 70 centimeter, \nmen helst 1 meter från innerhörn eller")
a = ["relate-extraction", "--from", J[0], "--relation", "same_case_as", "--to-extraction", J[1], "--judged-reason", J[2], "--quote", J[3]]
if DRY: print(call([*map(str, a), "--session", S, "--dry-run"]))
else: r("same", *a)
r.end()
