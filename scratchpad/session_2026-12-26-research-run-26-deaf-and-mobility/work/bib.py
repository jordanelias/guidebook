"""Bibliographic fields of REF-01250 from the logged Crossref record. Resumable: bib_ids.json."""
from lib import *
r = Run("bib_ids")
r("b", "correct-source", "--ref-id", "REF-01250", *[y for f in ("volume", "issue", "pages", "journal_name", "publisher", "issn") for y in ("--field", f)], "--log-session", S)
r.end()
