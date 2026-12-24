"""Write this session's rows (rows.json, one db.py command each) on the scratch copy GUIDEBOOK_DB_PATH names."""
import json,os,subprocess,sys
assert os.environ.get('GUIDEBOOK_DB_PATH')
for r in json.load(open(os.path.join(os.path.dirname(__file__),'rows.json'))):
    q=subprocess.run(['python3','scripts/db.py',*r,'--session',sys.argv[1]],capture_output=True,text=True)
    print(r[0],r[2],r[4] if len(r)>4 else '',(q.stdout+q.stderr)[-160:].replace('\n',' ') if q.returncode or r[0]=='add-gap' else 'ok')
    if q.returncode: sys.exit(1)
