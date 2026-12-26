"""The faults of the first reading, one line each, as the reader's correction or the adjusted words after a look at the source. Resumable: fix1_ids.json."""
from lib import *
r = Run("fix1_ids"); IV = "streets of Edinburgh and other Scottish places as ten disabled people described them in online interviews"; SV = "visited with the researchers in autumn 2022, Edinburgh"
U = "110 mm upstand for the place by table 2-1 (whether this kerb was measured is not said)"
X = {7410: ("planks of 11, 16 and 27 mm in place of a door threshold, driven over at 0.6, 1.2 and 1.8 m/s in three models of powered wheelchair with a dummy in the seat; no person took part; the paper says that its earlier study showed the same, and gives no figure that compares the heights", "read_V: the paper credits the statement to its earlier study."),
 7401: ("slopes climbed in a manual wheelchair on a real ramp at a speed the person chose; a review; some of the studies with people who are not disabled", "read_V: some studies had no disabled people."),
 7405: ("the higher the kerb, among kerbs of 4 to 12 cm climbed with momentum in a manual wheelchair; a review of two studies with 5 and 15 people with spinal cord injury; results varied very much from person to person; only going up was studied", "read_V: it was not said with what the moments grow."),
 7402: ("cross slopes of 0, 3 and 6 degrees on a treadmill in a manual wheelchair, 25 wheelchair users; a second study, of 7 people with spinal cord injury, found more force at 1.4 degrees than on the level", "read_V: the statement rests on one study."),
 7406: ("floors rolled over in a manual wheelchair; a review; four studies with 11 to 29 people each", "read_V: four studies, not twelve."),
 7407: ("floors and grounds rolled over in a manual wheelchair; a review; four studies with 8 to 14 people each; grass was the hardest; grass and pavers in one study of 11 people only", "read_V: four studies, not twelve."),
 7400: ("slopes climbed in a manual wheelchair pushed by the hand rims, mostly 2 to 5 degrees and up to 12; a review; the ten studies of slopes that measured muscles, some with people who are not disabled", "read_V: the study at 15 degrees measured no muscles."),
 7372: (f"kerb between road and footway; {IV}; the report says only that it 'may be' the greatest problem", "read_K1: the source says 'it may be'."),
 7379: (f"kerb of Constitution Street, {U}, {SV}; one blind user of a cane who also hears badly", "read_K1: the height is that of the place, not surely of this kerb."),
 7374: (f"kerb of Constitution Street, {U}, {SV}; one user with paraplegia in a manual wheelchair, who crosses it by lifting the front wheels", "The same fault as in 7379."),
 7375: (f"kerb of Constitution Street, {U}, {SV}; one confident and highly able user with paraplegia", "The same fault as in 7379."),
 7376: (f"kerb of Constitution Street where there is no signalled crossing, {U}, {SV}; a judgment noted while one highly able user crossed it; another wheelchair user called some kerbs of this street hazardous (PDF p. 49)", "read_K2: another wheelchair user was at this street too."),
 7420: (f"sloping footway at the signalled crossing shown in figure 4-18 (by the picture on Constitution Street; the text names no place), {SV}; one user with paraplegia; drain covers and crossing paths are named with it; neither the slope nor its direction is given", "read_K2: the picture shows another place."),
 7419: ("lowered kerb at the start of a crossing, signalled or not, in a wheelchair; even or especially where stabilisers are fitted", "read_K2: the sentence is on the lowered kerb one goes down."),
 7421: ("signalled crossings of recent make over both a cycle track and the road; kerbs felt to be high together with steep crossfalls; no slope or height is given", "read_K2: the kind of crossing was left out."),
 7394: ("signalled crossings, sometimes; no time is given", "read_K2: the source says 'sometimes'."),
 7393: ("signalled and other controlled crossings in Scottish towns; the elements named are the height of the push button, tactile paving, the slopes at the entry and edges that stand out, without dimensions; conclusion of the study", "read_K2: the next sentence names the elements."),
 7418: ("raised edges such as kerbs, beside a cycle track or road (trapped in the channel) or before an area (kept out of it); no height is given; conclusion of the study", "read_K2: a condition was added that the source does not set."),
 7395: (f"how well kerbs are seen, {SV}; the sentence ends on the next page: 'or dog assistance'", "read_K2: the row holds the half on people who see very badly only.")}
for i, (s, w) in X.items(): r(f"s{i}", "correct-cell", "--table", "source_value_extractions", "--row", i, "--set", "setting=" + s, "--reason", w)
r("e7402", "amend-extraction", "--extraction-id", 7402, "--field", "echo_of", "--value", "Richter et al. 2007", "--reason", "read_V: the increase with the grade carries the reference of this study alone.")
r("d7395", "amend-extraction", "--extraction-id", 7395, "--field", "device_class", "--value", "cane", "--reason", "read_K2: the words are on people who use a cane or a dog.")
import sqlite3
c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
for l, a in c.execute("select link_id, coalesce(identity_code,icf_code,needs_code) from v_live_lens_links where extraction_id=7395 and coalesce(identity_code,icf_code,needs_code) in ('MOB','d465','A-REACH')").fetchall(): r(f"rl{l}", "retire-lens-link", "--link-id", l, "--reason", "Second reader: the same sentence says that wheelchair users are the ones affected; that half has a row of its own.")
for f, v in (("--identity", "DEAF"), ("--icf", "b230"), ("--needs", "A-NOSOUND")): r("g7430" + v, "add-lens-link", "--extraction-id", 7430, f, v, "--basis", "context", "--basis-text", "haptic cones and tactile cones", "--basis-reason", "Section 3.3.2 (PDF p. 29) says that people who hear badly are affected by the lack of haptic signals, and points to this section")
c.close()
r("x7434", "retire-extraction", "--extraction-id", 7434, "--reason", "read_K1: its relation named and quoted the potholes of the neighbouring row, and no verb corrects a relation's quote. Written anew.")
r.end()
