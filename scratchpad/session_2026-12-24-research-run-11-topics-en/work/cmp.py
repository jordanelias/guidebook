import sqlite3,sys
a,b=[sqlite3.connect(f'file:{p}?mode=ro',uri=True) for p in sys.argv[1:3]]
for t, in a.execute("select name from sqlite_master where type='table' and name not like 'sqlite_%'"):
    x,y=[set(map(str,c.execute(f'select * from "{t}"'))) for c in (a,b)]
    if x!=y: print(t,len(x-y),len(y-x))
print('compared')
