"""The cushion gets a provision of its own, and the two alias rows follow their words. Resumable: cushion_ids.json."""
import sqlite3
from lib import *
r = Run("cushion_ids"); DB = os.environ["GUIDEBOOK_DB_PATH"]; G = "REF-01256"; WHO = "Claude, author instance of run 29, as the adjudicator accepted"
o = r("o", "observe-term", "--ref-id", G, "--surface-form", "verzorgingskussen", "--language", "NL", "--locator", "3.2 Hygiëne, p. 8, caption of picture 4", "--context-quote", "Een verzorgingskussen voor volwassenen")
n = o and r("t", "add-term", "--from-observation", o["observation_id"], "--canonical-en", "cushion for being cared for lying down", "--rationale", "Held is the bench on which an adult is cared for (TERM-289), fixed or on wheels; none is the loose cushion laid down for it at home.", "--definition", "A loose cushion, big and firm enough for an older child or an adult, on which a person lies while another cares for them.", "--domain", "bathroom", "--attestation", "other_source", "--distinct-from", "TERM-289")
if n:
    T = n["term_id"]; r("d", "decline-parameter", "--term-id", T, "--reason", "Whether there is one and how it is made, not one quantity.")
    r("a", "adjudicate-term", "--observation-id", 1758, "--outcome", "NAMES-EXISTING", "--term-id", T, "--rationale", "The same loose cushion, in the plural; a provision for it was added after the second reader and the adjudicator had found that the bench (TERM-289) is another thing.")
    d = json.load(open(W + "/term_ids.json")); d["N:cushion"] = T; json.dump(d, open(W + "/term_ids.json", "w"))
    url = sqlite3.connect(DB).execute("select url from evidence_sources where ref_id=?", (G,)).fetchone()[0]
    Q8 = "source-attested: observation 1758, REF-01256 at '3.2 Hygiëne, p. 8'; quote verified in found in " + S + "/85c5a2ead7c3d47d-full-text.txt"
    for f, cells in ((3859, dict(term_id=T, alias_type="SYNONYM", attestation="other_source", observation_id=1758, notes=Q8 + f" || MOVED 2026-12-26 by {S}: stood under TERM-289 (changing bench for adults); the row follows its observation to the term it now names.")),
                     (3862, dict(term_id="TERM-595", alias_type="SYNONYM", attestation="other_source", observation_id=None, source_url=url, source_page="13", notes=f"Read in REF-01256, p. 13. || MOVED 2026-12-26 by {S}: stood under TERM-360 (door entry systems); the row follows its word to the term it now names. It repeats the occurrence of form 3866 (observation 1761): one occurrence, not two."))):
        c = sqlite3.connect(DB); b = dict(zip(cells, c.execute(f"SELECT {','.join(cells)} FROM term_aliases WHERE form_id=?", (f,)).fetchone())); ch = {k: v for k, v in cells.items() if b[k] != v}
        if not ch: continue
        st = f"UPDATE term_aliases SET {','.join(k + '=?' for k in ch)} WHERE form_id={f}"; c.execute(st, tuple(ch.values())); c.commit()
        a = dict(zip(cells, c.execute(f"SELECT {','.join(cells)} FROM term_aliases WHERE form_id=?", (f,)).fetchone())); assert a == cells
        for k in ch: open(f"{R}/scratchpad/{S}/spot-repairs.jsonl", "a", encoding="utf8").write(json.dumps(dict(issue_key="alias-on-wrong-term", model=WHO, table="term_aliases", row_key=str(f), column=k, before=b[k], after=a[k], statement=st, reason="In place of the first hand fix, which the adjudicator rejected because it put untrue values in the row: the row follows its word to the term it now names (as form 2744 did after pass 29). Solution: a verb that moves an alias.", recheck=f"read back as {str(a[k])[:80]}"), ensure_ascii=False) + "\n")
        print(f, list(ch))
r.end()
