"""One measure as a page a reader can open, read from the database when run; nothing it writes is committed.
  python3 render_page.py PARAMETER_ID OUT.html [--db data/guidebook.db]
It selects, groups and formats; it computes no value (run-pipeline section 7). Unit conversion is dbcore's."""
import argparse, hashlib, html, os, re, sqlite3, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..")); sys.path.insert(0, ROOT + "/scripts")
import dbcore
ap = argparse.ArgumentParser(); ap.add_argument("parameter", type=int); ap.add_argument("out"); ap.add_argument("--db", default=ROOT + "/data/guidebook.db"); A = ap.parse_args()
if os.path.abspath(A.out).startswith(ROOT + os.sep): sys.exit("Write the page outside the repository: no rendered page is committed.")
c = sqlite3.connect(f"file:{A.db}?mode=ro", uri=True); c.row_factory = sqlite3.Row
q = lambda s, *a: c.execute(s, a).fetchall()
e = lambda s: html.escape(str(s if s is not None else ""))
P = q("SELECT p.*, t.canonical_en name, t.definition FROM base_parameters p JOIN terms t USING(term_id) WHERE parameter_id=?", A.parameter)[0]
LANG = {"DA": "Danish", "DE": "German", "EN": "English", "ES": "Spanish", "FI": "Finnish", "FR": "French", "JA": "Japanese", "KO": "Korean", "NL": "Dutch", "NO": "Norwegian", "PT": "Portuguese", "SV": "Swedish", "ZH": "Chinese", "IT": "Italian"}
MARK = {"●": "rests on research, on disabled people's own work, or on the guidance of a disability or professional body", "◐": "rests on smaller studies or an international standard", "○": "rests on national rules or guidance only; many rules agreeing is not evidence", "⚠": "rests on a source that is unreviewed or could not be checked, or on no recorded link to these people"}
STATE = {"stated": "Stated", "provisional": "Provisional: an open question stands against it", "pending": "No answer yet"}
KIND = {"clinical": "study", "co1": "disabled people's own work (Co-1)", "co2": "occupational therapy body", "sr_meta": "systematic review", "standard_eb": "organisation's guidance or standard", "national_fw": "national guidance", "code": "rule or code", "grey": "unreviewed report"}
CMP = {">=": "at least ", ">": "more than ", "<=": "at most ", "<": "less than ", "=": "", "approx": "about ", "between": ""}
src = {r["ref_id"]: r for r in q("SELECT s.*, j.name_en FROM evidence_sources s LEFT JOIN base_jurisdictions j ON j.jurisdiction_code=s.jurisdiction")}
au = {}
for a in q("SELECT * FROM evidence_source_authors WHERE role='author' ORDER BY ref_id, position"): au.setdefault(a["ref_id"], []).append(a)
TT = {x[0]: x[1] for x in q("SELECT source_row_key, translated_text FROM v_translations_current WHERE source_table='evidence_sources' AND source_column='pub_title' AND target_language='EN'")}
def title(r, n=999): t = src[r]["pub_title"]; en = TT.get(r); return f"<i>{e((en or t)[:n])}</i>" + (f' <span class="s">[{e(t[:n])}]</span>' if en and en != t else "")
cap = lambda t: (t or "")[:1].upper() + (t or "")[1:]
def surname(r): a = au[r][0]; return a["corporate_name"] if a["is_corporate"] else a["last_name"]
def cite(r): n = len(au[r]); return f'<a href="#{r}">{e(surname(r))}{" and others" if n > 2 else (" and " + e(au[r][1]["corporate_name"] or au[r][1]["last_name"]) if n == 2 else "")}, {e(src[r]["pub_year"] or "no date")}</a>'
def apa(r):
    s = src[r]; names = [a["corporate_name"] if a["is_corporate"] else f'{a["last_name"]}, {" ".join(w[0] + "." for w in (a["first_name"] or "").split())}' for a in au[r]]
    who = names[0] if len(names) == 1 else ", ".join(names[:-1]) + ", & " + names[-1]
    t = f"{e(who)} ({e(s['pub_year'] or 'n.d.')}). {title(r)}." + (f" {e(s['journal_name'])}." if s["journal_name"] else "") + (f" {e(s['standard_number'])}." if s["standard_number"] else "")
    u = f"https://doi.org/{s['doi']}" if s["doi"] else s["url"]
    return t + (f' <a href="{e(u)}">{e(u)}</a>' if u else "")
