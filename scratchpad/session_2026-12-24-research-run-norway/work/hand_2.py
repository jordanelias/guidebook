"""Three settings the second reader of the adjudicator's texts found misleading; argument 'show' prints them."""
from hand import *
c = sqlite3.connect(os.environ["GUIDEBOOK_DB_PATH"]); x = {t: int(c.execute("select source_row_key from translations where translation_id=?", (t,)).fetchone()[0]) for t in (1760, 1768, 1783)}
s = {t: c.execute("select setting from source_value_extractions where extraction_id=?", (e,)).fetchone()[0] for t, e in x.items()}
if sys.argv[1:] == ["show"]: print(json.dumps(s, ensure_ascii=False, indent=1)); sys.exit()
NEW = json.load(open(W + "/hand_2.json"))
for t, (new, why) in NEW.items(): hand("setting-takes-a-reformat-only", "source_value_extractions", "extraction_id", x[int(t)], "setting", new, "Second reader of the adjudicator's texts: " + why + ". Solution: the setting reworded")
