"""The row of 2026-09-16 that said the study states no slope. Resumable: post0_ids.json."""
from lib import *
r = Run("post0_ids")
r("x13", "retire-extraction", "--extraction-id", 13, "--reason", "It said that the study never states the slope it used. That was read in the abstract alone. The full text (table 2, page 3 of the article) gives 6 percent for the treadmill and 12 percent over 0.4 m for the short ramp; rows of 2026-12-27 hold them.")
r.end()
