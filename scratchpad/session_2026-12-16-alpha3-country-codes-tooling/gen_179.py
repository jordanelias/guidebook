"""Generate scripts/migrations/179_country_codes_alpha3.sql from the live schema and the logged payloads.
Nothing typed from memory: the old->new map is read from the logged UN M49 payload (49 codes; UK via its GB row)
and the GeoNames payload (TW)."""
import re, sqlite3, json
S = 'retrieval-log/session_2026-12-14-lang-jur-map-codes/b9048114f6e7f2ab.html'
GEO = 'retrieval-log/session_2026-12-16-alpha3-country-codes-tooling/79f8f59ea01cbb40.txt'
WIKI = 'retrieval-log/session_2026-12-16-alpha3-country-codes-tooling/9ca804dbd9e65275.html'
con = sqlite3.connect('file:data/guidebook.db?mode=ro', uri=True)
held = [r[0] for r in con.execute("select jurisdiction_code from base_jurisdictions where kind='country' order by 1")]
meta = [r[0] for r in con.execute("select jurisdiction_code from base_jurisdictions where kind<>'country' order by 1")]
t = open(S, encoding='utf-8', errors='replace').read()
m49 = {}
for r in re.findall(r'<tr>(.*?)</tr>', t, re.S):
    c = [re.sub(r'<[^>]+>', '', x).strip() for x in re.findall(r'<td[^>]*>(.*?)</td>', r, re.S)]
    if len(c) >= 12 and re.fullmatch(r'[A-Z]{2}', c[10]) and re.fullmatch(r'[A-Z]{3}', c[11]):
        m49[c[10]] = c[11]
geo = {}
for ln in open(GEO, encoding='utf-8'):
    f = ln.rstrip('\n').split('\t')
    if len(f) > 4 and re.fullmatch(r'[A-Z]{2}', f[0]) and re.fullmatch(r'[A-Z]{3}', f[1]): geo[f[0]] = f[1]
iso_name = {'UK': 'GB'}          # the project's UK is ISO 3166-1 alpha-2 GB (ruled 2026-12-15 "just use ISO 3166")
mapping, source = {}, {}
for old in held:
    a2 = iso_name.get(old, old)
    if a2 in m49:
        mapping[old], source[old] = m49[a2], 'M49'
        assert geo.get(a2, m49[a2]) == m49[a2], (old, m49[a2], geo.get(a2))   # the two payloads agree wherever both hold it
    else:
        mapping[old], source[old] = geo[a2], 'GeoNames'
assert len(mapping) == len(held) == 50, len(mapping)
assert len(set(mapping.values())) == 50
assert not set(mapping.values()) & set(meta) and not set(mapping.values()) & set(held)
assert '>TWN' not in 'x' and 'TWN' in open(WIKI, encoding='utf-8').read()  # Wikipedia's ISO list also holds TWN
json.dump(mapping, open('scratchpad/session_2026-12-16-alpha3-country-codes-tooling/map.json', 'w'), indent=0)

views = list(con.execute("select name, sql from sqlite_master where type='view' order by rowid"))
trg = con.execute("select sql from sqlite_master where name='trg_sve_retired_row_frozen'").fetchone()[0]
# views that read base_jurisdictions, and (transitively) any view that reads one of those
drop = {n for n, s in views if 'base_jurisdictions' in s}
while True:
    more = {n for n, s in views if n not in drop and any(re.search(r'\b%s\b' % d, s) for d in drop)}
    if not more: break
    drop |= more
vdrop = [(n, s) for n, s in views if n in drop]
cols = [c[1] for c in con.execute('pragma table_info(base_jurisdictions)')]
tabs = []
for (tn,) in con.execute("select name from sqlite_master where type='table' and name<>'base_jurisdictions' order by name"):
    for c in con.execute(f'pragma table_info("{tn}")'):
        if c[1] == 'jurisdiction': tabs.append(tn)
