"""The corrections of the last reading (review_part_8_out.json), taken word for word, on the scratch copy. Resumable: fix4_ids.json."""
import sqlite3
from lib import *
from hand import hand
r = Run("fix4_ids"); B = "Second reading of the repairs (review_part_8_out.json): "
def q(s, *a):
    c = sqlite3.connect(os.environ["GUIDEBOOK_DB_PATH"]); c.row_factory = sqlite3.Row; return [dict(x) for x in c.execute(s, a)]
ME = ["--translator-kind", "model", "--translator-name", "claude-opus-5-6"]
for x, s in ((4021, "way from a parking bay for disabled people to the entrance of the building"),
 (4046, "existing building in which it is impracticable to provide a passenger lift, a ramp or a platform lift; to be considered only in exceptional circumstances (4.10.1.1)"),
 (4049, "signals of a call for help from toilet, changing and shower rooms and from accessible rooms"),
 (3674, "coat hooks in a toilet room or changing room for disabled people; upper hook, about"), (3675, "coat hooks in a toilet room or changing room for disabled people; lower hook, about")):
    hand("setting-not-correctable", "source_value_extractions", "extraction_id", x, "setting", s, B + "the setting said more, less or other than the clause. No verb changes a setting once written.")
def again(old, why, **new):
    """A row written again with other words, its live links and its English with it; the old one withdrawn."""
    o = {**q("select * from source_value_extractions where extraction_id=?", old)[0], **new}; L = q("select * from extraction_lens_links where extraction_id=? and retired_at is null order by link_id", old)
    f = [y for c, a in (("ref_id", "--ref-id"), ("provision_term_id", "--provision-term-id"), ("claim_type", "--claim-type"), ("claimed_value", "--claimed-value"), ("claim_text", "--claim-text"), ("setting", "--setting"), ("extraction_method", "--extraction-method"), ("figure_role", "--figure-role"), ("root_ref_id", "--root-ref-id"), ("root_type", "--root-type"), ("measurement_paradigm", "--measurement-paradigm"), ("device_class", "--device-class"), ("jurisdiction", "--jurisdiction"), ("source_section", "--source-section"), ("locator_scheme", "--locator-scheme"), ("loc_section", "--loc-section"), ("loc_clause", "--loc-clause"), ("loc_note", "--loc-note")) if o[c] for y in (a, o[c])]
    k = [(("--identity", l["identity_code"]) if l["identity_code"] else ("--icf", l["icf_code"]) if l["icf_code"] else ("--needs", l["needs_code"])) for l in L]
    g = [i for i, l in enumerate(L) if (l["basis"], l["basis_text"], l["basis_reason"]) == (L[0]["basis"], L[0]["basis_text"], L[0]["basis_reason"])]
    w = lambda l, p: [f"--{p}basis", l["basis"], f"--{p}basis-text", l["basis_text"], *([f"--{p}basis-reason", l["basis_reason"]] if l["basis_reason"] else [])]
    n = r(f"new{old}", "add-extraction", *f, *[y for i in g for y in k[i]], *w(L[0], "lens-"), "--relation", "none")
    if not n: return
    n = n["extraction_id"]
    for i, l in enumerate(L):
        if i not in g: r(f"new{old}.{k[i][1]}", "add-lens-link", "--extraction-id", n, *k[i], *w(l, ""))
    r(f"ret{old}", "retire-extraction", "--extraction-id", old, "--reason", B + why + f" Written again as {n}."); return n
MARK = "über in sich selbst in Kontrast stehende Markierungen"
for old in (4074, 3998):
    t = q("select translated_text from translations where source_table='source_value_extractions' and source_row_key=? and superseded_by_translation_id is null", str(old))[0]["translated_text"]
    n = again(old, "the value was cut before the words that give the measure its sense: the marks contrast within themselves.", claimed_value=MARK)
    if n: r(f"tr{old}", "record-translation", "--source-table", "source_value_extractions", "--source-column", "claim_text", "--source-row-id", n, "--target-language", "EN", "--stage", "judgment", "--text", t, *ME)
