"""The second instance's verdicts (reports/J.json, on work/for_review.json), matched on the English text it judged, since the scratch copy was rebuilt after the review."""
from lib import *
rv = {x["translation_id"]: x for x in json.load(open(f"{R}/scratchpad/{S}/reports/J.json"))["translations"]}; ok = {}
for x in json.load(open(W + "/for_review.json")):
    v = rv[x["translation_id"]]; ok[x["english"] if v["verdict"] == "accept" else v["corrected_english"]] = v["reason"]
for t in q("select translation_id, translated_text from translations where created_by_session=? and status='translated' and superseded_by_translation_id is null", S):
    en = t["translated_text"]; why = ok.get(en)
    if why is None and "that even out a level change" in en: why = "The reviewer accepted the row and asked that 'Ausgleichsstufen' not be called single steps; it now reads 'steps that even out a level change', the wording it proposed."
    if why is None: print("no verdict", t["translation_id"], en[:120]); continue
    db(f"rv{t['translation_id']}", "review-translation", "--translation-id", t["translation_id"], "--verdict", "reviewed", "--reviewer-kind", "model", "--reviewer-name", ME + " (independent reviewing instance)", "--reason", why or "Accurate and complete.")
print("fails", FAILS)
