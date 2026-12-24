"""Puts back the year of REF-01176 (its emptying, 17:51, got past a rule rightly enforced: test_db_integrity D05) and says what the year is, as for REF-01126. Run once."""
from hand import *
hand("add-source-undated", "evidence_sources", "ref_id", "REF-01176", "pub_year", 2018, "Undoes the emptying of this cell in the same session: a source without DOI must have a year (test_db_integrity D05), and REF-01126 shows how an undated one is held: the PDF's own date, said in the note to be that.")
r = Run("year_ids")
r("note", "amend-source", "--ref-id", "REF-01176", "--field", "notes", "--replacement", "No date is printed: the year is the PDF's own creation date (March 2018), which is that of a scan made for the municipality that publishes it; the sheet itself is older.", "--reason", "The note said nothing of where the year comes from.")
r("g892", "close-gap", "--gap-id", "GAP-892", "--status", "CLOSED-FIXED", "--resolution-kind", "reason", "--resolution-ref", "The writer is right: a year is needed to tell sources without DOI apart. An undated source takes the date of the file, and its note says so (REF-01126, REF-01176).")
r.end()
