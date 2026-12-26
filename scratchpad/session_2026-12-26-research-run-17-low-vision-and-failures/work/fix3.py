"""The saved Norwegian page holds paragraphs 12-1 to 12-18, not 12-1 to 12-12. Resumable: fix3_ids.json."""
from lib import *
r = Run("fix3_ids"); c = json.load(open(W + "/post_ids.json"))["tekc"]["candidate_id"]; s = json.load(open(W + "/scan_ids.json"))["REF-01083.1"]["scan_id"]
y = "The headings of the saved page were counted: it runs to paragraph 12-18."
r("cand", "correct-cell", "--table", "search_candidates", "--row", c, "--set", "notes=Norway's national rule on plan, access and universal design in buildings: located and not read. The page saved in retrieval-log/session_2026-12-07-visual-aids-wayfinding-3 holds paragraphs 12-1 to 12-18, among them doors (12-13), stairs (12-14), railings (12-15), ramps (12-16), glass (12-17), signs and controls (12-18), bathrooms and toilets (12-9) and lifts (12-3). Paragraph 12-6 is REF-01083, read whole on 2026-12-26.", "--reason", y)
r("scan", "correct-cell", "--table", "source_scans", "--row", s, "--set", "notes=Section 12-6 read whole on 2026-12-26, subsections (1) to (6), subsection (5) on dwellings included. The source is this one paragraph; the saved page also holds paragraphs 12-1 to 12-5 and 12-7 to 12-18, which are not this source and were not read. They are staged as a lead.", "--reason", y)
r.end()
