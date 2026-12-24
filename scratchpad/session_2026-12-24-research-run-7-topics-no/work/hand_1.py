"""Three settings the second reader of the adjudicator's texts found incomplete."""
from hand import *
import sqlite3
c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True)
ADD = {1904: "; the door is opened towards the person; one rollator user met the trouble already with 25 cm between door and wall, in a corridor of 130 cm", 1914: "; the report goes on that about 18 % are always or often worried that they would not hear the fire alarm, and some about the telephone, the doorbell or children calling", 1916: "; hardest with regard to sound quality"}
for t, a in ADD.items():
    x, s = c.execute("select e.extraction_id, e.setting from translations t join source_value_extractions e on e.extraction_id = t.source_row_key where t.translation_id = ?", (t,)).fetchone()
    if a not in s: hand("setting-takes-a-reformat-only", "source_value_extractions", "extraction_id", x, "setting", s + a, "Second reader of the adjudicator's texts: the setting left this out. Solution: the setting completed")
