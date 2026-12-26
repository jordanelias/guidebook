"""The adjudicator's corrections of run 27, on the scratch copy. Resumable: qc_ids.json."""
import os, sqlite3
os.environ["WHO"] = "Claude, adjudicator of run 27"
from lib import *
from hand import hand
r = Run("qc_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
X, L = "source_value_extractions", f"retrieval-log/{S}/"
# 1132: read quantity by quantity against REF-00468, which measured the size, turning and reach of wheelchairs and scooters and the use of three doors.
# Kept: door width, leaf, reveal and handle side, thresholds in doorways, corridors, turning, movement space, landings, lift cars and platforms, knee room, counters, reach,
# rooms and showers in which a chair stands. Below, what it says nothing of: the link stands without a source, with a reason of its own.
P = "1132: the study named as source of the connection (REF-00468) measured wheelchairs, their turning and reach and the use of doors; it says nothing of this"
HOME = "The home is meant for a person who uses a wheelchair"
STEP = "A difference in level stops a wheelchair or makes it hard to go on"
SHOWER = "A person rolls into the shower in a wheelchair, and a raised edge stops the wheels"
LEVEL = "On a floor that slopes a wheelchair rolls away or pulls to one side"
CAR = "The person needs room to open the car door wide and move over to a wheelchair"
WHY = {8469: "A wheel that runs over the open edge tips the wheelchair", 8465: LEVEL, 8491: LEVEL, 8498: LEVEL, 8526: LEVEL, 8622: LEVEL, 8684: LEVEL,
 8453: STEP, 8593: STEP, 8694: STEP, 8699: STEP, 8456: STEP, 8454: "A person in a wheelchair passes a difference in level by a ramp, not by a step",
 8455: "A person in a wheelchair cannot take the stair and needs a ramp or a lift", 8594: "A person in a wheelchair reaches the other floors of a home only by a lift",
 8442: "In a narrow way a person in a wheelchair can turn round only at the wider places", 8448: "In a narrow way a person in a wheelchair can turn round only at the wider places",
 8494: "Many people who use a wheelchair come by car and need a place where they can get out", 8686: "Many people who use a wheelchair come by car and need a place where they can get out",
 8495: "A long way from the car costs a person in a wheelchair effort", 8496: CAR, 8497: CAR, 8583: CAR,
 8560: HOME, 8690: HOME, 8654: "The home is to be changed later for a person who uses a wheelchair", 8645: HOME, 8691: "Inside such a home nothing is made for a person in a wheelchair",
 8489: "A wheelchair does not fit between the leaves of a revolving door", 8662: "The report calls the rail an obstacle on so short a ramp, on which people also ride in wheelchairs",
 8598: "The things a person in a wheelchair uses need a place that can be reached from the chair", 8525: SHOWER, 8534: SHOWER, 8624: SHOWER, 8721: SHOWER, 8623: SHOWER,
 8535: "A wheel or a foot slips on a wet floor", 8650: "A sliding door takes no floor on which a wheelchair stands or turns", 8651: "A leaf that opens fully does not stand in the way of a wheelchair",
 8578: "A person in a wheelchair needs time to ride in, and the door must not close on them", 8536: "A guest in a wheelchair needs a room whose doors, bathroom and floor space suit them",
 8504: "A person who stays in a wheelchair needs a place among the seats", 8695: "A person in a wheelchair has to come up to the container and reach its opening",
 8688: "A person in a wheelchair needs a changing room with room to turn", 8604: "A person who cannot reach the switch works it from a phone or another device",
 8450: "Where a path slopes to the side a wheelchair pulls to that side"}
for x, why in WHY.items():
    src = "REF-01161" if x == 8450 else "REF-00468"
    w = P if x != 8450 else "1132: the test named as source of the connection (REF-01161) was made on ramps that slope along the way, not across it"
    for l, a, b, d, bt in c.execute("select link_id,identity_code,icf_code,needs_code,basis_text from v_live_lens_links where extraction_id=? and basis='context' and connection_ref_id=? order by link_id", (x, src)).fetchall():
        f = ["--identity", a] if a else ["--icf", b] if b else ["--needs", d]
        if r(f"rl{l}", "retire-lens-link", "--link-id", l, "--reason", w) is not None: r(f"nl{x}.{f[1]}", "add-lens-link", "--extraction-id", x, *f, "--basis", "context", "--basis-text", bt, "--basis-reason", why)
# 1138: the German clause
r("s988", "correct-cell", "--table", X, "--row", 988, "--set", "setting=clear opening of a hinged door on an escape route for people who use a walking aid or a wheelchair, in a German workplace; where people do not meet others coming the other way the route is to be at least 1.00 m wide, and it may be narrowed in places to no less than 0.90 m: by doors where it serves up to 20 people, by fittings, furnishings or doors where it serves up to 5; where people with disabilities meet on the route it is to be 1.50 m wide", "--reason", "Critic of run 27, finding 1138: the limit of 20 people belongs to the narrowing at doors, not to the 1.00 m, and the limit of 5 people was left out (A2.3, paragraph 2)")
# 1139: both halves of the American result
old = c.execute("select detail from determination_gates where gate_id=18").fetchone()[0]; a = "against 6 percent at a door with none; that door was also narrower"; assert a in old
new = old.replace(a, "against 6 percent at a door with none; in pulling it was 18 percent against 11. The door with the threshold was also narrower")
if r("g18", "resolve-determination-gate", "--gate-id", 18, "--rationale", "It gave the American result for pushing and left out the one for pulling, where the difference is smaller; the question said with both takes its place") is not None:
    r("g18n", "raise-determination-gate", "--parameter-id", 24, "--identity", "MOB", "--icf", "d465", "--needs", "A-REACH", "--verdict", "QUESTION", "--detail", new)
# 1141 and one of my own (a stairlift is a platform lift too)
for i, why in ((3747, "The lowered part is a part of the counter, not something wider"), (3755, "A touch-sensitive edge is one kind of device that opens the door again"), (3752, "The weight at which a door opens is one kind of operating force"), (3741, "The Dutch words name the vertical kind only; the term also covers lifts that run along a stair")):
    r(f"a{i}", "correct-cell", "--table", "term_aliases", "--row", i, "--set", "alias_type=NARROWER", "--reason", why)
# 1142: the second rule the sentence names; and two labels that named the standard where its absence is what fell short
r("rel8716", "relate-extraction", "--from", 8716, "--relation", "insufficient", "--to-label", "provinciale verordening van West-Vlaanderen", "--to-kind", "standard", "--stated", "named", "--quote", "de provinciale verordening van West-Vlaanderen wordt enkel de lengte van het bordes bepaald")
for i in (1096, 1106): r(f"lab{i}", "correct-cell", "--table", "extraction_relations", "--row", i, "--set", "to_label=ontbreken van een gemeenschappelijke standaard", "--reason", "What fell short is that there was no common standard; the label named the standard itself")
# 1135, 1136
r("bdf", "add-candidate", "--exec-id", 680, "--disposition", "PENDING-VERIFICATION", "--title", "Artikel 9 – Toegankelijkheid", "--locator", "https://bdf.belgium.be/media/static/files/import/werkdocumenten/art.09-toegankelijkheid-2023-11-08.odt", "--locator-status", "DEAD", "--tier-guess", 2, "--surfaced-in", L + "dda232c2870d8bb2.json", "--surfaced-quote", "art.09-toegankelijkheid-2023-11-08.odt", "--notes", "Not read: the address answered 404 on 2026-12-26 and the Internet Archive reports no copy. A working paper of 8 November 2023 (date from the name of the file) on the site of the Belgian Disability Forum, on article 9 of the United Nations convention. To be asked for under another address of the forum.")
r("c935", "correct-cell", "--table", "search_candidates", "--row", 935, "--set", "notes=Fetched and read on 2026-12-26 (" + L + "652f6d53e7bd551a.pdf, 3 pages), not admitted yet. Advice by the occupational therapists of a hospital centre for children with cerebral palsy to their parents: think of the home early, a move can be better than a conversion, look at shops and transport nearby. It holds no measure. To be admitted when advice in words from therapists in Belgium is wanted.", "--reason", "The note gave as reason that the run had its three sources, which says nothing of the sheet")
r("s678", "amend-search", "--exec-id", 678, "--append-note", "That no page of NOOZO is listed shows little: one engine was asked once, with words that Dutch pages share, and most of the list is from the Netherlands. The council's own site was not looked at. To be asked again by name.")
# 1140: no verb takes the title or pages of a source without a DOI
T = "Besluit van de Vlaamse Regering tot vaststelling van een gewestelijke stedenbouwkundige verordening inzake toegankelijkheid"
raw = open(f"{R}/{L}d1c5bac99a304245-full-text.txt", encoding="utf8").read(); assert raw.startswith(T) and "Datum 05/06/2009" in raw[:400]
hand("no-verb-for-title-without-doi", "evidence_sources", "ref_id", "REF-00995", "pub_title", T, "Finding 1140: the title named article 19 only, and one of its words (betreffende) is not the page's (inzake); this is the heading of the saved page d1c5bac99a304245.html. Solution: correct-source to take a title from the page logged for a source without a DOI.")
hand("no-verb-for-title-without-doi", "evidence_sources", "ref_id", "REF-00995", "pages", None, "Finding 1140: the cell named four points of article 19, and the whole rule and its report are read now; the places stand in each figure. Solution: as for the title.")
r("ttl", "record-translation", "--source-table", "evidence_sources", "--source-column", "pub_title", "--source-row-id", "REF-00995", "--target-language", "EN", "--stage", "judgment", "--text", "Decree of the Flemish Government establishing a regional urban planning regulation on accessibility", "--translator-kind", "model", "--translator-name", "Claude, adjudicator of run 27", "--supersedes", 111)
r.end()
