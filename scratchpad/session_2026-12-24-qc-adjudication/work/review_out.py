from lib import *
out=[]
for t in q("select * from translations where created_by_session=? and status='translated' and superseded_by_translation_id is null", S):
    x=q("select * from source_value_extractions where extraction_id=?",int(t["source_row_key"]))[0]
    cl=q("select loc_part,loc_section,loc_paragraph,loc_clause from source_clauses where clause_id=?",x["clause_id"]) if x["clause_id"] else None
    subj=q("select canonical_en,definition from terms where term_id=?", x["provision_term_id"] or q("select term_id from base_parameters where parameter_id=?",x["parameter_id"])[0]["term_id"])[0]
    out.append(dict(translation_id=t["translation_id"],extraction_id=x["extraction_id"],new_row=x["created_by_session"]==S,ref_id=x["ref_id"],german=x["claim_text"],english=t["translated_text"],subject=subj,value=x["claimed_value"],unit=x["claimed_unit"],comparator=x["comparator"],role=x["figure_role"],harm=x["harm_finding"],root=[x["root_type"],x["root_ref_id"]],where=x["source_section"] or cl,setting=x["setting"],links=links_of(x["extraction_id"])))
new=[r["extraction_id"] for r in q("select extraction_id from source_value_extractions where created_by_session=? and retired_at is null",S)]
json.dump(out,open(W+"/for_review.json","w"),ensure_ascii=False,indent=1); print(len(out),"translations;",len(new),"new rows,",len(set(new)-{o['extraction_id'] for o in out}),"of them with a carried translation")