rows = q("SELECT x.*, tr.translated_text en, tr.status trs FROM source_value_extractions x JOIN evidence_sources s USING(ref_id) LEFT JOIN v_translations_current tr ON tr.source_table='source_value_extractions' AND tr.source_column='claim_text' AND tr.source_row_key=CAST(x.extraction_id AS TEXT) AND tr.target_language='EN' WHERE x.parameter_id=? AND x.retired_at IS NULL AND s.superseded_by_ref_id IS NULL ORDER BY x.extraction_id", A.parameter)
by = {x["extraction_id"]: x for x in rows}
LK = {}
for k in q("SELECT k.* FROM v_live_lens_links k JOIN source_value_extractions x USING(extraction_id) WHERE x.parameter_id=?", A.parameter): LK.setdefault(k["extraction_id"], set()).add(k["identity_code"] or k["icf_code"] or k["needs_code"])
nm = {r[0]: r[1] for r in q("SELECT identity_code, display_name FROM base_taxonomy_identity")}
nm.update({r[0]: f"{r[1]} (ICF {r[0]})" for r in q("SELECT icf_code, title FROM base_icf")}); nm.update({r[0]: f"Access need: {r[1].split(';')[0].rstrip('.').lower()}" for r in q("SELECT need_code, design_obligation FROM access_needs")})
def val(x):
    v = str(x["claimed_value"]); u = x["claimed_unit"] or ""; 
    if x["claim_type"] not in ("numerical", "range"): return ""
    b = dbcore.bound_on_scale(c, x["claimed_value"], x["claimed_unit"], x["comparator"], x["claim_type"]); k = dbcore.unit_kind(c, x["claimed_unit"]); cu = dbcore.canonical_unit(c, k) if k else None
    s = f"{CMP.get(x['comparator'] or '', '')}{v}{'' if u == '%' else ' '}{u}" if u != "rise:run ratio" else f"{CMP.get(x['comparator'] or '', '')}{v}"
    y = (b[0] if b and b[0] is not None else b[1]) if b else None
    return e(s) + (f' <span class="s">({float(y):g} {e(cu)})</span>' if y is not None and cu and cu != u else "")
def quote(x, full=True):
    l = src[x["ref_id"]]["lang_detected"]; l = (l or "").upper()
    if l == "EN": return f"“{e(x['claim_text'])}”"
    en = x["en"]; h = f"“{e(en)}”" if en else "<i>(no English yet)</i>"
    return h + (f'<br><span class="s" lang="{l.lower()}">{LANG.get(l, l)}: “{e(x["claim_text"])}”</span>' if full else "") + ("" if x["trs"] == "reviewed" or not en else ' <span class="s">(translation not yet reviewed)</span>')
