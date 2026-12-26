"""Faults of read_J that need a judgment: groups moved to the row they belong to, and four English texts. Resumable: fix2_ids.json."""
import sqlite3
from lib import *
r = Run("fix2_ids"); c = sqlite3.connect(f"file:{os.environ['GUIDEBOOK_DB_PATH']}?mode=ro", uri=True); w = "read_J_out.json, the second reader"
def link(i, f, code, t, why): r(f"{i}+{code}", "add-lens-link", "--extraction-id", i, f, code, "--basis", "context", "--basis-text", t, "--basis-reason", why)
def drop(i, codes, why):
    for l, k in c.execute("select link_id, coalesce(identity_code,icf_code,needs_code) from v_live_lens_links where extraction_id=?", (i,)).fetchall():
        if k in codes: r(f"{i}-{k}", "retire-lens-link", "--link-id", l, "--reason", f"{w}: {why}")
link(7972, "--icf", "b210", "色の明度、色相又は彩度の差が大きい", "What stands out in lightness is found by people who see badly"); link(7972, "--needs", "A-NOSIGHT", "色の明度、色相又は彩度の差が大きい", "What stands out in lightness is found by people who see badly"); drop(7972, ("A-TACTILE", "d460"), "the row is on contrast, which is seen, not felt.")
link(7980, "--icf", "d450", "滑りにくい材料", "People who walk with difficulty slip or trip"); drop(7980, ("d465",), "the reason given is on people who walk.")
for i in (7992, 7994, 7995): drop(i, ("BLIND", "b210", "A-NOSIGHT"), "that group belongs to the contrast asked for in the same clause.")
for i in (7993, 7996): drop(i, ("MOB", "d450", "A-STABLE"), "that group belongs to the handrail or nosing asked for in the same clause.")
link(8034, "--needs", "A-NOSIGHT", "音声その他の方法により視覚障害者を誘導する設備", "A voice guides a person who does not see"); drop(8034, ("A-TACTILE",), "the row is on guidance by voice.")
for i in (7970, 7974, 7980, 7991):
    t = c.execute("select translation_id from translations where source_table='source_value_extractions' and source_column='claim_text' and source_row_key=? and superseded_by_translation_id is null", (str(i),)).fetchone()[0]
    r(f"{i}.en", "record-translation", "--source-table", "source_value_extractions", "--source-column", "claim_text", "--source-row-id", i, "--target-language", "EN", "--stage", "judgment", "--text", "The surface shall be rough or finished with a slip-resistant material.", "--supersedes", t, "--translator-kind", "model", "--translator-name", "Claude, author instance of run 25, on a second reader's fault")
r.end()
