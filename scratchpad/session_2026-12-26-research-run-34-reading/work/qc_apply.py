"""The adjudicator's corrections of run 34. Resumable: qc_ids.json; the hand fix does nothing when run again."""
from lib import *
import sqlite3
from hand import hand
r = Run("qc_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
one = lambda q, *a: c.execute(q, a).fetchone()[0]
def tail(q, k): t = one(q, k); i = t.find(" || CORRECTED"); return t[i:] if i >= 0 else ""
def cell(key, table, row, why, **sets): r(key, "correct-cell", "--table", table, "--row", row, *[y for k, v in sets.items() for y in ("--set", f"{k}={v}")], "--reason", why)
# 1272: what row 10317 waits for
r("g1272", "add-gap", "--category", "EG", "--priority", "P3", "--parameter", 34, "--jurisdiction", "ITA", "--language", "IT", "--section", "REF-01039",
  "--description", "The 1 percent of the Italian decree of 1989 (REF-01039, point 8.2.1; extraction 10317) cannot be marked as read, though a second reader found it right: for the slope to the side only parts of the decree are on record as read (scan 293), and the mark asks for a reading of the whole. The questions beside the answers on this slope name the decree's figure. Owed: the whole decree read for the slope to the side, then the mark.")
# 1274, 1275: who made REF-01268
MADE = "Local branches of the Danish disabled people's organisations west of Copenhagen, on whose behalf the guide was made. Ulla Kramer wrote the text and signs the foreword for God Adgang, a body that gives information and advice on access and whose use the guide recommends to municipalities (page 12). Claus Sørensen and Erna Christensen, each named with a local branch, edited it. No test and no survey is reported."
for z in ("MOB", "BLIND", "DEAF"): cell("p" + z, "evidence_population_match", f"session_2026-12-26-resea-REF-01268-{z}", "The colophon does not call the writer an access adviser nor the editors members; it gives the body she signs for and the branches they are named with", study_population=MADE)
r("a1268", "correct-source", "--ref-id", "REF-01268", "--contributor", "corp|God Adgang")
# 1278
r("a1269", "correct-source", "--ref-id", "REF-01269", *[y for n in ("Schmidt|Signe Skovgaard", "Lund|Michael", "Lasvill-Mortensen|Klaus", "Mustall|Matilde Sofie") for y in ("--contributor", n)])
# 1279
cell("r1478", "extraction_relations", 1478, "The guide joins the two demands with 'and'; that the mark is therefore no height for things in the way is our reading", stated="inferred")
hand("relation-note-no-writer", "extraction_relations", "relation_id", 1478, "notes", "Our reading: the guide asks that these stands be kept out of the walking areas and, where they are open frames, for this mark as well. It does not itself say that the mark is no height for things that stand out into a way || CORRECTED 2026-12-26 by session_2026-12-26-research-run-34-reading: stated 'named' -> 'inferred': The guide joins the two demands with 'and'; that the mark is therefore no height for things in the way is our reading", "The note gave our reading as the guide's own words")
for i, f, z in ((36293, "--identity", "BLIND"), (36294, "--icf", "b210"), (36295, "--needs", "A-NOSIGHT")):
    if r(f"d{i}", "retire-lens-link", "--link-id", i, "--reason", "Its words stand elsewhere in the guide, and its reason does not fit a rule that keeps stands out of the way"):
        r(f"l{i}", "add-lens-link", "--extraction-id", 10687, f, z, "--basis", "context", "--basis-text", "som kan mærkes med en stok", "--basis-reason", "Our judgment: this half of the sentence names no group. The guide is the association of the blind's, and the other half asks for a mark that can be felt with a cane; a person who sees little or nothing walks into a stand that is in the way")
# 1281
for i in range(35261, 35265): cell(f"l{i}", "extraction_lens_links", i, "The page names people with a movement disability in a complaint, which was not said", basis_reason="Our judgment: the sentence names no group. It stands under a heading on the safety of everybody who goes on foot and calls the strip indispensable to getting about on one's own. The page names people with a movement disability only just before, in a complaint that works on level ways have nearly always served them alone and not blind people; that is no support for this link. What supports it is the review of studies, which found that a wheelchair on ground that slopes to the side takes more force" + tail("select basis_reason from extraction_lens_links where link_id=?", i))
# 1282
for i in (9433, 9466): r(f"c{i}", "amend-extraction", "--extraction-id", i, "--field", "comparator", "--value", "approx", "--reason", "The Danish text says 'ca.', about")
# 1283
cell("g1316", "gaps", "GAP-1316", "It opened with an answer that is no longer shown and was corrected only by tails", description="Whether more than 500 mm beside a door serves people in wheelchairs better is not tested. The figure shown is at least 500 mm, from the guide of five Belgian associations; the 1000 mm a Swedish agency prefers is held beside it. The Norwegian test went up to 500 mm. Table C-4 of it shows that four people had more trouble at 450 or 500 mm than at some smaller distances: three in wheelchairs, two of them powered and one with an added motor, and one with a rollator. One of those in powered wheelchairs could not open the door with 300 mm or less. Owed: a test above 500 mm." + tail("select description from gaps where gap_id=?", "GAP-1316"))
# 1284
r("a1266", "correct-source", "--ref-id", "REF-01266", "--contributor", "corp|Rie Ollendorff Architects")
hand("author-name-no-writer", "evidence_source_authors", "id", 711, "corporate_name", "CSU Slagelse afd. For lys", "The page of the makers (retrieval-log/session_2026-12-26-research-run-33-denmark-da/320c52fd418334c7.html) names the department")
# own: the wheelchair answer on turning space did not name what very heavy people need, though the answer for body size did
D = one("select detail from determination_gates where gate_id=11")
if r("q11", "resolve-determination-gate", "--gate-id", 11, "--rationale", "It named no figure for very heavy people in wheelchairs; written again with what REF-01269 asks for them"):
    r("n11", "raise-determination-gate", "--verdict", "QUESTION", "--parameter-id", 5, "--identity", "MOB", "--icf", "d465", "--needs", "A-REACH", "--detail", D + " Very heavy people need more when others help them: a Danish guide of 2012 asks for 2500 mm where two helpers turn a person in a wheelchair or commode chair. A person who turned a tilted wheelchair alone needed 1750 mm. The guide tried this in a full-size model with three men of 205 to 300 kg, and nobody outside its makers is said to have reviewed it.")
# own: phrases stored as other names of a thing they are only a part or a wider sense of
for i, t, w in ((4011, "NARROWER", "The words name one load a toilet must bear, not the toilet"), (4013, "NARROWER", "The words name one load on a floor, not the floor"), (4038, "BROADER", "The words name any level area, not only the one before a control")): cell(f"t{i}", "term_aliases", i, w, alias_type=t)
r.end()
