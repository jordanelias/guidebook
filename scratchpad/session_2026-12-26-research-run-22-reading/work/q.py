import sqlite3,sys,os,json
c=sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro",uri=True); c.row_factory=sqlite3.Row
for r in c.execute(sys.argv[1]):
    print(json.dumps({k:v for k,v in dict(r).items() if v is not None},ensure_ascii=False))
