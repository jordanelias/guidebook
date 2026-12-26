"""The adjudicator's corrections of run 28, on the scratch copy. Resumable: qc_ids.json."""
import os, sqlite3
os.environ["WHO"] = "Claude, adjudicator of run 28"
from lib import *
r = Run("qc_ids"); con = lambda: sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
X = "source_value_extractions"; REF = "REF-01254"; ST = "REF-00468"
NOT = "Adjudicator of run 28: the study named as source of the connection (REF-00468) measured wheelchairs, their turning and reach and the use of doors; it says nothing of this"
BAD = "Adjudicator of run 28: the reason spoke of getting past a thing or using it, which is not what this sentence is about"
def relink(i, codes, why, reason=None, basis="context", text="rolstoelgebruiker", ref=None):
    """The live context links of figure i to these groups are withdrawn and written again; no reason and no named words: withdrawn only."""
    k = f"old{i}"
    if k not in r.d:
        r.d[k] = [(l, a, b, n) for l, a, b, n in con().execute("select link_id,identity_code,icf_code,needs_code from v_live_lens_links where extraction_id=? and basis='context' order by link_id", (i,)) if (a or b or n) in codes]
        assert len(r.d[k]) == len(codes), (i, r.d[k])
    for l, a, b, n in r.d[k]:
        f = ["--identity", a] if a else ["--icf", b] if b else ["--needs", n]
        if r(f"rl{l}", "retire-lens-link", "--link-id", l, "--reason", why) is None or (basis == "context" and not reason): continue
        r(f"nl{i}.{f[1]}", "add-lens-link", "--extraction-id", i, *f, "--basis", basis, "--basis-text", text, *(["--basis-reason", reason] if reason else []), *(["--connection-ref", ref] if ref else []))
