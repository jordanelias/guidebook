"""One setting the second reader of the adjudicator's texts found incomplete."""
from hand import *
c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
x, = c.execute("select source_row_key from translations where translation_id = 2024").fetchone()
hand("setting-takes-a-reformat-only", "source_value_extractions", "extraction_id", int(x), "setting", "at the foot of a bed, only in a bedroom with walls and a single door, in homes larger than 35 m2 and for at least one sleeping place there, home of a proposal of 2019 that the federation opposes", "Second reader of the adjudicator's texts: the limit of 35 m2 was left out. Solution: the setting completed")