old_sql = con.execute("select sql from sqlite_master where name='base_jurisdictions'").fetchone()[0]
new_sql = old_sql.replace('CREATE TABLE base_jurisdictions (', 'CREATE TABLE base_jurisdictions_new (', 1)
new_sql = new_sql.replace("""    -- THE SHAPE OF A CODE, held by the table where a table can hold it: upper-case letters,
    -- digits and at most one dash, with a letter first; the GB prefix is the ruled rejected
    -- spelling (UK is the project's code). The dash belongs to a sub-national code and to
    -- no other kind, and a sub-national code is exactly <parent_code>-<a non-empty
    -- subdivision>. That the parent is a `country` cannot be a CHECK (it reads another
    -- row); the writer, db.py add-jurisdiction, refuses it.""",
"""    -- THE SHAPE OF A CODE, held by the table where a table can hold it: upper-case letters,
    -- digits and at most one dash, with a letter first. A country's code is its ISO 3166-1
    -- alpha-3 code, exactly three letters (owner, 2026-12-15: "alpha-3"); the meta codes
    -- (EU, UN, INT, ISO) are not countries and keep their own. The dash belongs to a
    -- sub-national code and to no other kind, and a sub-national code is exactly
    -- <parent_code>-<a non-empty subdivision>. That the parent is a `country` cannot be a
    -- CHECK (it reads another row); the writer, db.py add-jurisdiction, refuses it.""")
assert new_sql != old_sql.replace('CREATE TABLE base_jurisdictions (', 'CREATE TABLE base_jurisdictions_new (', 1)
new_sql = new_sql.replace("                              AND jurisdiction_code NOT LIKE 'GB%'\n", '')
new_sql = new_sql.replace("    CHECK ((kind = 'sub-national') = (parent_code IS NOT NULL)),",
  "    CHECK (kind <> 'country' OR jurisdiction_code GLOB '[A-Z][A-Z][A-Z]'),\n    CHECK ((kind = 'sub-national') = (parent_code IS NOT NULL)),")
assert "GB%" not in new_sql and "[A-Z][A-Z][A-Z]" in new_sql
collist = ', '.join(cols)
sel = ', '.join(("(SELECT new_code FROM _country_code_rename WHERE old_code = jurisdiction_code)" if c == 'jurisdiction_code' else
                 "(SELECT new_code FROM _country_code_rename WHERE old_code = parent_code)" if c == 'parent_code' else c) for c in cols)
sel = sel.replace("(SELECT new_code FROM _country_code_rename WHERE old_code = jurisdiction_code)",
                  "COALESCE((SELECT new_code FROM _country_code_rename WHERE old_code = jurisdiction_code), jurisdiction_code)")
sel = sel.replace("(SELECT new_code FROM _country_code_rename WHERE old_code = parent_code)",
                  "COALESCE((SELECT new_code FROM _country_code_rename WHERE old_code = parent_code), parent_code)")
last_data = sorted(__import__('glob').glob('scripts/migrations/data_*'))[-1].split('data_')[1][:14]

