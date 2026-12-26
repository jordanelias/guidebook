"""REF-00037 (a housing guide, by its title and authors) held the DOI and ISSN of REF-01239. No verb writes these cells; cleared by hand, each logged."""
from hand import hand
W = "The Crossref record fetched in this session (8d879b4cd6f66fbc.json) gives this identifier to Rouvier and others 2022, held as REF-01239; the lead's own title carries another DOI. Solution: the wrong cell is emptied, so that one work has one number. For a tool: a verb that corrects a lead's identifiers."
for col in ("doi", "issn", "doi_resolution_outcome"): hand("lead-doi-no-correction", "source_locators", "ref_id", "REF-00037", col, None, W)
