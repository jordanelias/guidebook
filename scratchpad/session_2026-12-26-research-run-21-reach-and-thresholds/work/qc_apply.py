"""Corrections of the adjudicator of run 21, each with its reason. Resumable: qc_ids.json. The rows come out in qc_rows.json for the last reader."""
import sqlite3
from lib import *
os.environ["WHO"] = "Claude, adjudicator of run 21"
r = Run("qc_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
one = lambda q, *a: c.execute(q, a).fetchone()[0]
def cell(k, table, row, col, val, why):
    if k not in r.d: r(k, "correct-cell", "--table", table, "--row", row, "--set", f"{col}={val}", "--reason", why)
def amend(k, i, f, v, why): r(k, "amend-extraction", "--extraction-id", i, "--field", f, *(["--value", v] if v else ["--clear"]), "--reason", why)
K, V, P, A = "REF-01237", "REF-01239", "REF-01238", "REF-00468"
# 985: the test did not try the rule's figure. No verb withdraws a relation, so the row goes and is written again without it.
r("x4177", "retire-extraction", "--extraction-id", 4177, "--reason", "Adjudication, finding 985: its relation 'confirms' to the rule's 457 mm (row 4155) is wrong. The report tried 800, 406 and 508 mm at that place, not 457 mm, and compared two doors that also differ in width; that 457 mm is acceptable beside a recessed door is the authors' conclusion. Written anew without the relation.")
n = r("n4177", "add-extraction", "--ref-id", A, "--parameter-id", 30, "--claim-type", "numerical", "--claimed-value", "406", "--claimed-unit", "mm", "--claim-text",
      "The lack of differences between the findings for the passage task on the pull sides of Doors 1, 800 mm (31.5 in.) latch clearance, and Door 2, 406 mm (16 in.) latch clearance, demonstrate that an 457 mm (18 in.) clearance required in recessed doors is acceptable although we do not have data to demonstrate whether the 305 mm (12 in.) latch clearance on other doors is satisfactory.",
      "--jurisdiction", "USA", "--setting", "beside the latch on the pull side of a tested door of 1040 mm clear opening without a closer; going through was no harder than at a door of 825 mm with 800 mm there; closing the door is not meant; the authors conclude from it that the 457 mm asked for beside recessed doors is acceptable, a figure they did not test",
      "--extraction-method", "full-read", "--figure-role", "finding", "--root-type", "measurement_primary", "--root-ref-id", A, "--measurement-paradigm", "field_observation", "--device-class", "mixed", "--source-section", "4.3.9, PDF p. 114 (report p. 110)",
      "--identity", "MOB", "--icf", "d465", "--needs", "A-REACH", "--lens-basis", "study_participants", "--lens-basis-text", "wheeled mobility device", "--relation", "none")
if n: r("n4177.d445", "add-lens-link", "--extraction-id", n["extraction_id"], "--icf", "d445", "--basis", "study_participants", "--basis-text", "wheeled mobility device")
# 993
amend("p4155", 4155, "measurement_paradigm", "stated_unmeasured", "Adjudication, findings 985 and 993: the 457 mm is the rule's; the report did not measure it. The row 4177 named above was withdrawn: its test did not try 457 mm, so nothing recorded confirms this figure.")
# 986
W86 = "Adjudication, finding 986: the sentence credits the finding on height to an earlier study (reference 7: Pajon, Bazinet, Leblond and others, RESNA 2021), which is not held; this paper tests each height by itself and gives no comparison of heights."
amend("e7410", 7410, "echo_of", "Pajon et al. 2021", W86); amend("t7410", 7410, "root_type", "untraced", W86); amend("r7410", 7410, "root_ref_id", None, W86)
r("g1096", "amend-gap", "--gap-id", "GAP-1096", "--append-note", "That the shaking of a powered wheelchair grows with the height of the threshold is credited by REF-01238 to an earlier paper of the same team (Pajon and others, RESNA 2021, its reference 7), which was not read; REF-01238 itself does not compare the heights.")
# 987
r("c1237", "correct-source", "--ref-id", K, "--contributor", "corp|Edinburgh Napier University")
# 988
cell("y1237", "evidence_sources", K, "pub_year_note", "2023 is the date on the cover (November 2023). By its revision record the text held is the final issue of 19 December 2024, and the draft was of 14 November 2023; the publisher's page is dated 9 July 2025, and OpenAlex gives 2025.", "Adjudication, finding 988: three dates are given for this report.")
if "s1237" not in r.d:
    i, o = c.execute("select scan_id, notes from source_scans where ref_id=? order by scan_id desc", (K,)).fetchone()
    cell("s1237", "source_scans", i, "notes", o + " Its pages say 'Restricted' and that it is not to be shown without consent; the body that commissioned it, Transport Scotland, has put it on its public site, from which it was read.", "Adjudication, finding 988.")
# own finding, on what the critic did not reach (finding 1003): the review and two of its studies are both held
r("g2x", "add-gap", "--category", "EG", "--priority", "P2", "--section", "stair-ramp-threshold-biomechanics-accessibility", "--description", "The review REF-01239 takes in two studies that are held as sources of their own: REF-00979 (its reference 24) and REF-00983 (its reference 7). What it says of slopes (extractions 7399, 7400 and 7401) rests in part on them, so they and the review are not independent of one another, and an answer on ramp slope must not count them as separate support. No cell of the rows can say this yet, because a row names one other work only.", "--parameter", 3, "--language", "EN", "--identity", "MOB")
# 989
r("l37", "update-locator", "--ref-id", "REF-00037", "--status", "REFERENCE-ONLY")
r("g1117", "amend-gap", "--gap-id", "GAP-1117", "--append-note", "REF-00037 is a lead to another work, the Inclusive Housing Design Guide, as its title and authors say; only its DOI cell is wrong. It was set back to REFERENCE-ONLY. What is still wanted is a way to correct the DOI of a lead: DOIs stand on wrong leads elsewhere too (REF-00054, REF-00063, REF-00148).")
# 990
F627 = f"retrieval-log/{S}/f58cf5713b9b4e33.json"; U = "https://www.scope.org.uk:443/scope/media/files/research-and-policy/supermarket-consumer-affairs/big-hack-supermarkets-report.pdf"
k = r("cand", "add-candidate", "--exec-id", 627, "--found-under-slug", "threshold-and-level-access", "--suggested-slug", "accessible-design-failures-poor-performance", "--disposition", "PENDING-VERIFICATION", "--title", "Big Hack supermarkets report (Scope; title from the address)", "--locator", U, "--locator-status", "UNVERIFIED", "--tier-guess", 3, "--notes", "Not read. A report of the charity Scope on supermarkets; whether disabled people wrote it is not known.", "--surfaced-in", F627, "--surfaced-quote", U)
cell("g1098", "gaps", "GAP-1098", "description", "Four searches in English on 2026-12-26, one wording each, on reach and controls (622, 625) and on thresholds and level entrances (627, 630): no work was found that is known to be by an organisation of disabled people, and no guideline of a professional body of occupational therapists that could be read. Listed and not read, their authors not known from the list: a report by Lewis in the disability studies archive at Leeds (candidate 823), a report on access in Southampton and a report of the charity Scope on supermarkets (both staged). The document on home assessment of the Canadian association of occupational therapists was read earlier (candidate 86): two pages, no slope for ramps. The American guideline on home modification is for members only. Thin, not proven absent.", "Adjudication, finding 990: the lists hold a document of a professional body and reports whose authors they do not show.")
# 991
r("s628", "amend-search", "--exec-id", 628, "--append-note", "The list gives no year for the review on environmental interventions against falls, and does not say that the PubMed entry and the Cochrane page (CD013258) are the same work; the year 2023 above is not from the list.")
# 992: only where the source does name a kind of thing the table has a word for
cell("rel930", "extraction_relations", 930, "to_kind", "standard", "Adjudication, finding 992: what falls short is the rules for public buildings; the source does not say which.")
# own findings
cell("s7383", "source_value_extractions", 7383, "setting", "kerb as the edge of the footway, found with a cane; streets of Edinburgh and other Scottish places as ten disabled people described them in online interviews and on five visits; the conclusion of the report says that the height of the kerb plays a crucial role for users of a cane (PDF p. 69)", "Adjudication: the report says the opposite elsewhere, which row 7385 noted and this row did not.")
if "conf" not in r.d:
    ev = one("select evidence from conflicts where conflict_id='CONF-0003'"); OLD = "a kerb need only be found, whatever its height (7383);"; assert ev.count(OLD) == 1
    r("conf", "update-conflict", "--conflict-id", "CONF-0003", "--evidence", ev.replace(OLD, "a kerb need only be found, whatever its height (7383), though the study's conclusion says that the height plays a crucial role for users of a cane (7385);"))
r("h7457", "relate-extraction", "--from", 7457, "--relation", "insufficient", "--to-label", "The existing provision", "--to-kind", "unnamed", "--stated", "unnamed", "--quote", "A particular difficulty occurred for those")
if "h7457" in r.d: cell("hf7457", "source_value_extractions", 7457, "harm_finding", "1", "Adjudication: the sentence reports a difficulty with the kerbs of rebuilt streets for people who move with great difficulty and for people who see very badly; only the former had it in a row (7456).")
cell("m1237", "evidence_population_match", one("select match_id from evidence_population_match where ref_id=? and target_population='DEAF'", K), "mismatch_note", "None was chosen for deafness alone; the report says that hearing raised no great trouble with kerbs. The count of four is that of table 3-1; section 4.5 says that the user of a guide dog wears hearing aids too, which the table does not.", "Adjudication: the report counts hearing loss differently in two places.")
for i in (7383, 7410, 7457, 7469, 4155):
    if one("select extraction_status from source_value_extractions where extraction_id=?", i) != "preliminary": amend(f"prelim{i}", i, "extraction_status", "preliminary", "Adjudication: its cells or its relation were changed; it is to be read again.")
r.end()
from export import one as row
ids = sorted([4155, 7383, 7410, 7457, 7469] + ([n["extraction_id"]] if n else []))
json.dump({"rows": [row(i) for i in ids]}, open(W + "/qc_rows.json", "w"), ensure_ascii=False, indent=0); print("rows", ids)