n = again(3452, "the quote stopped before the duty, which stands on the same page.", claim_text="비상경보등을 함께 설치하고, 시각 및 청각 장애인용 피난구유도등은 화재 발생 시 점멸과 동시에 음성으로 출력될 수 있도록 설치하여야 한다.")
if n: r("tr3452", "record-translation", "--source-table", "source_value_extractions", "--source-column", "claim_text", "--source-row-id", n, "--target-language", "EN", "--stage", "judgment", "--text", "emergency alarm lights shall be fitted together with it, and the emergency exit lights for people with visual and hearing disabilities shall be fitted so that in a fire they can flash and give out speech at the same time.", *ME)
def link(x, codes, reason, words=None):
    for l in q("select * from extraction_lens_links where extraction_id=? and retired_at is null", x):
        c = l["identity_code"] or l["icf_code"] or l["needs_code"]
        if c not in codes or l["basis_reason"] == reason: continue
        if l["basis"] == "context" and (not words or words == l["basis_text"]): r(f"l{l['link_id']}", "correct-cell", "--table", "extraction_lens_links", "--row", l["link_id"], "--set", "basis_reason=" + reason, "--reason", B + "the ground given did not fit the words."); continue
        r(f"x{l['link_id']}", "retire-lens-link", "--link-id", l["link_id"], "--reason", B + "the words do not name the group; written again as a link by context.")
        r(f"n{l['link_id']}", "add-lens-link", "--extraction-id", x, "--identity" if l["identity_code"] else "--icf" if l["icf_code"] else "--needs", c, "--basis", "context", "--basis-text", words or l["basis_text"], "--basis-reason", reason)
NS, HD, CG = ("BLIND", "b210", "A-NOSIGHT"), ("DEAF", "b230", "A-NOSOUND"), ("ID", "b164", "A-PLAIN")
SN = "The Code names people with sensory impairment, which takes in people who are blind or see little and people who are deaf or hear badly; it does not name them one by one"
for x in (4040, 3656): link(x, NS + HD, SN, "persons with sensory impairment")
link(4006, ("LMB", "d440", "A-PRECISION"), "The paper names motor limitations, which take in people with limited use of their hands and others; it does not name them")
link(4076, NS, "The paper names people who are blind or see little among those shut out (p. 2) and says that instructions for use are not accessible to everyone and that the market leaves people with limitations no choice (p. 3)")
AIM = "The paper names people who are blind or see little among those shut out (p. 2) and asks for accessibility as an aim of design"; AIC = "The paper names people with cognitive limitations among those shut out (p. 2), which is wider than intellectual disability, and asks for accessibility as an aim of design"
link(4077, NS, AIM)
for f, c in (("--identity", "ID"), ("--icf", "b164"), ("--needs", "A-PLAIN")): r("4077" + c, "add-lens-link", "--extraction-id", 4077, f, c, "--basis", "context", "--basis-text", "Einbeziehung der Barrierefreiheit als Zielsetzung in den Entwicklungs- und Designprozess", "--basis-reason", AIC)
link(4007, NS, AIM); link(4007, ("b164", "A-PLAIN"), AIC)
link(3992, ("b164", "A-PLAIN"), "A picture that shows the rail folded in and folded out can be understood without reading; the regulation names no such group here")
for t, s in ((2815, "Displays are to be designed for a maximum reading distance by the following formula: reading distance in mm divided by 250 = character height (example: 10 000 mm/250 = 40 mm)."), (2818, "Information that guides people on their way must not be combined with advertising.")):
    r(f"t{t}", "record-translation", "--source-table", "source_value_extractions", "--source-column", "claim_text", "--source-row-id", q("select source_row_key k from translations where translation_id=?", t)[0]["k"], "--supersedes", t, "--target-language", "EN", "--stage", "judgment", "--text", s, *ME)
r("con56", "correct-cell", "--table", "connections", "--row", "CON-0056", "--set", "description=In a station of the European Union a barrier-free way is to be at least 160 cm wide, but a ramp beside stairs need be only 120, a door 90, a ticket gate in a renewed or upgraded station 80 and the movable ramp into the train 76. The clear width a wheelchair user can count on is that of the narrowest part. Takes the place of CON-0054, whose row for the movable ramp was withdrawn and written again.", "--reason", B + "the figures are least widths, and the gate is one in a renewed or upgraded station.")
r("g932", "amend-gap", "--gap-id", "GAP-932", "--append-note", B + "Annex M means 700 mm wide and 50 mm more on each side for the hands, 1200 mm long and 50 mm more for the feet; 5.3.1.3 (12) and (14) are of barriers that keep a wheelchair from rolling off the lift, (7) of controls that must be held, (8) and 5.3.1.2 (4) of a power failure, (15) of which way a wheelchair faces.")
hand("topic-link-note-not-correctable", "source_slug_links", "ref_id||'/'||slug", "REF-01193/residential-kitchen-and-task-surfaces", "relevance_note", "Household appliances that blind people and others cannot work by touch; the paper names no kitchen appliance but a coffee machine (p. 4).", B + "the paper names one kitchen appliance only.")
r("term237", "amend-term", "--term-id", "TERM-237", "--field", "definition", "--replacement", "A way for people on foot, beside a street or on a route to or in a building, on which one can move without going round things or crowds.", "--reason", B + "two rows of the Singapore Code on routes to and in a building are filed here with one on a pavement; the definition named the pavement only.")
r.end()
