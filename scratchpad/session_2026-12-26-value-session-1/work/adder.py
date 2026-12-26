"""add(): one figure through add-extraction, with its English. The run r is given by the caller."""
from lib import *
r = None
def add(k, ref, p, val, unit, cmp, q, setting, place, lens, basis, btext, breason=None, role="claim", root=None, echo=None, loc=None, conn=None, aw=None, par="stated_unmeasured", dc="not_device_scoped", rt="committee_assertion", en=None, ju=None):
    a = ["add-extraction", "--ref-id", ref, "--parameter-id", p, "--claim-type", "numerical", "--claimed-value", val, "--claimed-unit", unit, "--claim-text", q, "--setting", setting, "--extraction-method", "full-read", "--figure-role", role, "--root-type", rt, "--measurement-paradigm", par, "--device-class", dc, "--source-section", place, "--relation", "none"]
    if cmp: a += ["--comparator", cmp]
    if aw: a += ["--value-as-written", aw]
    if root != "": a += ["--root-ref-id", root or ref]
    if echo: a += ["--echo-of", echo]
    if ju: a += ["--jurisdiction", ju]
    if loc: a += ["--locator-scheme", "section", *loc]
    for f, v in lens: a += [f, v]
    a += ["--lens-basis", basis, "--lens-basis-text", btext]
    if breason: a += ["--lens-basis-reason", breason]
    if conn: a += ["--lens-connection-ref", conn]
    o = r(k, *a)
    if o and en: r(k + ".en", "record-translation", "--source-table", "source_value_extractions", "--source-column", "claim_text", "--source-row-id", o["extraction_id"], "--target-language", "EN", "--stage", "judgment", "--text", en, "--translator-kind", "model", "--translator-name", "claude-opus-5-6")
