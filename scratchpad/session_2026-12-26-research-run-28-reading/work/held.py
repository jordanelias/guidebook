"""Which of these addresses, DOIs or words are already held or staged? held.py WORD ..."""
import sqlite3,sys
c=sqlite3.connect('file:data/guidebook.db?mode=ro',uri=True)
for w in sys.argv[1:]:
    print(w,'|',c.execute("select ref_id,substr(pub_title,1,70) from evidence_sources where instr(lower(coalesce(url,'')||' '||coalesce(doi,'')||' '||pub_title),lower(?))",(w,)).fetchall(),'|',c.execute("select candidate_id,disposition,suggested_slug,substr(title,1,60) from search_candidates where instr(lower(coalesce(locator,'')||' '||title),lower(?))",(w,)).fetchall())
