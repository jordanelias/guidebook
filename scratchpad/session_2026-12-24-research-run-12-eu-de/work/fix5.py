"""The phrase 'coat hooks' now names TERM-514; its earlier form on TERM-108 is no longer attested by it. Run once."""
from hand import hand
W5 = "The observation was judged again and names coat hooks (TERM-514), which holds the form too. Solution: the older form on reach height keeps its place without the attestation, as run 1 did for form 49 (GAP-734)."
if False:  # done in the first run
  for c, v in (("attestation", "unrecorded"), ("observation_id", None), ("notes", "First attested by observation 1073 (REF-00139, 5.2.2(g)), which was judged again on 2026-12-24 and names TERM-514.")): hand("alias-after-rejudgment", "term_aliases", "form_id", 3221, c, v, W5)
hand("alias-after-rejudgment", "term_aliases", "form_id", 3221, "notes", "curated: a coat hook is one of the objects whose height this is. First attested by observation 1073 (REF-00139, 5.2.2(g)), which was judged again on 2026-12-24 and names TERM-514.", W5 + " The note says who placed it.")
