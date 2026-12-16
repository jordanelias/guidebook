import sqlite3,json,sys
sys.path.insert(0,'scripts')
import db as D
db=sqlite3.connect("/home/user/guidebook/scratchpad/session_2026-12-16-lrv-repairs/guidebook.db"); db.execute("PRAGMA foreign_keys=ON"); db.row_factory=sqlite3.Row
log=open("/home/user/guidebook/scratchpad/session_2026-12-16-lrv-repairs/spot-repairs.jsonl","a"); ST="session_2026-12-16-lrv-repairs"
NOW="strftime('%Y-%m-%d %H:%M','now')"
def rep(sql,args,missing,grep,reason):
    n=db.execute(sql,args).rowcount
    assert n==1,(sql,n)
    log.write(json.dumps({"statement":sql,"args":[str(a)[:160] for a in args],"missing_verb":missing,"grep_showing_it":grep,"reason":reason},ensure_ascii=False)+"\n")
for ex,fid in ((359,158),(362,158),(362,160)):
    q=db.execute("select query_text from search_executions where exec_id=?",[ex]).fetchone()[0]
    a=db.execute("select alias,language,term_id from term_aliases where form_id=?",[fid]).fetchone()
    assert D._form_in_query(a['alias'],q),(ex,fid)
    rep(f"INSERT INTO search_execution_forms (exec_id,form_id,created_at,created_by_session) VALUES (?,?,{NOW},?)",[ex,fid,ST],"no verb adds a form to a logged search (log-search resolves forms only when it writes the row)","git grep -n search_execution_forms -- scripts/db.py | grep -i -E 'insert|amend'","finding 397: the search fired '"+a['alias']+"' (form "+str(fid)+") and the form record held only 2404; confirmed by db._form_in_query")
rep(f"UPDATE search_executions SET jurisdiction=NULL, updated_by_session=?, updated_at={NOW} WHERE exec_id=352",[ST],"amend-search appends notes and raises flags; it does not change jurisdiction","git grep -n 'def amend_search' -A30 -- scripts/db.py | grep -i jurisdiction","finding 372: execution 352 typed GBR on a query with no UK term")
for ex,ref in ((356,"REF-01104"),(357,"REF-01105"),(358,"REF-01106")):
    rep(f"UPDATE search_executions SET mining_direction='forward', mined_ref_id=?, updated_by_session=?, updated_at={NOW} WHERE exec_id=?",[ref,ST,ex],"amend-search --set-mined-ref-id refuses a row whose mining_direction is NULL, and no verb sets the direction after the fact","git grep -n 'set-mined-ref-id' -- scripts/db.py","run 3 forward passes were logged without mining_direction or mined_ref_id; the OpenAlex id in each query_text maps to "+ref)
db.commit(); print('ok')
