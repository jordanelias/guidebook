"""Two alias rows retired by hand: kept, no longer attested, typed as given up. Resumable: hand() skips a cell that holds its value."""
import sqlite3
from hand import *
for f, term, now in ((3859, "TERM-289 (changing bench for adults)", "The word names a loose cushion, no part of a building: adjudication 1789 names no term."), (3862, "TERM-360 (door entry systems)", "The word names the control of who goes in or out of a home: adjudication 1788 names TERM-595, where it stands as form 3866.")):
    why = f"The observation was judged again and no longer names {term}. Solution: a verb that retires an alias; until then the row is kept, its attestation is taken away and it is typed DEPRECATED."
    if sqlite3.connect(os.environ["GUIDEBOOK_DB_PATH"]).execute("select attestation from term_aliases where form_id=?", (f,)).fetchone()[0] == "other_source": hand("alias-on-wrong-term", "term_aliases", "form_id", f, "attestation", "unrecorded", why)
    hand("alias-on-wrong-term", "term_aliases", "form_id", f, "observation_id", None, why)
    hand("alias-on-wrong-term", "term_aliases", "form_id", f, "alias_type", "DEPRECATED", why)
    old = sqlite3.connect(os.environ["GUIDEBOOK_DB_PATH"]).execute("select notes from term_aliases where form_id=?", (f,)).fetchone()[0]
    if "RETIRED 2026-12-26" not in old: hand("alias-on-wrong-term", "term_aliases", "form_id", f, "notes", f"{old} || RETIRED 2026-12-26 by {S}: {now} The quote stands in the source, but it does not attest this term.", why)
# Second step: a row recorded this year must say where its pairing comes from (alias_provenance_audit). No source pairs these words with these terms: the model did.
for f in (3859, 3862):
    why = "'unrecorded' says nothing of where the pairing comes from; no source pairs this word with this term, the model did, and the later adjudication says so. A model's pairing never counts as vocabulary. Solution: a verb that retires an alias."
    hand("alias-on-wrong-term", "term_aliases", "form_id", f, "attestation", "model_seed", why)
