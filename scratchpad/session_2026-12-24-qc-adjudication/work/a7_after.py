"""What points at a row that was written again."""
from lib import *
e = q("select evidence from conflicts where conflict_id='CONF-0003'")[0]["evidence"]; n = e.replace("(extraction 800)", f"(extraction {D['re800']['extraction_id'] if 'extraction_id' in D['re800'] else eid(D['re800'])})")
if n != e: db("conf3", "update-conflict", "--conflict-id", "CONF-0003", "--evidence", n)
print("fails", FAILS)
