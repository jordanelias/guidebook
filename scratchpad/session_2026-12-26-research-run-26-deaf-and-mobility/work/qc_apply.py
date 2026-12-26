"""The adjudicator's corrections of run 26, on the scratch copy. Resumable: qc_ids.json. recompute.py open before_2.json has run before it, since three figures of ramp slope change."""
from lib import *
import sqlite3
os.environ["WHO"] = "Claude, adjudicator of run 26"
r = Run("qc_ids")
def cell(sql, *a): return sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True).execute(sql, a).fetchone()[0]
X = "source_value_extractions"
# 1101: a movable ramp into a train is a thing that belongs to boarding a train, and the like row 4066 (18 %, REF-01192) stands under "ramp"
q = cell(f"select claim_text from {X} where extraction_id=4552")
r("x4552", "retire-extraction", "--extraction-id", 4552, "--reason", "Critic of run 26, finding 1101: the slope of a movable ramp from a platform into a train governed the slope of ramps at buildings. Written again under 'ramp', where the like figure of the European rule stands (extraction 4066)")
r("n4552", "add-extraction", "--ref-id", "REF-01203", "--provision-term-id", "TERM-089", "--claim-type", "qualitative", "--claimed-value", "the maximum gradient allowed should be 8%", "--claim-text", q, "--jurisdiction", "EU", "--setting", "movable ramp from a station platform into a train; asked for until boarding is level; its slope, not that of a ramp at a building", "--source-section", "Part 1, Level access and boarding aids, PDF p. 10", "--extraction-method", "full-read", "--figure-role", "claim", "--root-type", "committee_assertion", "--root-ref-id", "REF-01203", "--measurement-paradigm", "stated_unmeasured", "--device-class", "not_device_scoped", "--relation", "none", "--identity", "MOB", "--icf", "d465", "--needs", "A-EFFORT", "--lens-basis", "context", "--lens-basis-text", "for platform ramps, the maximum gradient allowed should be 8%", "--lens-basis-reason", "Concerns people who push or drive a wheelchair or walk with difficulty: a slope costs effort and is hard to control", "--lens-connection-ref", "REF-01161")
# my own finding: one sentence of the Japanese ordinance held twice
r("x24", "retire-extraction", "--extraction-id", 24, "--reason", "The same sentence, figure and place as extraction 8188, which run 26 wrote on reading the ordinance whole and which carries the groups; one of the two had to go")
# 1099: the words that show the effort stand in the sentence before the demand
for l, x, w in ((25538, 94, "Det kräver kraft i armarna och stor manöverskicklighet"), (25540, 447, "Det kräver kraft i armarna och stor manöverskicklighet")):
    why = "Critic of run 26, finding 1099: the single word for wheelchair does not show that a slope is an effort; the words of the same paragraph (3:1222) on strength in the arms do"
    r(f"l{l}", "retire-lens-link", "--link-id", l, "--reason", why)
    r(f"k{x}", "add-lens-link", "--extraction-id", x, "--needs", "A-EFFORT", "--basis", "named_in_text", "--basis-text", w)
# 1102
from hand import hand
hand("no-verb-for-pmcid", "evidence_sources", "ref_id", "REF-01250", "pmcid", "PMC4762878", "Finding 1102: the number stands in the address the article was read at (retrieval-log, 488eb340804cb57f.html); no verb writes this field on a source already held. Solution: correct-source to take the number from the saved page.")
r("s668", "amend-search", "--exec-id", 668, "--append-note", "The study in the simulated cafeteria is of 2015, not 2016.")
# population of REF-01250
M = "session_2026-12-26-resea-REF-01250-DEAF"
r("m1", "amend-population-match", "--match-id", M, "--match-grade", "PARTIAL", "--reason", "Deaf people who sign and people with implants are part of this group and were not tested, and the room was simulated; the like tests (REF-01194, REF-01243) are graded partial for that")
r("m2", "correct-cell", "--table", "evidence_population_match", "--row", M, "--set", "sample_size=28", "--reason", "The 18 hearing people are the comparison group and are not counted, as for REF-01194")
# relations
r("r1053", "relate-extraction", "--from", 8199, "--relation", "insufficient", "--to-extraction", 8198, "--repoint", "--old-label", "1500mm x 1500mm")
r("r1068", "correct-cell", "--table", "extraction_relations", "--row", 1068, "--set", "to_kind=unnamed", "--set", "stated=unnamed", "--reason", "The guide tested nobody, so it has no sample of its own")
r("a3718", "correct-cell", "--table", "term_aliases", "--row", 3718, "--set", "alias_type=BROADER", "--reason", "The guide says spy hole viewers and does not ask for a wide angle, which the term does")
# groups
r("l8222", "add-lens-link", "--extraction-id", 8222, "--needs", "A-STABLE", "--basis", "context", "--basis-text", "problems experienced by wheelchair users", "--basis-reason", "A wheel or a foot slips on a wet slope")
r("l8180", "add-lens-link", "--extraction-id", 8180, "--needs", "A-EFFORT", "--basis", "context", "--basis-text", "蹴上げの寸法", "--basis-reason", "A low step costs less effort for people who walk with difficulty")
# article 18
if "sc272" not in r.d:
    n = cell("select notes from source_scans where scan_id=272"); a = "the readings for special and agreed buildings (articles 18 and 19)"; assert a in n
    n = n.replace(a, "the reading for agreed buildings (article 19)") + " For the buildings that the law obliges (special specified buildings, public primary schools and the like apart) article 18 reads 'used by many people' as 'used by the general public, or mainly by old or disabled people', and in article 7 paragraph 3 as 'used mainly by old or disabled people'; there the lifts for the general public come under paragraphs 4 and 5, which it leaves as they are."
else: n = ""
r("sc272", "correct-cell", "--table", "source_scans", "--row", 272, "--set", "notes=" + n, "--reason", "What article 18 changes, said once for all rows; no figure changes by it")
r.end()
