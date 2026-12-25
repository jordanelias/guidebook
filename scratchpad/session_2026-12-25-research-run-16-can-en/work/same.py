"""Does the real database hold what the scratch copy holds? Prints each table that differs."""
import sqlite3,os
a=sqlite3.connect('file:data/guidebook.db?mode=ro',uri=True); b=sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro",uri=True); d=0
for t, in a.execute("select name from sqlite_master where type='table'").fetchall():
    if t in('data_migrations','sqlite_sequence','schema_migrations'): continue
    x=set(map(repr,a.execute(f'select * from "{t}"'))); y=set(map(repr,b.execute(f'select * from "{t}"')))
    if x!=y: d+=1; print(t,len(x-y),len(y-x))
print('tables that differ',d); raise SystemExit(bool(d))
