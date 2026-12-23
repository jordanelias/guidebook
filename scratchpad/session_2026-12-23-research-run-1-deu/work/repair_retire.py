"""Retire the rows the critic sustained against; each is refiled by load_rows.py except 609."""
import json,subprocess,os
W=os.path.dirname(os.path.abspath(__file__));S='session_2026-12-23-research-run-1-deu'
why={527:"filed wrong: 0.26 m triggers a check of the handle's reach and caps nothing; refiled as a framework statement with no comparator",
 612:"filed wrong: DIN 4109's figure restated, not an independent confirmation; refiled with echo_of",613:"filed wrong: DIN 4109's figure restated, not an independent confirmation; refiled with echo_of",
 614:"filed wrong: calculated from DIN 18041's equation, not an independent confirmation; refiled with echo_of and marked contested against the guide's own formula",
 600:"filed wrong: DIN 18041's formula restated; refiled with echo_of and marked contested against the guide's own 0.35 s for 50 cubic metres",
 609:"misread: the sentence gives 60 dB as an example level for an app's warning, from which hearing impairment is detectable in neurotypical people too; it is neither a room value nor said of or by autistic people. Clause text kept in the inventory; not refiled"}
for i in json.load(open(W+'/repair_retire.json')):
    p=subprocess.run(['python3','scripts/db.py','retire-extraction','--extraction-id',str(i),'--reason',why.get(i,"filed wrong: a space to transfer, open a door or pass, not to turn; refiled under the parameter movement space"),'--session',S],capture_output=True,text=True)
    if p.returncode: print(i,(p.stderr or p.stdout)[-300:])
