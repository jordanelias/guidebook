"""Rows written after the critic (pass 23): refiled rows keep their tag; the retired row stays in the database. Read by load_rows.py repair."""
from rows import *
import rows
old = {t[0]: t for t in rows.X}
WHO["ni"] = S_("ID", "Menschen mit geistiger Behinderung", "context", "Ten carers, two of them parents, say what the people they care for need; the report interviewed none of the people concerned")
WHO["i2"] = WHO["ni"]
def re_(tag, **k):
    """The same row with some places changed: tgt, comp, sec, setting, icf, more extras."""
    t = list(old[tag]); names = ["tag", "ref", "tgt", "typ", "val", "unit", "comp", "quote", "sec", "setting", "who", "icf", "needs", "en"]
    for n in names:
        if n in k: t[names.index(n)] = k.pop(n)
    drop = k.pop("drop", ()); t[14] = {a: b for a, b in {**t[14], **k}.items() if a not in drop}; return tuple(t)
UNT = dict(root="untraced", drop=("rootref",))
OS = lambda label: ("insufficient", label, "own_sample", "named")
X = [
 re_("slope3", tgt="@pslope"), re_("slope6", tgt="@pslope"), re_("run10", tgt="@plen"), re_("b_slope6", tgt="@pslope"),
 re_("hallturn150", echo=344),
 re_("door30n", note="REF-01040 (DIN 18040-2) gives 25 N for doors (4.3.3.3) and 30 N and 5 Nm for windows; for the entrance door this report prints 30 N and 5 Nm and names no source."),
 re_("shrail28", who="bl", sec=C("B", "U 16", 196), more=[], icf=["b210", "d510"], setting="folding rails in a shower, above the shower seat; the same line stands in the catalogue for deaf and hard-of-hearing people, though it does not concern hearing"),
 re_("p_23", tgt="V:TERM-068"),
 re_("p_idorient", drop=("x",)),
 ("p_idway", S1, "V:TERM-028", Q, "leichte Orientierung", None, None, "Wohnumfeld leichte Orientierung", "Kapitel 7.2.4, Tabelle 24, S. 105", "surroundings of the dwelling, for people with an intellectual disability who go out alone (group A); said by carers and parents", "i2", ["d460"], ["A-PLAIN", "A-LOWLOAD"], "Surroundings of the dwelling: easy orientation", dict(role="finding", root="untraced")),
 ("p_idlift", S1, "V:TERM-014", Q, "eigener Schlüssel", None, None, "Aufzüge leichte Bedienbarkeit (z.B. eigener Schlüssel)", "Kapitel 7.2.4, Tabelle 24, S. 106", "stairs and lifts, for people with an intellectual disability who go out alone (group A); easy to work, for example with a key of one's own; said by carers and parents", "i2", ["b117"], ["A-PLAIN", "A-LOWLOAD"], "[Stairs and] lifts: easy to work (e.g. a key of one's own)", dict(role="finding", root="untraced")),
 ("p_idstaff", S1, "V:TERM-142", Q, "Büro für Betreuer, Raum für Nachtdienst", None, None, "Büro für Betreuer, Raum für Nachtdienst", "Kapitel 7.2.4, Tabelle 24, S. 106", "group C, people who are never out alone: rooms for the staff who support them; an office alone is named for group B; said by carers and parents", "i2", ["b117"], [SC], "Office for carers, room for the night shift", dict(role="finding", root="untraced")),
 re_("i_ramps", harm=1, rel=OS("nicht befahr- oder begehbarer Rampen"), **UNT),
 re_("i_doors", harm=1, conn=1, rel=OS("unzureichende Türbreiten"), **UNT),
 re_("i_move", harm=1, conn=1, rel=OS("zu geringe Bewegungsflächen"), **UNT),
 re_("i_force", harm=1, conn=1, rel=OS("nicht nutzbare Bedienelemente an Türen"), **UNT),
 re_("b_splitfail", harm=1, rel=("insufficient", "die Grenze zwischen Fahrbahn und Gehweg", "own_sample", "named")),
 re_("b_indcontrast", harm=1, rel=("insufficient", "Gehwegplatten in annähernd gleicher Farbe", "own_sample", "named")),
 re_("b_dir", harm=1, rel=("insufficient", "fehlender Richtungsfelder", "own_sample", "named")),
 # ---- survey answers and table rows the first pass left out
 m9("v_jolt", "V:firm", "Ich kann leicht und erschütterungsarm mit dem Rollstuhl/Rollator auf dem Gehweg fahren.", "I can move easily and with little jolting on the pavement with the wheelchair or rollator.", "28,9", "35,9 (115)", "42,0 (50)", "38,7 (46)", ["d465"], [R_, "A-EFFORT"], "path in front of a building with dwellings"),
 m9("v_handle", 25, "Die Türklinke ist für mich gut erreichbar.", "The door handle is easy for me to reach.", "18,9", "29,2 (26)", "16,4 (9)", "20,3 (14)", ["d445"], [R_], "entrance of a dwelling"),
 m9("v_bellreach", 25, "Klingel und Gegensprechanlage sind für mich gut erreichbar.", "Bell and intercom are easy for me to reach.", "20,6", "25,6 (42)", "29,7 (27)", "29,1 (32)", ["d445"], [R_], "entrance of a building with dwellings"),
 m9("v_mail", 25, "Der Briefkasten ist für mich ohne Hindernisse erreichbar und zu benutzen.", "I can reach and use the letterbox without obstacles.", "22,6", "25,1 (58)", "29,2 (31)", "32,5 (37)", ["d445", "d465"], [R_], "letterbox of a building with dwellings"),
 m9("v_appl", 25, "Stauräume und Griffe der Geräte sind problemlos erreichbar.", "Storage and the handles of appliances can be reached without problems.", "16,0", "20,6 (44)", "19,8 (21)", "22,5 (27)", ["d445", "d630"], [R_], "kitchen of a dwelling"),
 m9("v_kitch", 48, "Die Küche bietet ausreichend Platz, um sich mit dem Hilfsmittel frei zu bewegen.", "The kitchen offers enough space to move freely with the aid.", "18,8", "21,8 (83)", "29,1 (34)", "29,0 (40)", ["d465", "d630"], [R_], "kitchen of a dwelling"),
 m9("v_wcspace", 48, "Die Fläche vor und neben dem WC ist ausreichend, um mich mit meinem Hilfsmittel frei zu bewegen und es gegebenenfalls abzustellen.", "The space in front of and beside the toilet is enough for me to move freely with my aid and to leave it there if need be.", "16,3", "19,4 (118)", "24,7 (39)", "29,4 (53)", ["d420", "d530"], [R_, SC], "toilet in a dwelling"),
 m9("v_turn", 5, "Es ist genug Platz vorhanden, um mit dem Rollstuhl oder einem anderen Hilfsmittel zu wenden.", "There is enough space to turn with the wheelchair or another aid.", "13,6", "19,4 (32)", "26,2 (11)", "26,8 (11)", ["d465"], [R_], "dwelling; the table does not name the room", 72),
 m9("v_win", 6, "Die Fenster kann ich leicht öffnen und schließen.", "I can open and close the windows easily.", "15,6", "13,3 (27)", "16,8 (22)", "20,8 (30)", ["d445"], [PR, R_], "windows of a dwelling; the last figure is printed '30)' without its opening bracket", 72),
 m9("v_tapsit", 26, "Ich kann den Wasserhahn auch im Sitzen gut erreichen.", "I can reach the tap well while seated too.", "14,8", "16,1 (31)", "24,4 (11)", "33,3 (20)", ["d445", "d510"], [R_, SC], "washbasin in a dwelling", 72),
 m9("v_bedside", 48, "Es ist ausreichend Platz neben dem Bett, um sich mit dem Hilfsmittel zu bewegen und bei Bedarf umzusetzen.", "There is enough space beside the bed to move with the aid and to transfer if need be.", "12,4", "14,8 (50)", "17,6 (13)", "18,9 (18)", ["d420", "d465"], [R_, SC], "bedroom of a dwelling", 72),
 m9("v_bed2", 48, "Das Bett ist für mich von mindestens zwei Seiten problemlos erreichbar.", "I can reach the bed from at least two sides without problems.", "6,7", "7,6 (44)", "8,9 (17)", "9,3 (19)", ["d420", "d465"], [R_, SC], "bedroom of a dwelling", 72),
 m9("v_mirror", "@mirror", "Ich kann mich im Sitzen und im Stehen im Spiegel über dem Waschbecken sehen.", "I can see myself seated and standing in the mirror above the washbasin.", "11,3", "12,6 (72)", "21,2 (32)", "20,2 (36)", ["d510"], [SC, "A-SIZE"], "bathroom of a dwelling", 72),
 m9("v_parapet", "@sill", "Ich kann auch im Sitzen über die Brüstung sehen.", "I can see over the parapet while seated too.", "8,7", "10,0 (40)", "11,7 (13)", "15,2 (19)", ["d410"], ["A-SIZE"], "balcony or terrace of a dwelling", 72),
 m9("v_sitwin", "@sill", "Aus einem Fenster meiner Wohnung kann ich auch sitzend heraussehen.", "I can look out of one window of my dwelling while seated too.", "9,7", "12,5 (40)", "16,4 (12)", "17,1 (14)", ["d410"], ["A-SIZE"], "windows of a dwelling", 72),
 m9("v_pathw", 4, "Der Weg vor dem Haus ist ausreichend breit, so dass sich auch zwei Rollstuhlfahrer begegnen können.", "The path in front of the building is wide enough for two wheelchair users to pass each other.", "9,2", "9,1 (26)", "15,6 (14)", "13,7 (13)", ["d465"], [R_], "path in front of a building with dwellings", 72),
 m9("v_foldrail", "V:TERM-008", "An der Toilette befinden sich Stützklappgriffe, die ich gut benutzen kann.", "At the toilet there are folding support rails that I can use well.", "8,8", "9,7 (74)", "12,1 (19)", "15,3 (27)", ["d530", "d420"], [SC, ST_], "toilet in a dwelling", 72),
 m15("v_firms", "V:firm", "Der Gehweg vor dem Haus ist eben und fest, so dass er leicht und sicher passierbar ist.", "The path in front of the building is even and firm, so that it can be passed easily and safely.", "25,0", "30,1 (22)", "15,0 (9)", ["b210", "d450"], [ST_, NS], "path in front of a building with dwellings"),
 m15("v_steps", "V:stair", "Die Stufen der Treppen im Haus sind bequem und gefahrlos begehbar.", "The steps of the stairs in the building can be walked comfortably and without danger.", "20,7", "26,9 (18)", "23,4 (11)", ["b210", "d450"], [ST_, NS], "stairs in a building with dwellings"),
 m15("v_bellsign", 8, "Die Klingelschilder sind kontrastreich gestaltet und ohne Blendung durch Licht gut zu erkennen.", "The bell plates are designed with strong contrast and easy to make out without dazzle from light.", "21,1", "25,0 (40)", "16,3 (13)", ["b210"], [NS], "entrance of a building with dwellings"),
 ("t1_rollw70", S1, 4, N, "700", "mm", "=", "Tabelle 1 – Flächenbedarf verschiedener Nutzer mit und ohne Hilfsmittel/Hilfsperson: Rollator DB 700", "Kapitel 3.2.1, Tabelle 1, S. 17", "passage width for a person with a rollator; the table cites the Swiss office for barrier-free building", "xr", ["d450"], [R_], "Table 1 – Space needed by different users with and without aid or helper: rollator passage width 700.", dict(img=17, dev="walker_rollator", **LIT)),
 ("t1_manh70", S1, 4, N, "700", "mm", "=", "Tabelle 1 – Flächenbedarf verschiedener Nutzer mit und ohne Hilfsmittel/Hilfsperson: manueller Rollstuhl, Hilfsperson (hinten) DB 700", "Kapitel 3.2.1, Tabelle 1, S. 17", "passage width for a manual wheelchair with a helper behind; the table cites the Swiss office for barrier-free building", "xw", ["d465"], [R_], "Table 1 – Space needed by different users with and without aid or helper: manual wheelchair, helper (behind) passage width 700.", dict(img=17, dev="manual_attendant", **LIT)),
]
WHO["xw"] = S_("MOB", "manueller Rollstuhl", "named_in_text")
for t in X:
    if t[0].startswith("v_"): t[14]["more"] = []
