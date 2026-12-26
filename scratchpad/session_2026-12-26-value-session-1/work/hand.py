"""One cell changed by hand on the scratch copy, logged: hand(issue_key, table, key column, key, column, new value, reason)."""
import sqlite3
from lib import *
def hand(k, table, pk, row, col, after, reason):
    p = f"{R}/scratchpad/{S}/spot-repairs.jsonl"; c = sqlite3.connect(os.environ["GUIDEBOOK_DB_PATH"])
    before = c.execute(f"SELECT {col} FROM {table} WHERE {pk}=?", (row,)).fetchone()[0]
    if before == after: return
    c.execute(f"UPDATE {table} SET {col}=? WHERE {pk}=?", (after, row)); c.commit()
    back = c.execute(f"SELECT {col} FROM {table} WHERE {pk}=?", (row,)).fetchone()[0]; assert back == after
    open(p, "a", encoding="utf8").write(json.dumps(dict(issue_key=k, model=os.environ.get("WHO", "Claude, author instance of value session 1"), table=table, row_key=str(row), column=col, before=before, after=after, statement=f"UPDATE {table} SET {col}=? WHERE {pk}={row!r}", reason=reason, recheck=f"read back as {str(back)[:80]}"), ensure_ascii=False) + "\n"); print(table, row, col)