def ident(x): return " ".join(sorted(k for k in LK.get(x["extraction_id"], ()) if k in IDS))
IDS = {r[0] for r in q("SELECT identity_code FROM base_taxonomy_identity")}
def read(x): return "" if x["extraction_status"] == "verified" else ' <span class="s">Read once; not yet read by a second person.</span>'.replace("second person", "second reader")
used = set()
# 1 the answers
cards = ""; more = ""
order = lambda s: (0 if s["identity_code"] else 1 if s["needs_code"] else 2, -(s["value_min"] or 0), s["specification_id"])
specs = sorted(q("SELECT * FROM v_best_practice WHERE parameter_id=?", A.parameter), key=order); up = P["accessibility_direction"] == "higher_is_better"
for s in specs:
    code = [s[k] for k in ("identity_code", "icf_code", "needs_code") if s[k]]
    links = q("SELECT * FROM v_determination_provenance WHERE specification_id=? AND role='governing'", s["specification_id"]); gov = [by[l["extraction_id"]] for l in links if l["extraction_id"] in by]
    lo, hi, u = s["value_min"], s["value_max"], s["value_unit"]; big = f"{lo:g}" if lo is not None and (hi is None or lo == hi) else f"{hi:g}" if lo is None and hi is not None else f"{lo:g} to {hi:g}" if lo is not None else ""
    word = "at least" if lo is not None and hi is None else "at most" if lo is None and hi is not None else ""
    def states(x):
        b = dbcore.bound_on_scale(c, x["claimed_value"], x["claimed_unit"], x["comparator"], x["claim_type"]) if x["claim_type"] in ("numerical", "range") else None
        return bool(b) and ((lo is not None and b[0] is not None and float(b[0]) == lo) or (hi is not None and b[1] is not None and float(b[1]) == hi))
    st = [x for x in gov if states(x)]; ot = [x for x in gov if not states(x)]; used |= {x["ref_id"] for x in gov}
    cell = {k: s[k] for k in ("identity_code", "icf_code", "needs_code")}; fam = dbcore.lens_families(c, cell)
    g = [x for x in q("SELECT * FROM v_open_determination_gates WHERE parameter_id=?", A.parameter) if not dbcore.lens_differs(x, cell, fam) and (x["verdict"] != "QUESTION" or not (n := {x[k] for k in cell if x[k]}) or n & set(code))]
    li = lambda x: f"<li>{val(x)}{'. ' if val(x) else ''}{e(cap(x['setting']))}. {quote(x)} {cite(x['ref_id'])}, {e(x['source_section'])}.{read(x)}</li>"
    why = "".join(f'<p class="q"><b>Judged by this project.</b> This figure is shown in place of {val(by[j["to_extraction_id"]])} ({cite(by[j["to_extraction_id"]]["ref_id"])}), which asks less. {e(j["judged_reason"])}</p>' for x in st for j in q("SELECT * FROM extraction_relations WHERE relation='same_case_as' AND withdrawn_reason IS NULL AND from_extraction_id=?", x["extraction_id"]) if j["to_extraction_id"] in by)
    one = f"""<article class="card" data-g="{e(' '.join(code))}"><h3>{e(cap('; '.join(nm.get(k, k) for k in code)))}</h3>
<p class="big">{f'<span class="w">{word}</span> {big} <span class="u">{e(u)}</span>' if big else 'No single figure'}</p>
<p><b>{e(s['marker'] or '')} {e(STATE[s['state']])}</b>{': ' + MARK[s['marker']] if s['marker'] else ''}.</p>
{''.join(f'<p class="q"><b>Questioned.</b> {e(x["detail"])}</p>' for x in g)}
<p><b>Who says so</b></p><ul>{''.join(li(x) for x in st) or '<li>No figure held states one value.</li>'}</ul>{why}
{f'<details><summary>What else was weighed for these people ({len(ot)})</summary><ul>{"".join(li(x) for x in ot)}</ul></details>' if ot else ''}</article>"""
    if s["identity_code"]: cards += one
    else: more += one
