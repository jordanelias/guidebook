# Read-only mechanical harvest of schema-level term collisions. Writes nothing to the DB.
import sqlite3, re, collections, json, sys
con = sqlite3.connect('file:data/guidebook.db?mode=ro', uri=True)
objs = con.execute("select type,name,sql from sqlite_master where type in ('table','view') and name not like 'sqlite_%'").fetchall()
cols = collections.defaultdict(list)          # column name -> [(table, type, fk_target, vocab)]
vocab_by_col = {}
for typ, name, sql in objs:
    if typ != 'table': continue
    fks = {f[3]: f"{f[2]}.{f[4]}" for f in con.execute(f'pragma foreign_key_list("{name}")')}
    for c in con.execute(f'pragma table_info("{name}")'):
        cn, ctype = c[1], c[2]
        # vocabulary: CHECK (<col> IN ('a','b',...)) anywhere in the table SQL
        m = re.search(r'CHECK\s*\(\s*"?%s"?\s+IN\s*\(([^)]*)\)' % re.escape(cn), sql or '', re.I|re.S)
        vocab = tuple(sorted(re.findall(r"'([^']*)'", m.group(1)))) if m else None
        cols[cn].append((name, ctype, fks.get(cn), vocab))
        if vocab: vocab_by_col[(name, cn)] = vocab
out = []
out.append("# 1. COLUMN NAMES reused across tables where the type, FK target or vocabulary differs\n")
n1 = 0
for cn, uses in sorted(cols.items()):
    if len(uses) < 2: continue
    types = {u[1] for u in uses}; fks = {u[2] for u in uses}; vocs = {u[3] for u in uses}
    if len(types) > 1 or len(fks - {None}) > 1 or len(vocs - {None}) > 1 or (None in fks and len(fks) > 1 and any(u[2] for u in uses) and False):
        n1 += 1
        out.append(f"## `{cn}` — {len(uses)} tables")
        for t, ty, fk, v in uses:
            out.append(f"  - {t}: type={ty or '-'} fk={fk or '-'} vocab={list(v) if v else '-'}")
out.insert(1, f"(count: {n1})\n")
out.append("\n# 2. VOCABULARY VALUES that occur in the CHECK lists of columns with DIFFERENT names\n")
byval = collections.defaultdict(set)
for (t, c), v in vocab_by_col.items():
    for x in v: byval[x].add((c, t))
n2 = 0
rows = []
for val, cs in sorted(byval.items()):
    names = {c for c, _ in cs}
    if len(names) > 1:
        n2 += 1
        rows.append(f"- `{val}`: " + "; ".join(f"{c} [{', '.join(sorted(t for cc, t in cs if cc == c))}]" for c in sorted(names)))
out.append(f"(count: {n2})\n"); out += rows
out.append("\n# 3. NAME TOKENS shared by two or more tables/views (split on '_')\n")
tok = collections.defaultdict(list)
for typ, name, _ in objs:
    for t in name.replace('v_', '', 1).split('_'): tok[t].append(name)
rows = [f"- `{t}` ({len(v)}): {', '.join(sorted(v)[:12])}{' …' if len(v) > 12 else ''}" for t, v in sorted(tok.items(), key=lambda kv: -len(kv[1])) if len(v) >= 3]
out.append(f"(count: {len(rows)})\n"); out += rows
out.append("\n# 4. TERMS-LAYER HOMONYMS (alias onto >1 term; alias equal to another term's canonical)\n")
for r in con.execute("select lower(alias),group_concat(distinct term_id),group_concat(distinct language) from term_aliases group by lower(alias) having count(distinct term_id)>1"):
    out.append(f"- alias `{r[0]}` -> {r[1]} [{r[2]}]")
for r in con.execute("select a.alias,a.term_id,t.term_id,t.canonical_en from term_aliases a join terms t on lower(t.canonical_en)=lower(a.alias) and t.term_id<>a.term_id"):
    out.append(f"- alias `{r[0]}` of {r[1]} equals canonical of {r[2]} `{r[3]}`")
print("\n".join(out))