M = ["MOB", "d465", "A-REACH"]
STEP = "A difference in level stops a wheelchair or makes it hard to go on"
FALL = "A person who has fallen lies on the floor, and help must be able to get in"
# 1152: rows of run 27 the critic named. 8431 names wheelchairs itself; 8710 is about reach, which the study measured, and stays.
relink(8431, M, "1152: the sentence names wheelchairs itself, whose newest models the measures of the law no longer fit; the study says nothing of this law", basis="named_in_text", text="rolstoelen")
relink(8479, M, "1152: the study says nothing of kinds of lift", "The kind of lift decides how large the car is, and so whether a wheelchair fits in")
# The same fault in rows of this run
relink(8755, M, NOT, STEP); relink(8869, M, NOT, STEP)
relink(8808, M, NOT, basis="named_in_text", text="rolstoelen")
relink(8867, M, NOT, "A person in a wheelchair needs time to ride in, and the door must not close on them")
relink(8900, M, NOT, "A person rolls into the shower in a wheelchair, and a raised edge stops the wheels")
relink(8901, M, NOT, "On a floor that slopes a wheelchair rolls away or pulls to one side")
relink(8904, ["d465", "A-REACH"], NOT + ": the width of a bath does not decide whether a wheelchair passes")
relink(8771, ["MOB", "d445", "A-REACH"], "Adjudicator of run 28: this is about seeing a screen, not about reaching it", "A person who sits looks at a screen from a lower eye level than one who stands", ref=ST)
# Reasons that say something else than the sentence
relink(8722, M, BAD, "Rules on access decide whether a person in a wheelchair can get into a public building at all")
relink(8723, M, BAD, "Where a rule on access is unclear, a building may be put up that a person in a wheelchair cannot use")
relink(8780, M, BAD, "A person who sits looks out from a lower eye level than one who stands", ref=ST)
relink(8927, M, BAD, "A person in a wheelchair watches from the place that is kept for them and cannot take another seat to see better")
relink(8878, M, BAD, basis="named_in_text", text="rolstoelgebruikers"); relink(8879, M, BAD, basis="named_in_text", text="rolstoelgebruikers"); relink(9113, M, BAD, basis="named_in_text", text="rolstoelgebruikers")
relink(8793, M, BAD, "A long way from the car costs a person in a wheelchair effort")
for i in (8758, 8794): relink(i, M, BAD, "On ground that slopes to the side a wheelchair pulls to that side" if i == 8758 else "On ground that slopes a wheelchair rolls away while a person moves over to it")
relink(8892, M, BAD, FALL); relink(8897, ["d465", "A-REACH"], BAD, FALL)
relink(8898, ["d465", "A-REACH"], BAD, "A person who has fallen out of a wheelchair can call for help only if the alarm is within reach of the floor")
relink(9155, ["DEAF", "b230", "A-NOSOUND"], "Adjudicator of run 28: the reason spoke of sight, and this device warns by vibration as well", "A person who does not hear notices an alarm by sight or by vibration", text="personen met een auditieve beperking")
s = con().execute("select setting from source_value_extractions where extraction_id=9114").fetchone()[0]
o = "fixed to a wall or shelf, at most 45 cm to the side of the basin and 60 cm from its front"
if "set9114" not in r.d: assert o in s
r("set9114", "correct-cell", "--table", X, "--row", 9114, "--set", "setting=" + s.replace(o, "ideally fixed to a wall or shelf; at most 45 cm sideways from the centre line of the basin or shower seat, and at most 60 cm from the front of the basin or 20 cm from the front of the shower seat"), "--reason", "Adjudicator of run 28: the fault found in the sister row 9115 stood here too: the 45 cm is measured from the centre line, and a shower seat has a depth of its own")
# 1153: the reason of the direction of movement space
r("dir48", "correct-cell", "--table", "base_parameters", "--row", 48, "--set", "direction_rationale=The guide says that the dimensions of the clear passage and of the manoeuvring spaces must be increased because of the space that a wheelchair and its operation take up (page 13), and lists the same need for people who walk with an aid (page 14) and for people who see little or nothing (pages 16 and 17). This is about the room a person needs to move, not about the size of a hall or a home. The guide wants turning spaces to overlap so that a room does not grow too large (page 38), and says that people can lose their way altogether on very large floors, for which it asks for guide lines (page 123).", "--reason", "1153: the last words, that more room serves more people, were the recorder's and not the guide's")
# 1154, 1156: who made the guide, and that the Dutch is a translation
r("corp", "correct-source", "--ref-id", REF, *[z for n in ("ANLH", "AMT Concept", "Atingo", "ASPH", "Plain-Pied") for z in ("--contributor", "corp|" + n)])
NOTE = "Made on the initiative of CAWaB, a collective of 19 associations which, in its own words, are more or less closely involved in questions of access and represent the different kinds of disability; Ligue Braille, Inclusion and Spina Bifida are among them. Five of the 19 worked on the guide: ANLH, AMT Concept, Atingo, ASPH and Plain-Pied. The guide does not say what kind of association each of the five is, nor which of them are led by disabled people. First published in 2014; this is the second update. The Dutch text is a translation (page 46), by all signs from French, since some French lines were left standing; the French text was not read, so that a slip in a figure may be the translation's."
r("note", "amend-source", "--ref-id", REF, "--field", "notes", "--replacement", NOTE, "--reason", "1154 and 1156: the record named only the collective and did not say that the Dutch is a translation")
sn = con().execute("select notes from source_scans where scan_id=278").fetchone()[0]
r("scan", "correct-cell", "--table", "source_scans", "--row", 278, "--set", "notes=" + sn + " The Dutch text that was read is itself a translation (page 46), by all signs from French; the French text was not read, so that a place where the guide disagrees with itself may be a slip of the translation.", "--reason", "1156: the note did not say that the Dutch is a translation")
SP = "Nobody is said to have been tested or asked. Five of the 19 associations of a Belgian collective worked with it on the guide. By its own words the 19 are more or less closely involved in questions of access and represent the different kinds of disability. The guide rests on what the collective knows, on examples and on the standard ISO 21542."
for m, in con().execute("select match_id from evidence_population_match where ref_id=? and created_by_session=? order by 1", (REF, S)).fetchall():
    r("pop" + m[-5:], "correct-cell", "--table", "evidence_population_match", "--row", m, "--set", "study_population=" + SP, "--reason", "1154: the collective says of its members that they are more or less closely involved in questions of access, which was left out")
# 1157
for a, t, w in ((3811, "BROADER", "The Dutch word means any seat that a spring folds up, here a tip-up chair; the term is a toilet seat. No verb moves the word to another term"),
                (3772, "BROADER", "The guide uses the words for any free room, mostly for knees or for a wheelchair, and only in two places for the room under a bed or bath"),
                (3804, "NARROWER", "A lift for the fire service is one kind of lift used to leave a building in danger")):
    r(f"al{a}", "correct-cell", "--table", "term_aliases", "--row", a, "--set", "alias_type=" + t, "--reason", "1157: " + w)
# 1161
r("n1004", "amend-source", "--ref-id", "REF-01004", "--field", "notes", "--replacement", "The Internet Archive has not been asked for a copy: the network rules of the place where the research runs refuse it (2026-12-26). It is still to be asked from elsewhere.", "--reason", "1161: the record called the article closed without saying that the archive could not be asked")
r("title", "review-translation", "--translation-id", 4598, "--verdict", "reviewed", "--reviewer-kind", "model", "--reviewer-name", "Claude, adjudicator of run 28", "--reason", "Read against the title page: Ontwerpgids voor toegankelijke gebouwen")
r.end()
