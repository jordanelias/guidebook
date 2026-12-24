"""Write the owner's priority groups (ledger, 2026-12-15, third) through db.py: every code the owner's own lines place, no other."""
import sys
sys.path.insert(0,'scripts'); import db,dbcore
H="Owner answer 2026-12-15 (third) — the priority groups are the P1, P2 and P3 lists, with UN and ISO (OD-160)"
done={}
for code in sorted(dbcore.declared_jurisdictions()):
    for p in dbcore.schema_choices('base_jurisdictions','research_priority'):
        if any(dbcore.ledger_quote_line_names(H,c,p) for c in (code,dbcore.former_code(code)) if c):
            db.set_research_priority(code,p,H,sys.argv[1]); done.setdefault(p,[]).append(code)
print({k:(len(v),v) for k,v in done.items()})
