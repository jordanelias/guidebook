"""The adjudicator's corrections of run 23, on the scratch copy. Resumable: qc_ids.json. The new row stands in rows_Q.txt and is written by load.py."""
from lib import *
os.environ["WHO"] = "Claude, adjudicator of run 23"
r = Run("qc_ids"); T = "source_value_extractions"; L = f"retrieval-log/{S}/"
# 1045, 1046: figures of earlier studies on sighted people, not this study's own
for i in (7643, 7654):
    r(f"rt{i}", "amend-extraction", "--extraction-id", i, "--field", "root_type", "--value", "untraced", "--reason", "Critic, finding 1045: the figure is an earlier study's, which was not read; as for the run's other figures taken from another work.")
    r(f"rr{i}", "amend-extraction", "--extraction-id", i, "--field", "measurement_paradigm", "--value", "stated_unmeasured", "--reason", "Critic, finding 1045: repeated here, not measured in this study.")
for k in (26188, 26190, 26221, 26223): r(f"l{k}", "retire-lens-link", "--link-id", k, "--reason", "Critic, finding 1045: sighted people with goggles were tested, nobody who is blind or has low vision and nobody without sight; the link to seeing (b210) stays, since blurred sight is what was tried.")
# 1047: journal, volume and issue from the logged Crossref records
for ref, fs in (("REF-01243", ("journal_name", "volume")), ("REF-01244", ("journal_name", "volume", "issue"))):
    r("j" + ref, "correct-source", "--ref-id", ref, *[y for f in fs for y in ("--field", f)], "--log-session", S)
# 1048: the item of the Canadian association, listed and not opened
r("c651", "add-candidate", "--exec-id", 651, "--disposition", "PENDING-VERIFICATION", "--title", "Item 1201 in the shop of the Canadian association of occupational therapists (the list gives no title)", "--locator", "https://caot.ca/client/product2/1201/item.html", "--surfaced-in", L + "de402041e2b73fce.json", "--surfaced-quote", "https://caot.ca/client/product2/1201/item.html", "--notes", "Not read. The list gives an address and no title, so what it is about is not known. A document of the professional body: tier 2 if it names its studies or gives its results, tier 5 if it does not (OD-181).")
r("g1168", "amend-gap", "--gap-id", "GAP-1168", "--append-note", "The search of 2026-12-26 for occupational therapists' work did list one item of the Canadian association of occupational therapists (caot.ca, item 1201). It was not opened and the list gives no title, so nothing is known yet of what it says. It is now among the leads to read.")
# 1049: the scale of the contrast
r("g1169", "amend-gap", "--gap-id", "GAP-1169", "--append-note", "The article does not say how it reckons its contrasts of 0.25 and 0.82. They are not points of light reflectance and must not be set beside figures in points; the words of the finding can be read beside them, the two numbers cannot.")
# 1052: the American journal
r("c643", "add-candidate", "--exec-id", 643, "--disposition", "PENDING-VERIFICATION", "--title", "Article 10.3766/jaaa.17128 (the list gives no title)", "--locator", "https://doi.org/10.3766/jaaa.17128", "--surfaced-in", L + "f307f88e19ae4e66.json", "--notes", "Not read. Listed by the search on telecoil against microphone; the list gives an address at thieme-connect.de and no title.")
r("n643", "amend-search", "--exec-id", 643, "--append-note", "10.3766/jaaa.17128 is an article at thieme-connect.de, not the Polish paper; the Polish paper is another result of the same list (journals.pan.pl). Both now stand among the leads.")
# 1054: the hour of the look-up, from the retrieval log (604c29e2fba3f62f.json, 09:32:47)
import sqlite3
def cell(sql, *a): return sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True).execute(sql, a).fetchone()[0]
r("m301", "correct-cell", "--table", "citation_mining", "--row", "assistive-listening-systems/EU-301", "--set", "notes=" + cell("select notes from citation_mining where local_ref_id='EU-301' and slug='assistive-listening-systems'").replace("[forward 2026-12-26 09:35]", "[forward 2026-12-26 09:32]"), "--reason", "Critic, finding 1054: the saved look-up (604c29e2fba3f62f.json) was made at 09:32, not 09:35.")
# grade of REF-01243 stands; its limits are said beside it
r("p1243", "correct-cell", "--table", "evidence_population_match", "--row", cell("select match_id from evidence_population_match where ref_id='REF-01243'"), "--set", "mismatch_note=" + cell("select mismatch_note from evidence_population_match where ref_id='REF-01243'") + " Their hearing was not measured, and 7 of the 12 came back for the second session.", "--reason", "Adjudicator: the limits the authors state belong beside the grade.")
# point 4 of the brief: figures of the same passages that hold under the same conditions
for f, t in ((2749, 7668), (2750, 7668), (3039, 7669), (3039, 7670)):
    q = cell("select claim_text from source_value_extractions where extraction_id=?", f)
    r(f"{f}>{t}", "relate-extraction", "--from", f, "--to-extraction", t, "--relation", "condition_on", "--stated", "named" if t == 7670 else "inferred", "--quote", q)
# the Crossref record misspells the journal; the article itself prints the right name
from hand import hand
hand("journal-name-misspelt-in-crossref", "evidence_sources", "ref_id", "REF-01244", "journal_name", "Investigative Ophthalmology & Visual Science", "The Crossref record, from which correct-source takes the name, writes Opthalmology and a web code for the sign &; the article prints Investigative Ophthalmology & Visual Science (a62cb7ae8d5158ae.pdf, page 1). correct-cell does not reach the cell. Solution: correct-source to take the name from another saved record of the same article.")
r.end()
