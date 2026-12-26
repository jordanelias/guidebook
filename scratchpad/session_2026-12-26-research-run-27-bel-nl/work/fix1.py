"""The faults of the first reading. A setting takes the words of the reader who named the fault, copied from the answer file; everything else is judged here. Resumable: fix1_ids.json."""
import sqlite3
from lib import *
r = Run("fix1_ids"); X = "source_value_extractions"; c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
inv = {}
for f in "DHC":
    for k, v in json.load(open(f"{W}/row_ids_{f}.json")).items():
        if isinstance(v, dict) and v.get("extraction_id") and "link_id" not in v and not k.endswith(".en"): inv.setdefault(v["extraction_id"], k)
G = {k: i for i, k in inv.items()}
GONE = {G["h6.2"]: "The provision is defined for sliding doors and the sentence is about the hinged front door; written under the handle of a door", G["h20.1"]: "Filed under the entry at a doorway; the sentence is about moving through the whole home and stands now under changes in level",
 G["h21.2"]: "160 cm is the shaft kept free for a lift, not a measure of the car; it stands in the setting of the row on the later lift and in the gap on measures without a quantity", G["h59"]: "Filed under the toilet seat; the sentence is about a socket beside the toilet, which has its own term now",
 G["d45"]: "The quotation held only the first of the two sentences that its English gave; written again with both", G["d55.1"]: "Filed under a seat that folds up, which the source does not say; the rows on the depth and width of the seat say that it must be there"}
OVER = {252: "level difference a ramp steeper than four percent may bridge before it needs a landing; the clause can also be read as the whole height of the ramp, while its report asks for a landing for every 50 cm; building open to the public in Flanders, Belgium, or the shared parts of larger blocks of flats, in the parts built, altered or extended with a permit; binding rule"}
for i, why in GONE.items(): r(f"gone{i}", "retire-extraction", "--extraction-id", i, "--reason", why + " (first reading of run 27)")
for f in ("read_D1", "read_D2", "read_H1", "read_H2"):
    for x in json.load(open(f"{W}/{f}_out.json"))["rows"]:
        if x["ok"]: continue
        for z in x["faults"]:
            if z["field"] == "setting" and x["id"] not in GONE:
                r(f"set{x['id']}", "correct-cell", "--table", X, "--row", x["id"], "--set", "setting=" + OVER.get(x["id"], z["correct"]), "--reason", f"First reading of run 27: {z['problem']}")
for k in ("d20.1", "d20.2", "d22.1", "d22.2"): r("cmp" + k, "amend-extraction", "--extraction-id", G[k], "--field", "comparator", "--value", "=", "--reason", "The article gives the size of the landing plainly, without 'at least', which it writes for its other least values (first reading of run 27)")
for i, v in ((30, "vijf procent"),): r(f"vaw{i}", "amend-extraction", "--extraction-id", i, "--field", "value_as_written", "--value", v, "--reason", "The source writes the number in words (first reading of run 27)")
for k in ("c2.1", "c2.2"):
    r("role" + k, "amend-extraction", "--extraction-id", G[k], "--field", "figure_role", "--value", "finding", "--reason", "The sentence reports and asks for nothing (first reading of run 27)")
    r("rr" + k, "amend-extraction", "--extraction-id", G[k], "--field", "root_ref_id", "--clear", "--reason", "A finding without a named study has no root")
    r("rt" + k, "amend-extraction", "--extraction-id", G[k], "--field", "root_type", "--value", "untraced", "--reason", "A finding without a named study, as the row beside it")
i = G["h24"]
r("d640", "add-lens-link", "--extraction-id", i, "--icf", "d640", "--basis", "context", "--basis-text", "wasmachine en de droger", "--basis-reason", "It concerns how a person does the laundry from a wheelchair")
for l, code in c.execute("select link_id, icf_code from v_live_lens_links where extraction_id=? and icf_code='d630'", (i,)).fetchall(): r(f"rl{l}", "retire-lens-link", "--link-id", l, "--reason", "The sentence is about the washing machine and the dryer, not about cooking (first reading of run 27)")
for k in ("c7", "c9"):
    t = [z["correct"] for x in json.load(open(W + "/read_H2_out.json"))["rows"] if x["id"] == G[k] for z in x["faults"] if z["field"] == "english"][0]
    r("en" + k, "record-translation", "--source-table", X, "--source-column", "claim_text", "--source-row-id", G[k], "--target-language", "EN", "--stage", "judgment", "--text", t, "--translator-kind", "model", "--translator-name", "Claude, first reading instance of run 27", "--supersedes", c.execute("select translation_id from translations where source_table=? and source_column='claim_text' and source_row_key=? and superseded_by_translation_id is null", (X, str(G[k]))).fetchone()[0])
al = [v for k, v in json.load(open(W + "/term2_ids.json")).items() if k == "H h6 verticale handgreep.al"][0]
r("alv", "correct-cell", "--table", "term_aliases", "--row", al.get("form_id"), "--set", "alias_type=BROADER", "--reason", "The phrase names an upright handle of any door; the term is defined for sliding doors")
N = "Read whole on 2026-12-26 in the text that the Flemish law service serves as valid on that day, with the report to the government that stands before it. The derived text loses the report from the middle of its text on article 19 to its end, because the page writes a bare smaller-than sign there; that part was read from the saved page itself. The drawings of the report are left out by the service. The rule holds for buildings open to the public above 150 square metres, in the parts built, altered or extended with a permit; flats and rooms only in larger blocks and only in the shared parts; small buildings only for their entrance; protected monuments not at all; article 33 lets the authority allow departures. The rule and its report differ in places: slopes of 7 percent from 25 to 35 cm in the report and 6.25 in the article; free height at doors 2.10 m and 2.09 m; free wall beside a door 45 cm finished and 50 cm unfinished in the report, the other way about in the article. Not recorded: articles on permits, advice and dates, and the measures before finishing."
r("scan", "correct-cell", "--table", "source_scans", "--row", json.load(open(W + "/scan_ids.json"))["REF-00995"]["scan_id"], "--set", "notes=" + N, "--reason", "The note said that the report breaks off on the live page too; it does not, the derived text does")
r.end()