o = []
o.append(f"""-- 179_country_codes_alpha3.sql
-- SCHEMA migration that also renames key values; no research rows. Tooling PR 1 of the two OD-163 names
-- (workplan/2026-12-15-jurisdiction-code-convention/ADJUDICATION.md section 6); step 2 there says "PR 2, data: nothing,
-- if step 2 carries the rename", and this migration carries it.
-- AFTER_DATA: {last_data}
--
-- OWNER. 2026-12-15 "just use ISO 3166"; then "alpha-3" (OD-163, ANSWERED): every `kind = 'country'` code in
-- base_jurisdictions, and wherever it is held, becomes its ISO 3166-1 alpha-3 code. The meta codes EU, UN, INT, ISO stay
-- (they are not countries; `kind` is the one home of that). This supersedes the ruled "UK, never GB" (ledger 2026-09-18):
-- the United Kingdom is GBR.
--
-- THE MAP. Read from payloads in retrieval-log/, never typed from memory (CLAUDE.md 5(c)): 49 of the 50 from the UN M49
-- table's ISO-alpha2 / ISO-alpha3 columns (retrieval-log/session_2026-12-14-lang-jur-map-codes/b9048114f6e7f2ab.html;
-- UK through its GB row); TW, which M49 omits, from the GeoNames country table
-- (retrieval-log/session_2026-12-16-alpha3-country-codes-tooling/79f8f59ea01cbb40.txt), which Wikipedia's ISO 3166-1
-- alpha-3 list (9ca804dbd9e65275.html, same folder) also holds. The two payloads were compared where both hold a code
-- (all 49 agree). The table below, _country_code_rename, is the one home of old-to-new for a reader of history: sessions,
-- frozen records and the data migrations committed before this one speak the old codes, and replay them (hence AFTER_DATA).
--
-- WHAT. (1) every view that reads base_jurisdictions, and the one trigger that would refuse the rename of a retired
-- extraction, are dropped and recreated VERBATIM from the live schema (ALTER TABLE ... RENAME reparses every view and
-- fails on a dangling one; migration 076 documents the same trap). (2) base_jurisdictions is rebuilt with the mapping
-- applied and its CHECK changed from `NOT LIKE 'GB%'` (which refuses GBR) to "a country's code is exactly three
-- letters". (3) every column named `jurisdiction` is UPDATEd where its value is exactly a held country code, derived from
-- sqlite_master at write time; the free-text cells of source_locators.jurisdiction that merely contain a code stay. (4) the 18 rows that hold an admission_ref are re-pointed at the ledger entry recording this rename, because the at-rest check needs the entry to name the row's code. No
-- foreign key points at the key except base_jurisdictions.parent_code (0 rows). The mapping is one-to-one, so an inverse
-- migration restores every cell.
--
-- WHAT REACHES THE GUIDEBOOK WITHOUT IT: the owner's ruling is not honoured, and `KR`, `UK`, `AR`, `DE`... stay readable as
-- a language code in lang_jur_map and as a gaps.category value, which a three-letter jurisdiction code cannot be.
--
-- FOREIGN KEYS: migrate_db.py hoists PRAGMA foreign_keys = OFF around the file and refuses a NEW violation after it.

CREATE TEMP TABLE _country_code_rename (old_code TEXT PRIMARY KEY, new_code TEXT NOT NULL UNIQUE, source TEXT NOT NULL);
INSERT INTO _country_code_rename (old_code, new_code, source) VALUES""")
o.append(',\n'.join(f"  ('{k}', '{mapping[k]}', '{source[k]}')" for k in held) + ';\n')
o.append("-- (1) the readers and the trigger, out of the way")
for n, _ in reversed(vdrop): o.append(f"DROP VIEW {n};")
o.append("DROP TRIGGER trg_sve_retired_row_frozen;\n")
o.append("-- (2) base_jurisdictions, rebuilt\n" + new_sql + ";\n")
o.append(f"INSERT INTO base_jurisdictions_new ({collist})\nSELECT {sel}\nFROM base_jurisdictions;\n")
o.append("DROP TABLE base_jurisdictions;\nALTER TABLE base_jurisdictions_new RENAME TO base_jurisdictions;\n")
o.append("-- (3) every held country code, wherever it is a `jurisdiction` cell")
for tn in tabs:
    o.append(f"UPDATE {tn} SET jurisdiction = (SELECT new_code FROM _country_code_rename WHERE old_code = jurisdiction)\n"
             f"WHERE jurisdiction IN (SELECT old_code FROM _country_code_rename);")
o.append("\n-- (4) the 18 admissions' pointer: the owner entries they named speak the old codes; the at-rest check needs the entry to\n-- name the row's code, so the rows point to the ledger entry that records this rename and names every new code")
o.append("UPDATE base_jurisdictions SET admission_ref = 'Applied 2026-12-16 — country codes renamed to ISO 3166-1 alpha-3 (OD-163)'\nWHERE kind = 'country' AND admission_ref IS NOT NULL;")
o.append("\n-- (1, restored) the trigger and the views, verbatim from the schema this migration found")
o.append(trg + ";")
for n, s in vdrop: o.append(s + ";")
o.append("\nDROP TABLE _country_code_rename;\n\nPRAGMA user_version = 179;")
open('scripts/migrations/179_country_codes_alpha3.sql', 'w', encoding='utf-8').write('\n'.join(o) + '\n')
print('views dropped:', [n for n, _ in vdrop]); print('tables updated:', tabs)