# 2 what went wrong and what studies and people say
fi = [x for x in rows if x["figure_role"] == "finding" and x["claim_type"] != "absent" and (src[x["ref_id"]]["tier"] or 9) <= 3 or x["harm_finding"]]; used |= {x["ref_id"] for x in fi}
def fl(x): return f'<li data-g="{e(ident(x))}">{quote(x)}<br><span class="s">{val(x)}{". " if val(x) else ""}{e(cap(x["setting"]))}. {cite(x["ref_id"])} ({KIND.get(src[x["ref_id"]]["evidence_type"], "")}).{read(x)}</span></li>'
harm = "".join(fl(x) for x in fi if x["harm_finding"]); other = "".join(fl(x) for x in fi if not x["harm_finding"])
# 3 by jurisdiction
cl = [x for x in rows if x["claim_type"] in ("numerical", "range") and x["figure_role"] in ("claim", "derived")]; used |= {x["ref_id"] for x in cl}
J = {}
for x in cl: s = src[x["ref_id"]]; J.setdefault(s["name_en"] or s["jurisdiction"] or "No country recorded", {}).setdefault(x["ref_id"], []).append(x)
tb = ""
for j in sorted(J):
    for r in sorted(J[j], key=lambda r: (src[r]["tier"] or 9, r)):
        s = src[r]; tb += f'<tbody data-g="{e(" ".join(sorted({k for x in J[j][r] for k in ident(x).split()})))}"><tr><th colspan="3" scope="rowgroup">{e(j)}: <span class="n">{title(r, 140)}, {e(s["pub_year"])} ({KIND.get(s["evidence_type"], "")}) {cite(r)}</span></th></tr>'
        for x in J[j][r]: tb += f'<tr data-g="{e(ident(x))}"><td class="v">{val(x)}</td><td>{e(cap(x["setting"]))}{read(x)}</td><td><details><summary>Words of the source</summary>{quote(x)}<br><span class="s">{e(x["source_section"])}</span></details></td></tr>'
        tb += "</tbody>"
