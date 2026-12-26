"""The English of the two new titles. Resumable: title_ids.json."""
from lib import *
r = Run("title_ids")
for ref, t in (("REF-01252", "Common frame of reference for adapted and adaptable homes in the Brussels-Capital Region"), ("REF-01253", "Expertise sheet changing places: compact version. Sanitary room for care lying down")):
    r(ref, "record-translation", "--source-table", "evidence_sources", "--source-column", "pub_title", "--source-row-id", ref, "--target-language", "EN", "--stage", "judgment", "--text", t, "--translator-kind", "model", "--translator-name", "Claude, author instance of run 27")
r.end()
