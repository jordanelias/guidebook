import json,sys,datetime,os
S=open('/home/user/guidebook/scratchpad/CURRENT').read().strip()
k,t,m,c,h=sys.argv[1:6]
open(f'/home/user/guidebook/scratchpad/{S}/issues.jsonl','a').write(json.dumps(dict(issue_key=k,ts=datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),session=S,tool=t,message=m,command=c,held_back=h),ensure_ascii=False)+'\n')