gaps = q("SELECT * FROM gaps WHERE parameter_id=? AND status NOT LIKE 'CLOSED%' AND category NOT IN ('SW','AUDT','ST','EC') AND description NOT LIKE 'Thin lens link%' ORDER BY priority, gap_id", A.parameter)
gg = "".join(f"<li>{e(g['description'].split(' || ')[0])} <span class='s'>({e(g['gap_id'])})</span></li>" for g in gaps)
co = q("SELECT DISTINCT c.con_id, c.description FROM connections c JOIN connection_targets t USING(con_id) WHERE t.parameter_id=? AND c.retired_at IS NULL ORDER BY c.con_id", A.parameter); cn = "".join(f"<li>{e(t)}</li>" for t in dict.fromkeys(x["description"].split(" || ")[0] for x in co))
groups = sorted({k for x in rows for k in ident(x).split()}); opts = "".join(f'<option value="{k}">{e(nm[k])}</option>' for k in groups)
ev = "".join(f'<li id="{r}">{apa(r)}<br><span class="s">{KIND.get(src[r]["evidence_type"], "")}, tier {e(src[r]["tier"])}{"" if src[r]["verification_status"] == "VERIFIED" else "; the text could not be obtained"}</span></li>' for r in sorted(used, key=lambda r: surname(r).lower()))
ver = c.execute("PRAGMA user_version").fetchone()[0]; sh = hashlib.sha256(open(A.db, "rb").read()).hexdigest()
way = {"higher_is_better": "More is better", "lower_is_better": "Less is better", "contested": "Groups differ on which way is better"}.get(P["accessibility_direction"], "No source held says which way is better")
name = P["name"][0].upper() + P["name"][1:]
page = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(name)} - Guidebook</title><style>
:root{{color-scheme:light}}body{{font:18px/1.55 system-ui,sans-serif;color:#1d1d1f;background:#fff;margin:0}}main,header,footer,nav{{max-width:64rem;margin:0 auto;padding:0 1.25rem}}
nav ul{{display:flex;flex-wrap:wrap;gap:.25rem 1.5rem;list-style:none;padding:.75rem 0;margin:0;border-bottom:1px solid #767676}}a{{color:#0b4f9e}}a:focus-visible,select:focus-visible,summary:focus-visible{{outline:3px solid #0b4f9e;outline-offset:2px}}
h1{{font-size:2rem;margin:1.5rem 0 .25rem}}h2{{font-size:1.5rem;border-top:3px solid #1d1d1f;padding-top:.75rem;margin-top:3rem}}h3{{font-size:1.125rem;margin:0}}.card{{border-top:1px solid #767676;padding:1.25rem 0}}.big{{font-size:3rem;font-weight:700;line-height:1.1;margin:.5rem 0}}.w,.u{{font-size:1.25rem;font-weight:400}}
.s{{color:#4a4a4f;font-size:1rem}}.q{{border-left:4px solid #0b4f9e;padding-left:.75rem}}table{{border-collapse:collapse;width:100%}}td,th{{text-align:left;vertical-align:top;padding:.5rem .75rem .5rem 0;border-bottom:1px solid #c8c8cc;overflow-wrap:anywhere}}tbody th{{padding-top:1.5rem}}.v{{font-weight:600;min-width:9rem}}.n{{font-weight:400}}li{{margin:.6rem 0;overflow-wrap:anywhere}}summary{{cursor:pointer;color:#0b4f9e;min-height:24px}}select{{font:inherit;padding:.4rem;max-width:100%}}[hidden]{{display:none}}
@media(max-width:40rem){{td{{display:block;border:0;padding:.15rem 0}}tr{{display:block;border-bottom:1px solid #c8c8cc;padding:.5rem 0}}}}</style></head><body>
<nav aria-label="On this page"><ul><li><a href="#answer">The figure for each group</a></li><li><a href="#people">What people and studies report</a></li><li><a href="#rules">Figures by country</a></li><li><a href="#gaps">Not known</a></li><li><a href="#sources">Sources</a></li></ul></nav>
<header><h1>{e(name)}</h1><p>{e((P['definition'] or '').rstrip('.'))}. {way}.</p><p><label for="g">Show figures for </label><select id="g"><option value="">everyone</option>{opts}</select> <span id="n" role="status" class="s"></span></p></header><main>
<h2 id="answer">The figure for each group</h2><p>Each figure is the most accommodating one that the strongest kind of source held for that group asks for, or one that asks more and was judged by this project to be about the same thing; where that was done, it is said. It describes what sources say; it does not say what is enough.</p>{cards or '<p>No answer has been worked out yet.</p>'}{f'<details><summary>The same by access need and by what a person does (ICF)</summary>{more}</details>' if more else ''}
<h2 id="people">What people and studies report</h2>{f'<h3>Where it fails or shuts people out</h3><ul>{harm}</ul>' if harm else ''}{f'<h3>Other findings</h3><ul>{other}</ul>' if other else ''}
<h2 id="rules">Figures by country</h2><p>Every figure held, with the place it is meant for. In brackets: the same figure in one unit.</p><table><thead><tr><th scope="col">Figure</th><th scope="col">Where it holds</th><th scope="col">Source's words</th></tr></thead>{tb}</table>
{f'<h2 id="near">Measures that bear on this one</h2><ul>{cn}</ul>' if cn else ""}
<h2 id="gaps">Not known</h2><ul>{gg or '<li>No gap is recorded.</li>'}</ul>
<h2 id="sources">Sources</h2><ul>{ev}</ul></main>
<footer><p class="s">Read from the database on opening: schema {ver}, file {sh[:16]}. Rule {e(specs[0]['rule_version']) if specs else '-'}. Accessibility of this page has not been tested with people.</p></footer>
<script>const g=document.getElementById('g');g.onchange=()=>{{let n=0;document.querySelectorAll('[data-g]').forEach(x=>{{const h=g.value&&!x.dataset.g.split(' ').includes(g.value);x.hidden=h;if(!h&&x.tagName=='TR')n++}});document.getElementById('n').textContent=g.value?n+' figures by country shown':''}}</script></body></html>"""
open(A.out, "w", encoding="utf8").write(page); print(A.out, "answers", len(specs), "figures", len(cl), "findings", len(fi), "sources", len(used), "gaps", len(gaps))
