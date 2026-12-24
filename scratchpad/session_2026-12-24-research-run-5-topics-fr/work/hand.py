"""One cell changed by hand on the scratch copy, logged: hand(issue_key, table, key column, key, column, new value, reason)."""
import sqlite3
from lib import *
def hand(k, table, pk, row, col, after, reason):
    p = f"{R}/scratchpad/{S}/spot-repairs.jsonl"; c = sqlite3.connect(os.environ["GUIDEBOOK_DB_PATH"])
    before = c.execute(f"SELECT {col} FROM {table} WHERE {pk}=?", (row,)).fetchone()[0]
    if before == after: return
    c.execute(f"UPDATE {table} SET {col}=? WHERE {pk}=?", (after, row)); c.commit()
    back = c.execute(f"SELECT {col} FROM {table} WHERE {pk}=?", (row,)).fetchone()[0]; assert back == after
    open(p, "a", encoding="utf8").write(json.dumps(dict(issue_key=k, model="claude-opus-5-6", table=table, row_key=str(row), column=col, before=before, after=after, statement=f"UPDATE {table} SET {col}=? WHERE {pk}={row!r}", reason=reason, recheck=f"read back as {str(back)[:80]}"), ensure_ascii=False) + "\n"); print(table, row, col)
if __name__ == "__main__":
    rows = json.load(open(W + "/row_ids.json"))
    for tag, new, why in (
     ("b.shelter", "entrance of a house; suggested as an option", "'If possible' misread the French 'Eventuellement', which offers an option"),
     ("b.carspace", "space kept for the car, when choosing where to build", "The passage stands in the chapter on where to build, not on the house itself"),
     ("b.door220", "in front of a door to be opened, in a space about 1.20 m wide; length from the door to the back of the wheelchair. The drawing shows the door pulled towards the person; the words do not say it", "That the door opens towards the person is seen in the drawing only"),
     ("b.door120", "in front of a door to be opened: width of the space where 2.20 m of length is needed. The drawing shows the door pulled towards the person; the words do not say it", "That the door opens towards the person is seen in the drawing only")):
        hand("setting-takes-a-reformat-only", "source_value_extractions", "extraction_id", rows[tag]["extraction_id"], "setting", new, "Second reader of the translations: " + why + ". Solution: the setting reworded")
