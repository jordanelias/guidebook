"""GAP-864: each row judged against the held text; the verbs of db.py do the writing. Run on a scratch copy (GUIDEBOOK_DB_PATH)."""
import os, sys
sys.path.insert(0, "scripts")
assert os.environ.get("GUIDEBOOK_DB_PATH", "").startswith("/tmp/")
import db
S = "session_2026-12-24-repair-run-4-to-8"
RULE, OTHER = "committee_assertion", "untraced"
TEK = "Norwegian building regulation (TEK10) § 12-9 and its guidance, as the booklet quotes them"
FOUND = {  # reported, not asked for: (rows, work repeated (None: already named), root type, what the held text shows)
 "iso": ((1539, 1540), None, RULE, "the report sets levels it measured beside the level it says ISO recommends"),
 "ryhl": ((368, 1549), "Ryhl 2016b", OTHER, "the specification of one building, told from Ryhl's case study"),
 "graham": ((1564,), None, OTHER, "'research stresses', credited to Graham"),
 "review": ((1445, 1460, 1629), None, OTHER, "the review tells what the named study recommends"),
 "home": ((1660, 1668), None, OTHER, "the study tells what the named author recommends"),
 "lths": ((1676,), None, RULE, "the study tells what criterion 16 contains"),
 "mangel": ((782, 783, 784, 794), "DIN 18040-2", RULE, "the case report measures a building against DIN 18040-2, which the contract named"),
 "sia": ((905, 917, 918, 919), "SIA 500 (SN 521 500)", RULE, "the text says 'according to SIA 500' or 'states in clause 3.5.1.1'"),
 "sn": ((920, 921, 922, 923), "SN 640 075", RULE, "listed under 'requirements according to SN 640 075'"),
 "tsi": ((924, 926), "TSI PRM", RULE, "listed under 'greatest permitted deviations according to TSI PRM'"),
 "tsi2": ((907,), "TSI PRM", RULE, "a grey report gives the value of the European rule, which its addendum names: presumed an echo (OR-19)"),
 "din3": ((935, 936), "DIN 18040-3", RULE, "the sentence credits the limit to DIN 18040-3"),
 "norme": ((1469,), "la norme handicapé", RULE, "the text says 'la norme handicapé précise' and tells the reader to go beyond it"),
 "ehs": ((610,), "Enthinderungsselbsthilfe 2008", OTHER, "the literature part of the handbook reports the named text"),
 "walter": ((64,), "Walter 1971", OTHER, "'Walter reported, in a 1971 study': what that study recommended"),
 "abnt": ((362,), "ABNT NBR 10152:2017", RULE, "'a norma estabelece'"),
 "crandell": ((365,), "Crandell and Smaldino 2000", OTHER, "the review credits the value to the named work"),
 "asha": ((366,), "ASHA Working Group on Classroom Acoustics 2005", RULE, "the review credits the value to the named working group"),
 "pressalit": ((710, 711), "Pressalit Care 2015", OTHER, "'Pressalit gives'"),
 "t_fach": ((736, 737, 739, 891, 892), "Schweizer Fachstelle (column of Table 1)", OTHER, "Table 1 sets out other works' figures, one column each (page render p0016): this one stands under Schweizer Fachstelle"),
 "t_arjo": ((738, 743), "ArjoHuntleigh (column of Table 1)", OTHER, "Table 1 sets out other works' figures, one column each (page render p0016): this one stands under ArjoHuntleigh"),
 "t_leit": ((740, 742), "Leitfaden barrierefreies Bauen (column of Table 1)", OTHER, "Table 1 sets out other works' figures, one column each (page render p0016): this one stands under Leitfaden barrierefreies Bauen"),
 "t_pres": ((741, 744, 1046), "Pressalit Care (column of Table 1)", OTHER, "Table 1 sets out other works' figures, one column each (page render p0016): this one stands under Pressalit Care"),
 "t_din": ((1045,), "DIN 18040 (column of Table 1)", RULE, "Table 1 sets out other works' figures, one column each (page render p0016): this one stands under DIN 18040"),
 "ies": (tuple(range(1286, 1315, 2)), None, RULE, "the table's column 'Norme IES'; the authors' own values stand in the next column, 'Intensité suggérée'"),
 "tek": ((*range(1797, 1805), *range(1823, 1829)), None, RULE, "stands in the booklet's 'Utdrag fra § 12-9' (excerpt from the regulation), not in its list of the federation's own demands"),
}
# findings already, of a rule's figure: the root type now says so, and the engine reads it (GAP-872)
RULES_ALREADY = {"the figure is a building rule's or a standard's, as echo_of names it":
    (1856, 1870, 1899, 1968, 1969, 1927, 1928, 1929, 2180, 2207, 2208, *range(2210, 2213), 2220, 2221, 2223, 2226, 2228, 2229, *range(2233, 2239),
     2240, 2241, 2248, 2249, 2250, 2254, *range(2294, 2300))}
# the source asks for these itself and takes the figure from a norm: they stay claims (owner 2026-12-07), and the norm is named
ADOPTED = (((1102, 1108, 1109, 1115, 1116, 1128, 1141, 1143, 1179, 1205, 1382), "Code de construction du Québec, in force 7 November 2000",
            "marked (C), which the glossary explains as a requirement taken from that code; the authors extend it to all like places"),
           ((688, 852), "DIN 18040-2", "the cell held the number of an extraction in place of the work's name"),
           ((101,), "Orden VIV/561/2010, art. 14.1 b)", "the row's note says the method reproduces the figures of that order"),
           ((403,), "SIA 500", "the brochure recommends applying the Swiss rule"),
           ((1002,), "Bartenbach, Danler and Groß 2022", "the handbook asks for it in its own words and credits the named work"),
           ((87, 88, 253), "Bbl, artikel 4.30", "the page explains that article"))
def amend(i, f, v, why):
    db.amend_extraction(i, f, v, why, session=S)
n = 0
for rows, work, root, why in FOUND.values():
    for i in rows:
        with db.connect(readonly=True) as c:
            r = c.execute("SELECT figure_role, echo_of, root_type FROM source_value_extractions WHERE extraction_id=?", (i,)).fetchone()
        assert r["figure_role"] == "claim" and (work or r["echo_of"]), (i, dict(r))
        amend(i, "figure_role", "finding", f"GAP-864, checked against the held text: {why}")
        if work and r["echo_of"] != work: amend(i, "echo_of", work, "GAP-864: the work the figure is repeated from")
        if r["root_type"] != root: amend(i, "root_type", root, "GAP-864: the origin is the named work, " + ("a rule or standard" if root == RULE else "whose own basis is not traced"))
        n += 1
for why, rows in RULES_ALREADY.items():
    for i in rows: amend(i, "root_type", RULE, f"GAP-872: {why}")
for rows, work, why in ADOPTED:
    for i in rows: amend(i, "echo_of", work, f"GAP-864: stays the source's own claim; {why}")
print("made findings:", n, "| rule named on findings:", sum(map(len, RULES_ALREADY.values())), "| norm named on claims:", sum(len(a[0]) for a in ADOPTED))
