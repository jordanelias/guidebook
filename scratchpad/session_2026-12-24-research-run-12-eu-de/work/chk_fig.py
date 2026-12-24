"""Every live row of the run against its text: the quote on its page, the clause number on that page or before, the value in the quote, the comparator beside its words."""
import sqlite3, os
from quotes import *
c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True); n = num = 0
UP = r"at least|minimum|not less|or more|mindestens|Mindest|ab einer|no less|or wider|must be 2000|/ min\b| min\b"; DN = r"not more|no more|maximum|not exceed|or less|not steeper|gentler|less than|within|höher als|nicht mehr|höchstens|maximal|no higher|not project more|no change|not be more|mehr als|max\b|not be set more|not higher|not be higher"
for i, ref, cl, ss, q, v, u, co, par, st in c.execute("select extraction_id,ref_id,loc_clause,source_section,claim_text,claimed_value,claimed_unit,comparator,parameter_id,setting from source_value_extractions where retired_at is null and ref_id in ('REF-00139','REF-01192','REF-01193') and extraction_id>=3466 order by 1"):
    n += 1; p = int(re.search(r"p\. (\d+)", ss)[1]); t = P[ref][p]; nq = lambda s: re.sub(r"\s+", "", s)
    if nq(q) not in nq(t): print("QUOTE", i, p, q[:60])
    m = re.match(r"(Advisory to )?(\d+(?:\.\d+)+)", cl or "")
    if m and not any(m[2] in P[ref].get(k, "") for k in (p, p - 1, p - 2)): print("CLAUSE", i, cl, p)
    if par and u:
        num += 1
        for d in re.findall(r"\d+(?:[.,]\d+)?", v):
            if d.replace(".", ",") not in q and d not in q and d not in q.replace(" ", ""): print("VALUE", i, v, q[:80])
        w = q
        if co == ">=" and not re.search(UP, w): print("CMP>=", i, v, "|", w[:230])
        if co == "<=" and not re.search(DN, w): print("CMP<=", i, v, "|", w[:230])
        if co == ">=" and re.search(DN, w) and not re.search(UP, w): print("CMP?", i, v, w[:200])
        if co == "=": print("EQ", i, v, u, "|", w[:170])
print("rows", n, "figures", num)
