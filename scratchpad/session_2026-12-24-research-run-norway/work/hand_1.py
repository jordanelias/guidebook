"""Two settings the second reader of the translations found too narrow."""
from hand import *
rows = json.load(open(W + "/row_ids.json")); PUB = "toilet and bathroom in a building for the public or a workplace"
hand("setting-takes-a-reformat-only", "source_value_extractions", "extraction_id", rows["c.pillow"]["extraction_id"], "setting", "technical aids; the guide names no place", "Second reader: the guide lists the alarm clock among technical aids and names neither a bedroom nor a hotel. Solution: the setting reworded")
hand("setting-takes-a-reformat-only", "source_value_extractions", "extraction_id", rows["b.armheight"]["extraction_id"], "setting", PUB + ": support rails on both sides of the toilet", "Second reader: that the rails fold is not in the passage quoted. Solution: the setting reworded")
