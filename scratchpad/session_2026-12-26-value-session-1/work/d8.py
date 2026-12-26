"""What an ordinary reader of the page met and could not use. Resumable: d8_ids.json."""
from lib import *
r = Run("d8_ids"); why = "The page showed only 'Door width 85 cm' under what fails; what happened stood in the note. Read from the bars of the figure, as the note says"
def cell(k, i, v): r(k, "correct-cell", "--table", "source_value_extractions", "--row", i, "--set", "setting=" + v, "--reason", why)
cell("c3102", 3102, "door of a kitchen built to the standard, ten wheelchair users aged 60 to 77 making lunch: as observed, four had no problem, four a minor one and two a severe one; by their own account six had none, one a minor one and three a severe one")
cell("c3103", 3103, "door of a kitchen built to the standard, ten rollator users aged 69 to 88 making lunch: as observed, eight had no problem and two a minor one; by their own account nine had none and one a minor one")
r("def", "amend-term", "--term-id", "TERM-021", "--field", "definition", "--replacement", "Width left to pass through when an accessible door stands open, clear of its leaf", "--reason", "Said in plain words; the meaning, the clear opening, is unchanged")
r.end()
