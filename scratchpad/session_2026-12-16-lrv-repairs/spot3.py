import sqlite3,json
db=sqlite3.connect("/home/user/guidebook/scratchpad/session_2026-12-16-lrv-repairs/guidebook.db"); db.execute("PRAGMA foreign_keys=ON")
log=open("/home/user/guidebook/scratchpad/session_2026-12-16-lrv-repairs/spot-repairs.jsonl","a"); ST="session_2026-12-16-lrv-repairs"
def rep(sql,args,reason):
    n=db.execute(sql,args).rowcount; assert n==1,(sql,n)
    log.write(json.dumps({"statement":sql,"args":[str(a)[:160] for a in args],"missing_verb":"no verb amends source_locators text cells (update-locator changes status only)","grep_showing_it":"git grep -n 'def update_locator' -A12 -- scripts/db.py | grep -i status","reason":reason},ensure_ascii=False)+"\n")
note=lambda ref,disp:f" || REPAIRED ({ST}): authors, title and year were of another work (a pre-reset record keyed on this ref with this work's DOI) and now come from the Crossref record logged in this session ({ref}); the displaced work is staged as {disp}."
rep("UPDATE source_locators SET authors=?, title=?, pub_year=?, notes=notes||? WHERE ref_id='REF-00530'",["Manandhar S; Lukman A; Dain SJ; Bridge CE; Relf M; Boon MY","Luminance contrast preferences of people with a vision impairment for elements in the built environment","2022",note("311f313aee6053b2.json","REF-01118")],"D14: the locator row held a Chinese book's authors and title beside Manandhar et al.'s DOI; cells now from the logged Crossref payload")
rep("UPDATE source_locators SET authors=?, title=?, pub_year=?, notes=notes||? WHERE ref_id='REF-00522'",["Zali P; McElroy LB; Giardini ME; Chaiyawat K; Watson M","A Scoping Review of the Impact of Environmental Design on Wayfinding for People With Sensory Impairment","2025",note("5fc0eb8b053bcf1b.json","REF-01117")],"D14: the locator row held Wiener and Pazzaglia's work beside Zali et al.'s DOI; cells now from the logged Crossref payload")
db.commit(); print('ok')
