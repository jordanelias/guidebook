"""The adjudicator's row repairs, on the database GUIDEBOOK_DB_PATH names (qc-report.md says why). Resumable: adjudicate_ids.json.
read_G_out.json is the adjudicator's own second look at every figure a reader had faulted, and at its fourteen siblings, as the rows stand."""
import sqlite3
from lib import *
r = Run("adjudicate_ids"); X = "source_value_extractions"; G = f"scratchpad/{S}/work/read_G_out.json"; A = "Adjudicator: "
c = sqlite3.connect(os.environ["GUIDEBOOK_DB_PATH"]); c.row_factory = sqlite3.Row
one = lambda i: c.execute(f"select * from {X} where extraction_id=?", (i,)).fetchone()
# roles: what a source asks for itself is a claim (GAP-864, 2026-12-24, later than the reasons in these notes)
for i in (18, 26, 29, 33, 35, 458):
    r(f"role{i}", "amend-extraction", "--extraction-id", i, "--field", "figure_role", "--value", "claim", "--reason",
      A + "the second reader is right: the source asks for this itself and reports nobody else's figure; its limits stand in the setting.")
# harms the second reader named
for i, what, kind in ((39, "boarding ramps and entrance features of public spaces", "unnamed"), (43, "gravel trail steeper than 9.01%", "unnamed"),
                      (456, "移動等円滑化基準（義務基準）", "unnamed")):
    r(f"short{i}", "relate-extraction", "--from", i, "--relation", "insufficient", "--to-label", what, "--to-kind", kind, "--stated", "unnamed", "--quote", one(i)["claim_text"])
    r(f"harm{i}", "correct-cell", "--table", X, "--row", i, "--set", "harm_finding=1", "--reason", A + "the source says that this keeps disabled people out or fails them.")
# 608.2.2.1 has an exception that neither the writer nor the reader gave: left preliminary for another reader
for i in (2714, 2715):
    r(f"set{i}", "correct-cell", "--table", X, "--row", i, "--set", f"setting={one(i)['setting']}; an accessible washbasin may stand on one 760 mm side of it, not on the side of the controls or the seat",
      "--reason", A + "the exception in 608.2.2.1 was left out.")
# the register
d = c.execute("select description from gaps where gap_id='GAP-969'").fetchone()[0]
r("gap969", "correct-cell", "--table", "gaps", "--row", "GAP-969", "--set", "description=" + d.replace("180 figures, listed in work/unread.json", "listed in work/unread.json and given to "
  "four readers. That list missed the figures of runs 10 to 13 that no reader's file names and those the adjudicator of runs 1 to 3 wrote; two more readers have them (work/read_E.json, read_F.json)"),
  "--reason", A + "the count and the coverage were wrong (critic, findings 5, 6 and 12).")
for g, t in (("GAP-528", "Closed after all: the owner's answer on a cell in the recorder's own words that misstates the source is \"Yes, you can correct in place\" (2026-11-20, GAP-368), later than OR-3. "
              "correct-cell does it, keeps the old words in the notes, and puts a verified figure back to preliminary until it is read again (commit bb79b11)."),
             ("GAP-970", "The audit is deleted in commit bb79b11: CORRECTED is the only state any writer gives, so nothing could fail it."),
             ("GAP-971", "Commit bb79b11 also reads a gap that a logged search was run to close, of whatever kind."),
             ("GAP-968", "39 and 41 also say in their value what their quote does not: 39 joins a second sentence that is not quoted, 41 drops 'often'. To be put right when they are filed anew. 39, 43 and 456 are marked as harms since 2026-12-25.")):
    r("note" + g, "amend-gap", "--gap-id", g, "--append-note", t)
# standing
if os.path.exists(R + "/" + G):
    for x in json.load(open(R + "/" + G))["rows"]:
        r(f"st{x['id']}", "amend-extraction", "--extraction-id", x["id"], "--field", "extraction_status", "--value", "verified" if x["ok"] else "preliminary", "--reason",
          f"Read again as it stands by an instance that wrote none of it ({G}).")
r.end()
