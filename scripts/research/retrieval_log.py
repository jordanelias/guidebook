#!/usr/bin/env python3
"""
scripts/research/retrieval_log.py — persist what was actually retrieved.

WHY
---
On 2026-08-19 the first research batch after the restart wrote FABRICATED author
lists onto all five of its admissions, and stamped them
`verification_status='VERIFIED'`, `verified_by_tool='crossref'`,
`verification_method='tool'`, `metadata_quality='COMPLETE'`.

The retrieval had genuinely happened — the reference counts stored alongside match
Crossref exactly, and those numbers exist nowhere but that payload. The author
array was in the same JSON object and was overwritten from memory.

Nothing could detect it, for one structural reason:

    verification_method='tool' was a SELF-ASSERTION WITH NO ARTEFACT BEHIND IT.

No gate could tell an executed retrieval from a claimed one, because the evidence
of the retrieval was never kept. Finding it took an adversarial pass and five
agents. With the payload on disk it is a one-line diff.

Owner ruling, 2026-08-19: "the repository has more than enough room to store
scratchpad logs if they're ever needed. it is very unlikely we will ever have to
look through them unless we are auditing for fidelity."

That is exactly the value profile of this log — near-zero read frequency, and
irreplaceable in the one case that matters.

USE
---
    from retrieval_log import fetch
    payload = fetch("https://api.crossref.org/works/10.xxxx/yyy", session=S,
                    purpose="crossref metadata for REF-00965")

`fetch` returns the parsed JSON *and* writes the raw bytes under
`retrieval-log/<session>/`, with a manifest line recording url, sha256, byte
count, HTTP status, and the UTC timestamp. Writes happen BEFORE the caller sees
the data, so a caller cannot log a different payload than the one it acted on.
`fetch` returns None -- but STILL writes the artefact and manifest line -- for a
non-2xx status as well as for a transport failure or an unparseable body: a 404
or a publisher interstitial is retrieved evidence of a failed retrieval, not
absence of evidence, and CLAUDE.md 5(c) is the reason that distinction is kept
rather than dropped along with the rest of the failure.

    python3 scripts/research/retrieval_log.py --verify-authors --session <id>

verifies stored authors against the LOGGED payload — offline, no network, and
authoritative as-of-retrieval rather than as-of-audit. That distinction matters:
re-fetching at audit time cannot detect a record that was correct when written and
has since been corrected upstream, nor can it run when the API is unreachable.
"""

import argparse
import codecs
import functools
import hashlib
import html
import json
import os
import re
import sqlite3
import subprocess
import sys
import tempfile
import unicodedata
import urllib.parse
from datetime import datetime, timezone
from decimal import Decimal
from pathlib import Path


def _norm(s):
    """Fold accents and case before comparing surnames.

    A stored "Rosas-Perez" against an actual "Rosas-Pérez" is the SAME PERSON
    differently encoded; the failure this module detects is a DIFFERENT person.
    A plain .lower() compare called that a mismatch, which meant this verifier
    and the since-retired scripts/audit/author_fidelity_audit.py — two checks of one
    property, shipped in the same commit — returned opposite answers on REF-00965.
    Two verifiers with divergent match rules is a defect, not depth; the second one
    is gone and this is now the only place the rule lives.

    Typographic punctuation folds the same way and for the same reason. A stored
    "D'Cruz" against a logged "D\u2019Cruz" is one person and one apostrophe in two
    encodings; on 2026-09-02 that difference alone printed a FAIL over REF-00975,
    and a fidelity check that cries wolf on a curly quote teaches its reader to
    skip the one line that matters.
    """
    s = unicodedata.normalize("NFKD", (s or "").strip().lower())
    s = "".join(ch for ch in s if not unicodedata.combining(ch))
    return s.translate(_PUNCT_FOLD)


# Typographic variants that carry no bibliographic information.
_PUNCT_FOLD = {ord(c): "'" for c in "\u2018\u2019\u02bc\u00b4`"}
_PUNCT_FOLD.update({ord(c): '"' for c in "\u201c\u201d"})
_PUNCT_FOLD.update({ord(c): "-" for c in "\u2010\u2011\u2012\u2013\u2014\u2212"})


def _norm_title(s):
    """Compare titles on their WORDS, not their typesetting.

    Crossref renders an en-dash where a DB row carries a hyphen, capitalises
    differently, and sometimes carries trailing whitespace. None of that is a
    bibliographic disagreement. A different WORD is.
    """
    s = unicodedata.normalize("NFKD", (s or "").lower())
    s = "".join(ch for ch in s if not unicodedata.combining(ch))
    return " ".join("".join(ch if ch.isalnum() else " " for ch in s).split())


def _given_conflict(real, stored):
    """True only when two given names cannot be the same person's.

    "J." against "Jonathan" is one person under two house styles; "Naoji" against
    "Toshiyuki" is a DIFFERENT PERSON, and until 2026-09-02 this module compared
    family names alone, so it printed CLEAN over exactly that substitution in
    REF-00976. The test is provable rather than inferred — an abbreviation is a
    prefix, and nothing else is excused.
    """
    a, b = _given_tokens(real), _given_tokens(stored)
    if not a or not b:
        return False              # one side is silent: incompleteness, not falsehood
    if len(a) != len(b):
        return False              # one house style carries a middle name, one does not
    # Every token must be able to be the other's abbreviation. "h" / "h" and
    # "dirkjan" / "dirkjan" pass; "naoji" / "toshiyuki" cannot.
    return not all(x.startswith(y) or y.startswith(x) for x, y in zip(a, b))


def _given_tokens(s):
    """A given name as its name-parts, with all typesetting discarded.

    Crossref renders Veeger's initials as "Dirkjan (H. E. J.)" where the DB holds
    "Dirkjan H. E. J.", and "Wiebe H.K." against "Wiebe H. K.". Parentheses and
    the spacing of stops are house style. Comparing the raw strings made both of
    those FAILs on 2026-09-02 — noise filed beside the two real substitutions in
    the same run, which is how a real finding gets scrolled past.
    """
    s = _norm(s)
    return "".join(ch if ch.isalnum() else " " for ch in s).split()

LOG_ROOT = Path(os.environ.get("GUIDEBOOK_RETRIEVAL_LOG", "retrieval-log"))
DB_PATH = Path(os.environ.get("GUIDEBOOK_DB_PATH", "data/guidebook.db"))


def _now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def _extension_for(body):
    """Name the artefact for what it CONTAINS, not for what we hoped to fetch.

    Fixed 2026-08-22 (defect B5-f, commit e326e46). Every artefact was written as
    `<sha16>.json` regardless of content type, so a full-text attempt that returned
    HTML, XML or an empty body landed as an unparseable `.json` — and `check_json`
    (registry `syntax` battery, kinds `[always]`, **BLOCKING**) parses every .json in
    the tree. Six of fifteen artefacts failed it on 2026-08-20. That was repaired IN
    DATA ONLY, by hand-renaming the offending files and hand-editing the manifest, so
    the gate passed while the cause stayed live: the very next non-JSON retrieval
    would have re-reddened CI, and "attempt the publisher full text" is exactly the
    R10 ladder rung that returns HTML.

    Sniff the body rather than trusting the URL: `api.crossref.org` can return an
    HTML error page, and a repository PDF endpoint can return JSON metadata.
    """
    # ACCEPTS BYTES as of 2026-09-02. It previously took str, which forced fetch() to
    # decode the body before sniffing it -- and that decode is what silently corrupted
    # every non-UTF-8 artefact. Binary formats are identified by magic number, which is
    # what they are actually identified by; the text branches decode a small head
    # tolerantly, because a sniffer must never raise on the bytes it is inspecting.
    if isinstance(body, bytes):
        raw = body.lstrip()[:512]
        if raw.startswith(b"%PDF-"):
            return ".pdf"                  # the format Co-1 and DPO evidence arrives in
        if raw[:4] in (b"PK\x03\x04", b"PK\x05\x06"):
            return ".zip"                  # .docx/.xlsx/.epub are zips; do not claim more
        if raw.startswith(b"\xd0\xcf\x11\xe0"):
            return ".doc"                  # OLE2: legacy .doc/.xls
        if raw[:3] == b"\xef\xbb\xbf":
            raw = raw[3:]                  # strip a UTF-8 BOM before the text sniffs
        head = raw.decode("utf-8", errors="replace").lstrip()
    else:
        head = body.lstrip()[:512]
    if not head:
        return ".txt"                      # a recorded empty response is evidence too
    if head[0] in "{[":
        try:
            json.loads(body)
            return ".json"
        except Exception:
            pass                           # looks like JSON, is not — do not claim .json
    low = head.lower()
    if low.startswith("<?xml") or low.startswith("<!doctype xml"):
        return ".xml"
    if low.startswith("<!doctype html") or low.startswith("<html") or "<html" in low[:200]:
        return ".html"
    if low.startswith("<"):
        return ".xml"
    return ".txt"


def fetch(url, session, purpose="", timeout=40, stamp=None, ref_id=None):
    """Retrieve a URL, PERSIST the raw response, then return the parsed JSON.

    The write happens before the return, deliberately: the artefact on disk is the
    bytes the caller actually received, not a later re-fetch that may differ.

    Returns None on ANY failure: curl itself failing (no HTTP response at all), an
    empty body, a body that is not JSON -- OR, as of 2026-09-13, an HTTP status
    outside 2xx. The artefact and the manifest line are written regardless: a
    failed retrieval is still evidence of what was attempted and what came back,
    and CLAUDE.md 5(c) is exactly the case for keeping it (see `status` below).
    """
    # BYTES, NOT TEXT, AND FOLLOW REDIRECTS. Both fixed 2026-09-02 after measurement.
    #
    # This function's docstring promises "the artefact on disk is the bytes the caller
    # actually received". With `text=True` that promise was FALSE for every non-UTF-8
    # body, and false SILENTLY -- no exception, exit code 0. curl decoded the bytes with
    # replacement characters, `body.encode("utf-8")` re-encoded the damaged text, and the
    # manifest recorded a sha256 of the damage. Measured on a real RCOT PDF: stored
    # bdfeba45..., actually received ab78cbbc... . A logger whose hash does not identify
    # what arrived cannot support the fidelity audit it exists for, and PDF is the format
    # Co-1 and disability-led evidence overwhelmingly arrives in.
    #
    # `-L` because a DOI is a 302. Without it the artefact was the redirect stub: one
    # 0-byte figshare line sits in this session's manifest as evidence of exactly that.
    #
    # This is the ROOT CAUSE of D04-032, which was closed on 2026-09-02 by reconstructing
    # a manifest for 58 unlogged payloads. That fix treated the symptom -- it never asked
    # why the payloads were unlogged. This is why.
    #
    # HTTP STATUS, NOT JUST EXIT CODE. Fixed 2026-09-13. `curl` without `--fail` exits 0
    # for ANY completed HTTP transaction, 404 and publisher interstitial included -- the
    # body it hands back is an error page, and until now the manifest recorded that as a
    # successful retrieval indistinguishable from the real thing. `-o <tempfile> -w
    # '%{http_code}'` sends the body straight to disk untouched and returns ONLY the
    # final status code (final, because of `-L`: the code after redirects are followed,
    # which is the code for the bytes actually stored) on stdout -- so the body is never
    # routed through Python at all before being read back as bytes, and the "capture
    # bytes exactly" promise above is unaffected by this change; it is the same promise,
    # applied one file-write earlier. A transport failure that never got an HTTP response
    # (DNS, TLS, timeout before headers) reports "000" from curl, which is not a status
    # and is stored as `status: null` rather than invented as 0 or 200.
    fd, tmp_path = tempfile.mkstemp(prefix="retrieval-log-", suffix=".tmp")
    os.close(fd)
    tmp = Path(tmp_path)
    try:
        # CONTENT TYPE IS CAPTURED, added 2026-09-17, and the charset inside it is the
        # reason. The server's `Content-Type: text/html; charset=Shift_JIS` is the ONLY
        # authoritative statement of how these bytes decode, and it was being thrown away
        # at the one moment it exists. Everything downstream then assumed UTF-8, so a
        # Japanese, Chinese, Korean or Arabic page served in a legacy encoding became
        # mojibake in the verifier while its sha256 stayed perfectly valid. Two fields on
        # one -w is a tab-separated line, parsed below.
        r = subprocess.run(
            ["curl", "-sS", "-L", "--max-time", str(timeout),
             "-o", str(tmp), "-w", "%{http_code}\t%{content_type}", url],
            capture_output=True)
        body = tmp.read_bytes() if tmp.exists() else b""  # bytes, straight off disk
    finally:
        tmp.unlink(missing_ok=True)
    raw_w = r.stdout.decode("ascii", errors="replace").strip()
    code_raw, _, content_type = raw_w.partition("\t")
    code_raw = code_raw.strip()
    content_type = content_type.strip() or None
    # curl's own sentinel for "no HTTP response was ever received" is the literal
    # string "000" (measured: a proxy CONNECT failure prints it, curl exit 56).
    # That is not a status code -- 0 is not in any HTTP spec -- so it is None, the
    # same as a stdout curl could not produce a code for at all.
    status = (int(code_raw) if code_raw.isdigit() and len(code_raw) == 3
               and code_raw != "000" else None)
    d = LOG_ROOT / _session_stem(session)
    d.mkdir(parents=True, exist_ok=True)
    sha = hashlib.sha256(body).hexdigest()  # of what arrived, not of a lossy decode
    artefact = f"{sha[:16]}{_extension_for(body)}"
    (d / artefact).write_bytes(body)
    with open(d / "manifest.jsonl", "a", encoding="utf-8") as fh:
        fh.write(json.dumps({
            "retrieved_at": stamp or _now(), "url": url, "purpose": purpose,
            # STRUCTURED ref_id, added 2026-09-13. Every ref_id the manifest carried
            # before this was free text inside `purpose`, so nothing downstream could
            # scope a quote check to the source it is attributed to -- and
            # `quote_in_artefacts` below says exactly that residual out loud rather
            # than pretending a corpus-wide byte match proves attribution.
            "ref_id": ref_id,
            "sha256": sha, "bytes": len(body), "exit": r.returncode,
            "status": status, "artefact": artefact,
            # The server's own statement of how to decode these bytes. Null for every
            # artefact retrieved before 2026-09-17, which is why _decode_artefact()
            # below must still work from the bytes alone.
            "content_type": content_type,
        }, ensure_ascii=False) + "\n")
    if r.returncode != 0 or not body.strip():
        return None
    if status is None or not (200 <= status < 300):
        return None                        # HTTP-layer failure: recorded above, not hidden
    try:
        # Decode ONLY to parse, never to store. A binary body simply is not JSON, and
        # `errors="replace"` keeps that a clean None rather than an exception raised
        # after the artefact is already safely on disk.
        return json.loads(body.decode("utf-8", errors="replace"))
    except Exception:
        return None


def derive(payload, session, source_artefact, purpose="", ref_id=None, kind=None,
           stamp=None):
    """Persist an artefact DERIVED from bytes already on disk, not fetched from a host.

    WHY THIS IS SEPARATE FROM fetch(). fetch() promises the artefact is "the bytes the
    caller actually received". A reference list read out of a scanned PDF was never
    received from anywhere -- it was produced HERE, by an extraction that can be wrong.
    Writing it through fetch() with a pretend URL would buy mining_screen.py an input at
    the cost of the one promise this module exists to keep, and the repository has
    already been bitten by a derived figure wearing a retrieved figure's clothes.

    So a derived artefact is marked as one, in three ways a reader cannot miss:
      * `derived: true` and a `provenance` block naming the extractor and its input;
      * `url` carries a `derived:` scheme, which is not a URL and cannot be re-fetched;
      * `status` is null -- there was no HTTP transaction -- which _failed_retrievals()
        already reads as "not a failure" rather than inventing a code for it.

    The caller supplies `payload` as a dict. It is stored verbatim, so whatever
    uncertainty the extraction carries must be IN it (per-entry damage flags, an
    explicit `ocr_damaged`), not in a sentence about it somewhere else.
    """
    d = LOG_ROOT / _session_stem(session)
    d.mkdir(parents=True, exist_ok=True)
    # THE SOURCE MUST RESOLVE, or the provenance chain this function promises dangles.
    # Its whole point is that a later reader can check a transcription against the bytes
    # it came from; an unvalidated free string cannot support that, and the first two
    # derived artefacts written in this repository named a PDF that is in neither this
    # session's directory nor its manifest -- it lives in the session that fetched it.
    # So: resolve here or in any session's log, and refuse otherwise.
    if not (d / source_artefact).exists() and not any(
            (m.parent / source_artefact).exists() for m in LOG_ROOT.glob("*/manifest.jsonl")):
        raise ValueError(
            f"derive(): source_artefact {source_artefact!r} resolves to no file under "
            f"{LOG_ROOT}/. A derived artefact whose source cannot be found is not "
            f"provenance, it is an assertion. Pass the artefact filename as the session "
            f"that RETRIEVED it stored it.")
    body = json.dumps(payload, ensure_ascii=False, indent=2).encode("utf-8")
    sha = hashlib.sha256(body).hexdigest()
    artefact = f"{sha[:16]}.json"
    (d / artefact).write_bytes(body)
    _append_derived(d, artefact=artefact, sha=sha, nbytes=len(body),
                    source_artefact=source_artefact, kind=kind, purpose=purpose,
                    ref_id=ref_id, content_type="application/json", stamp=stamp)
    return d / artefact


def record_file(path, session, source_artefact, purpose="", ref_id=None,
                kind="render", stamp=None):
    """Attest a file ALREADY WRITTEN into a session log, by giving it a manifest line.

    derive() persists a dict it is handed; this records bytes that already exist on disk
    -- a rendered page image, say. Without it, page renders were unattested files sitting
    in an evidence log: invisible to _manifest_records, _unparsed_payloads and
    _failed_retrievals, with no sha256, no record of what they were rendered from and no
    timestamp. page_image.py's promise that "a later reader can check the transcription
    against the same bytes" cannot rest on files nothing accounts for.
    """
    d = LOG_ROOT / _session_stem(session)
    d.mkdir(parents=True, exist_ok=True)
    path = Path(path)
    body = path.read_bytes()
    sha = hashlib.sha256(body).hexdigest()
    _append_derived(d, artefact=path.name, sha=sha, nbytes=len(body),
                    source_artefact=source_artefact, kind=kind, purpose=purpose,
                    ref_id=ref_id,
                    content_type="image/png" if path.suffix == ".png" else None,
                    stamp=stamp)
    return sha


def _append_derived(d, *, artefact, sha, nbytes, source_artefact, kind, purpose,
                    ref_id, content_type, stamp=None):
    """The manifest line for a DERIVED artefact, written in exactly one place.

    There was no manifest writer: fetch(), derive(), record_file() and
    reconstruct_manifest() each assembled the dict by hand, and they had already drifted
    -- reconstruct_manifest emits no ref_id, status or content_type; fetch emits no
    `derived`. Four writers against one reader (_manifest_records) is the shape that lets
    a new field reach three lines out of four. This collapses the two derived writers;
    fetch() keeps its own because it carries HTTP facts (exit, status) that no derivation
    has, and merging those branches would cost the promise its docstring makes.
    """
    with open(d / "manifest.jsonl", "a", encoding="utf-8") as fh:
        fh.write(json.dumps({
            "retrieved_at": stamp or _now(),
            "url": f"derived:{kind}/{sha[:16]}/{source_artefact}",
            "purpose": purpose, "ref_id": ref_id, "sha256": sha, "bytes": nbytes,
            "exit": 0, "status": None, "artefact": artefact,
            "content_type": content_type,
            "derived": True, "derived_from": source_artefact, "derivation_kind": kind,
        }, ensure_ascii=False) + "\n")


def _session_stem(session):
    """Accept both spellings of a session id.

    The DB stores the BARE STEM; sessions/LATEST and emit_data_migration --session
    take the `.md` form; and run_checks.py expands @SESSION@ from the pointer, so a
    registered check receives the `.md` form. CLAUDE.md §7 lists this as a standing
    trap — "getting it wrong scopes a gate to nothing and it passes green" — and
    this module was registered with the wrong one on its first day. Normalise here
    rather than requiring every caller to remember.
    """
    return session[:-3] if session.endswith(".md") else session


def _manifest_records(session):
    """Every manifest line for a session, in file order. The record of what was FETCHED.

    Separate from _logged_payloads because the two answer different questions:
    this one says what bytes exist, that one says which of them this module can
    parse. Conflating them is how the drop below stayed invisible.
    """
    session = _session_stem(session)
    man = LOG_ROOT / session / "manifest.jsonl"
    if not man.exists():
        return []
    return [json.loads(line) for line in man.read_text(encoding="utf-8").splitlines()
            if line.strip()]


def _logged_payloads(session):
    """Every payload logged for a session, newest last, keyed by URL.

    JSON ONLY, and that is a real limit rather than an implementation detail: a
    payload whose bytes are not JSON is dropped here and this dict is the input to
    every comparison the module makes. Callers that report on coverage MUST call
    _unparsed_payloads() as well; the CONTRACT of this function is deliberately
    unchanged (scripts/db.py's correct-source path depends on it returning parsed
    Crossref-shaped dicts), so the honesty has to be added beside it, not inside it.
    """
    session = _session_stem(session)
    out = {}
    for rec in _manifest_records(session):
        p = LOG_ROOT / session / rec["artefact"]
        if p.exists():
            try:
                out[rec["url"]] = json.loads(p.read_text(encoding="utf-8"))
            except Exception:
                pass
    return out


def _unparsed_payloads(session):
    """The payloads _logged_payloads() drops. Returns [(artefact, url, why), ...].

    ADDED 2026-09-10, because the drop was a bare `except: pass` and therefore
    silent. On the 2026-09-02 batch it discards every .xml and .pdf artefact in the
    log — including the PubMed efetch abstracts behind REF-00971/972/974 and the PMC
    full text behind REF-00973, which are exactly the bytes that carry the study
    DESIGN that `evidence_sources.scope` is derived from. A verifier that cannot see
    the design-bearing bytes and prints CLEAN is CLAUDE.md 5(a) at the input.

    This function does not fix that. It makes it PRINTABLE, so no CLEAN verdict is
    issued over an unstated blind spot. Teaching the module to read PubMed XML was
    weighed and declined on 2026-09-10: measured on the live corpus, every
    DOI-bearing source already indexes through a richer Crossref or Unpaywall
    payload, so an adapter would newly examine nothing today while risking the
    displacement of richer records in _index_by_doi's ranking. It is recorded as
    owed work in workplan/2026-09-10-b5b-scope-owner-escalation.md §7 rather than
    half-built here.
    """
    session = _session_stem(session)
    out = []
    for rec in _manifest_records(session):
        p = LOG_ROOT / session / rec["artefact"]
        if not p.exists():
            out.append((rec["artefact"], rec.get("url", ""), "artefact missing from disk"))
            continue
        try:
            json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            ext = p.suffix or "(no extension)"
            why = f"not JSON ({ext}); this module parses Crossref-shaped JSON only"
            out.append((rec["artefact"], rec.get("url", ""), why))
    return out


def _failed_retrievals(session):
    """Manifest lines whose retrieval did not succeed at the HTTP layer.

    Added 2026-09-13 alongside the `status` field. A record here means the artefact
    and manifest line exist -- evidence that an attempt was made and exactly what
    came back -- but the bytes are NOT a usable retrieval: either curl itself never
    got an HTTP response (`exit` != 0) or it did and the final status (after any
    redirect -L followed) was outside 2xx.

    Older manifest lines, written before this field existed, carry no `status` key
    at all. Those are read here as UNKNOWN, never as failed: a missing field is
    silence, and silence is not evidence of failure any more than it was evidence
    of success (the defect this whole module exists to correct, one field over).

    Deliberately does NOT change what `_logged_payloads()` returns -- that
    function's docstring already establishes the pattern this follows: honesty
    about a payload's status is added BESIDE the parser, never folded inside it,
    so a caller with an older, narrower notion of what that function returns (see
    scripts/db.py's correct_source, which depends on its contract) is not silently
    handed different data.
    """
    session = _session_stem(session)
    return [(rec.get("artefact", ""), rec.get("url", ""), why)
            for rec in _manifest_records(session)
            for why in [_failure_reason(rec)] if why]


def _failure_reason(rec):
    """Why one manifest line is not a usable retrieval, or None if it is. The rule
    `_failed_retrievals` applies, in one place, so presence mode cannot read a 403
    interstitial as the source's text while the JSON path refuses to."""
    exit_code = rec.get("exit", 0)
    status = rec.get("status")
    if exit_code != 0:
        return f"curl exit {exit_code}: no HTTP response reached"
    if status is not None and not (200 <= status < 300):
        return f"HTTP {status}"
    return None


# Locator columns a source may carry INSTEAD of a DOI, in the order they are tried
# against the manifest. REF-00978 -- the corpus's only Co-1 source, whose warrant
# CLAUDE.md 6 calls "the worst failure available here" -- has no DOI at all: it is a
# PDF URL. Until 2026-09-10 verify_authors() selected `WHERE COALESCE(doi,'') <> ''`,
# so that row was filtered out BEFORE the loop and never reached the `unlogged` list
# either. Output: EXAMINED: 8 of nine sources, verdict CLEAN, and nothing anywhere
# said which one was missing.
_ALT_LOCATORS = ("url", "pmid", "pmcid", "handle", "isbn")


# Bibliographic fields this verifier can check against a Crossref payload, and the
# payload key each is derived from. Deliberately NOT exhaustive: only fields where
# the payload is unambiguously authoritative.
# journal_name and publisher ADDED 2026-09-20, TO KEEP AN INVARIANT TRUE RATHER THAN TO
# widen a check. db.py's _CORRECTABLE header states the boundary: the fields that writer
# may touch are "EXACTLY what retrieval_log --verify-authors can prove against a payload.
# A field the verifier cannot check is a field this writer must not touch." Batch 19 added
# journal_name and publisher to _CORRECTABLE without adding them here, which broke that
# invariant and made correct-source's own refusal message false -- it names the fields as
# ones the verifier can prove, while the verifier had never looked at container-title.
# The concrete cost: REF-01006 was stamped metadata_quality='COMPLETE' with journal_name
# NULL, author_fidelity reported it clean, and GAP-031 had already recorded that the venue
# of every source in this project existed only in prose and in payloads.
_BIBLIO_FIELDS = (
    ("volume",         lambda m: m.get("volume")),
    ("issue",          lambda m: m.get("issue")),
    ("article_number", lambda m: m.get("article-number")),
    ("pages",          lambda m: m.get("page")),
    ("pub_year",       lambda m: (((m.get("issued") or {}).get("date-parts") or [[]])[0] or [None])[0]),
    ("journal_name",   lambda m: next((t for t in (m.get("container-title") or []) if t),
                                      None)),
    ("publisher",      lambda m: m.get("publisher")),
    # ADDED 2026-11-06 with the run-pipeline adversarial pass: Crossref carries these, so the verifier
    # proves them and correct-source (built from this tuple) may write them. ISBN and ISSN are lists in the
    # payload (print and electronic); the first is compared, so a stored second value reads as a mismatch
    # to be looked at, never as a silent pass.
    ("isbn",           lambda m: next((v for v in (m.get("ISBN") or []) if v), None)),
    # ADDED 2026-11-15 (T-027 critic): Crossref's `original-title` is the work's title in its own language; ten logged
    # payloads carry one. The first is compared, as for isbn.
    ("original_title", lambda m: next((v for v in (m.get("original-title") or []) if v), None)),
    ("issn",           lambda m: next((v for v in (m.get("ISSN") or []) if v), None)),
    ("edition",        lambda m: m.get("edition-number")),
)

# THE ONE HOME. db.py's _CORRECTABLE is built from this rather than restating it, because
# its own header declares the invariant -- the correctable set is "EXACTLY what
# retrieval_log --verify-authors can prove against a payload" -- and that invariant was
# broken by hand within hours of being written: journal_name and publisher were added to
# _CORRECTABLE and not here, which made correct-source's refusal message false. Two
# hand-maintained tables that must agree, held together by a comment, is rule 5 in Python
# inside the module that enforces rule 5 in the data. Now the invariant holds by
# construction and a new field cannot be added to one side only.
PAYLOAD_FIELDS = _BIBLIO_FIELDS

# Columns any one of which may legitimately carry the payload's title. A
# non-English source stores its native title in `pub_title` or `original_title`, so a
# payload title matching ANY of them is a match. Checked as a set, never as a single
# column, or every Japanese admission reads as a fabrication. A title's English
# translation is a `translations` row (T-049), our text and not the source's, so it is
# not compared with a payload: the retired `pub_title_en` column is not read here.
_TITLE_COLS = ("pub_title", "original_title", "chapter_title", "book_title")



# ---------------------------------------------------------------------------
# Is an asserted quote actually in the bytes we received?
# ---------------------------------------------------------------------------

_TAG = re.compile(r"<[^>]{0,200}>")
# RETIRED 2026-09-16: `[^0-9a-z]+`. It kept ASCII letters and digits and deleted
# everything else, which meant it deleted EVERY CHARACTER OF EVERY NON-LATIN SCRIPT.
# Measured on the Japanese Co-1 source admitted this session (REF-00989): the
# 45-character sentence 「8分の１より勾配がある場合は、いくらスロープがあっても車椅子を
# 自走で上るのは不可能に近いです。」 normalised to the single character `8`. So did the
# INVENTED sentence 「この文章はコーパスに存在しません8」 ("this sentence does not exist
# in the corpus"), and it therefore VERIFIED against the artefact.
#
# That is the 2026-08-19 fabrication passing the check built to stop it (CLAUDE.md
# §5(c)), for every source in Japanese, Chinese, Korean, Arabic, Hindi or Bengali --
# six of the nineteen languages skills/multilingual-research_SKILL.md obliges. The
# check did not merely weaken outside Latin script; it examined nothing and said PASS,
# which is §5(a) in the one place the project cannot afford it.
# ---------------------------------------------------------------------------


@functools.lru_cache(maxsize=65536)
def _quote_char(ch):
    """(kind, kept text) of one character for `normalise_quote`. Kind says what a following combining
    mark attaches to: `mark` (a mark itself); `ignore` (a space, a format character such as a joiner, or a
    variation selector: it neither emits nor changes what a mark attaches to); `fold` (a letter of Latin,
    Greek or Cyrillic, whose accents fold away); `word` (a letter of any other script, whose marks are part
    of the word); `other` (a digit, a symbol, punctuation: a mark after it is stray). Kept text is what a
    base character contributes: its ASCII value for a decimal digit, itself for a letter or digit."""
    cat = unicodedata.category(ch)
    name = unicodedata.name(ch, "")
    if cat.startswith("M"):
        return ("ignore", "") if name.startswith("VARIATION SELECTOR") else ("mark", ch)
    if cat in ("Zs", "Cf"):
        return "ignore", ""
    if cat == "Nd":
        return "other", str(unicodedata.decimal(ch))     # every decimal digit folds to ASCII
    if cat.startswith("L"):
        return ("fold" if name.startswith(("LATIN", "GREEK", "CYRILLIC")) else "word"), ch
    return "other", ch if ch.isalnum() else ""


def normalise_quote(text):
    """Reduce prose to the letters and digits it contains, in order (and, outside Latin, Greek and
    Cyrillic, the marks that belong to those letters).

    WHY NOT A RAW BYTE SUBSTRING, which is what this replaced. Measured across the ten
    committed extractions on 2026-09-13: TWO failed a byte-substring check and BOTH were
    genuine quotes.

      * REF-00973, method `full-read`. The payload is JATS XML, so the sentence reads
        `<xref rid="..." ref-type="fig">Figure 2</xref> shows that the MD risk is
        greater...` while the stored quote reads `Figure 2 shows that the MD risk is
        greater...`. Inline markup splits every sentence that cites a figure, a table or
        a reference -- which is to say the most citable sentences in the best artefacts.
      * REF-00979, `Abstract, Results`. The publisher wrote `...between 4 degrees and 10
        degrees .` with a space before the full stop.

    So the raw check was ANTI-CORRELATED WITH EVIDENTIAL QUALITY: it rejected careful
    reading of full text and accepted, unchanged, a bibliographic TITLE lifted from an
    esummary record. Normalising to letters and digits tolerates markup, whitespace and
    punctuation while still requiring the same words in the same order -- a quote must
    still BE a quote, it just no longer has to survive the publisher's typography.

    WHAT "LETTERS AND DIGITS" MEANS, fixed 2026-09-16. It means Unicode's, not ASCII's.
    See the retired `_NOISE` above for what the ASCII reading did to non-Latin script and
    why it is a fabrication hole rather than a rough edge. Three properties are kept:

      * NFKC FIRST, so a full-width digit folds to its ASCII twin. A Japanese source
        writing 8分の１ and a claimed_value written 1/8 are the same number; before this,
        `re.findall(r"\\d+", ...)` in db.py extracted the full-width １ as a digit (Python's
        \\d is Unicode-aware) while this function deleted it (this one was not), so the two
        halves of one check disagreed and no CJK numeral could ever pass.
      * MARKS ARE KEPT OUTSIDE LATIN, GREEK AND CYRILLIC (T-009, 2026-11-15). The loop below drops
        a combining mark only after a base letter of those three scripts. Everywhere else it is
        the difference between two words: Hindi कि and की, Thai ไม่ and ไม้, Arabic كَتَبَ and
        كُتُبٌ, Japanese か and が verified as one quote when every mark was stripped. The test is
        the base character's Unicode name, never a list of languages. Every Unicode decimal
        digit folds to its ASCII value (NFKC folded only the full-width ones).
      * ACCENTS FOLD rather than vanish. `Pérez` now normalises to `perez`, not `prez`:
        the old filter DELETED the é, so a quote typed `Perez` (-> `perez`) could not match
        an artefact reading `Pérez` (-> `prez`). That asymmetry was silent.
      * Markup, whitespace and punctuation are still discarded, which is the whole reason
        this replaced a raw byte substring.
    """
    s = unicodedata.normalize("NFKD", unicodedata.normalize("NFKC", _TAG.sub(" ", text or "")).lower())
    out, marks, word = [], [], False
    for ch in s:
        kind, kept = _quote_char(ch)
        if kind == "mark":
            # Kept only on a letter of a script other than Latin, Greek and Cyrillic (an Indic vowel
            # sign, a Thai tone, Arabic or Hebrew pointing, the voicing mark that makes か が). On any
            # other base it is an accent or a stray: `Pérez` meets `Perez`, and the space + accent that
            # NFKC makes of a spacing `´` is nothing.
            if word:
                marks.append(ch)
        elif kind != "ignore":
            out.extend(sorted(marks))     # marks of one base in code order: PDF and HTML order them differently
            marks = []
            word = kind == "word"
            out.append(kept)
    out.extend(sorted(marks))
    return unicodedata.normalize("NFC", "".join(out))        # recompose kana and Hangul


# One head (a plain digit run, or 1-3 digits grouped in threes by spaces or apostrophes), then any
# decimal/grouping tail. A ratio mark may have spaces around it (`1 : 12`).
_NUM_RUN = re.compile(r"(\d{1,3}(?:[ '\u2019]\d{3})+(?!\d)|\d+)((?:[.,]\d+)*)")
_RATIO_JOIN = re.compile(r"[ ]*[:/\u2236][ ]*")       # NFKC leaves U+2236 (the ratio sign) alone
_SEP = r"[ '\u2019]"


def _read_run(head, tail):
    """(readings, pieces) of one number as written. `readings`: a list of frozensets of Decimal,
    normally one; `pieces`: the digit groups of a grouped number, for the quote side.

    A decimal point or comma (`1.2`, `1,2`); thousands grouped by space, apostrophe, point or comma
    (`1 200`, `1'200`, `1.234,56`, `1,234.56`), or Indian (`1,50,000`). A single group of exactly
    three digits after one mark (`1.200`, `1,200`) is AMBIGUOUS and carries both readings. A run that
    is none of these (`1.2.3`, `10,15,20`) is not one number: each group is its own number.
    No sign, no unit.
    """
    h = re.sub(_SEP, "", head)
    groups = re.findall(r"([.,])(\d+)", tail)
    if not groups:
        return [frozenset({Decimal(h)})], (re.split(_SEP, head) if h != head else [])
    lead = len(h) <= 3 and not h.startswith("0") and h == head
    if len(groups) == 1:
        d = groups[0][1]
        readings = {Decimal(h + "." + d)}
        if len(d) == 3 and lead:
            readings.add(Decimal(h + d))
        return [frozenset(readings)], []
    decimal = None
    if groups[-1][0] != groups[0][0]:                     # `1.234,56`: the last mark is the decimal
        decimal = groups.pop()[1]
    lens = [len(d) for _, d in groups]
    if lead and len({s for s, _ in groups}) == 1 and (
            all(n == 3 for n in lens)
            or (len(h) <= 2 and groups[0][0] == "," and lens[-1] == 3 and all(n == 2 for n in lens[:-1]))):
        digits = [d for _, d in groups]
        value = Decimal(h + "".join(digits) + ("." + decimal if decimal else ""))
        return [frozenset({value})], ([] if decimal else [h, *digits])
    return [frozenset({Decimal(x)}) for x in [h] + re.findall(r"\d+", tail)], []


def _piece(g):
    """A grouped number's digit group as a stated number, unless it is a run of zeros or padded (`000`)."""
    return None if len(g) > 1 and g.startswith("0") else frozenset({Decimal(g)})


def number_tokens(text, quote_side=False):
    """The numbers `text` states, read BEFORE punctuation is removed: [(kind, readings, whole)].

    `kind` is "num" (readings: frozenset of Decimal) or "ratio" (frozenset of (Decimal, Decimal),
    from a symbol ratio of exactly two numbers: `1:12`, `1/12`, `1 : 12`, U+2236). More than one
    reading means the token is ambiguous. `whole` is False for a token that is only part of another:
    emitted when `quote_side` is true, because a quote that says `AS 1428.1:2021` states 1428.1
    and 2021, and a table cell `800 750` or `100,200,300` states 800 and 750, or 100, 200 and 300;
    the claimed value is read with `quote_side` false and states only what it says. This function
    names no word of any language; CJK numerals are converted by the caller before it reads a
    quote (`db._cjk_to_arabic`).

    Read: a leading-dot decimal (`.5`, not `Fig.2`); a superscript or other non-decimal digit
    (`1200\u00b9`, a footnote mark) is a break, not a digit. INHERENT AMBIGUITY, resolved by letting a
    token match either reading: a space after a ratio (`1:15 333` is 1:15 and 333, or 1:15333; both
    ratios are emitted) and a space-grouped number beside another (`1 in 12 300` states 12 and 12300
    at once on the quote side only through its whole reading). NOT READ, and with no route except
    the stop-and-report of the task file: fractions (`1/2` is read as a ratio, `\u00bd` is two
    numbers), mixed numbers, powers of ten (`1.2 x 10^3`), an Arabic decimal separator, a leading
    comma decimal (`,5`), a worded ratio (`1 in 12`: two numbers, matched by operands).
    """
    s = _TAG.sub(" ", text or "")
    s = "".join(" " if c.isdigit() and not c.isdecimal() else c for c in s)
    s = re.sub(r"(?<![\w.,])\.(?=\d)", "0.", unicodedata.normalize("NFKC", s))
    out, pos = [], 0
    while True:
        m = _NUM_RUN.search(s, pos)
        if not m:
            return out
        runs = [m]
        while (j := _RATIO_JOIN.match(s, runs[-1].end())) and (n := _NUM_RUN.match(s, j.end())):
            runs.append(n)
        pos = runs[-1].end()
        read = [_read_run(r.group(1), r.group(2)) for r in runs]
        pieces = [[p for p in map(_piece, ps) if p] if quote_side else [] for _, ps in read]
        if len(runs) == 2 and all(len(x[0]) == 1 for x in read):
            a, b = read[0][0][0], read[1][0][0]
            out.append(("ratio", frozenset((x, y) for x in a for y in b), True))
            if quote_side:
                out += [("num", t, False) for t in [a, b, *pieces[0], *pieces[1]]]
                # A table row `5 m 1:15 333 mm` groups the 333 with the 15: the ratio is also read with
                # the piece that touches the mark. A padded piece (`000`) is never one.
                la = _piece(read[0][1][-1]) if read[0][1] else None
                fb = _piece(read[1][1][0]) if read[1][1] else None
                alts = {(la or a, b), (a, fb or b), (la or a, fb or b)} - {(a, b)}
                out += [("ratio", frozenset({(next(iter(x)), next(iter(y)))}), True) for x, y in alts]
            continue
        for (readings, _), ps in zip(read, pieces):
            out += [("num", t, True) for t in readings] + [("num", t, False) for t in ps]


_XMLDECL_RE = re.compile(rb"""<\?xml[^>]{0,200}?encoding\s*=\s*["']([A-Za-z0-9_.:\-]+)["']""",
                         re.I)
_CHARSET_RE = re.compile(rb"""charset\s*=\s*["']?([A-Za-z0-9_.:\-]+)""", re.I)
# UTF-32 BEFORE UTF-16, because BOM_UTF32_LE (ff fe 00 00) STARTS WITH BOM_UTF16_LE
# (ff fe): checking the shorter one first would read every UTF-32-LE document as UTF-16-LE.
_BOMS = ((codecs.BOM_UTF32_LE, "utf-32-le"), (codecs.BOM_UTF32_BE, "utf-32-be"),
         (codecs.BOM_UTF8, "utf-8"),
         (codecs.BOM_UTF16_LE, "utf-16-le"), (codecs.BOM_UTF16_BE, "utf-16-be"))


def decode_artefact(raw, declared=None):
    """Decode a persisted artefact's bytes. Returns (text, encoding) or (None, why).

    THE DEFECT THIS EXISTS FOR, measured 2026-09-17. Every caller decoded artefacts as
    `raw.decode("utf-8", errors="replace")`, so a page served in a legacy encoding became
    U+FFFD soup while its sha256 stayed perfectly valid -- the bytes were faithfully stored
    and then unfaithfully read. Measured on real sentences:

        shift_jis  勾配は、12分の1を超えないこと  -> normalises to 'za121a'
        euc_kr     경사로의 기울기는 8분의 1        -> normalises to '81'
        gb18030    坡道坡度不应大于1:12           -> normalises to 'μyо112'
        latin-1    Rampenläufe dürfen ...        -> 'rampenlufedrfen...'

    The first three cannot match anything, so a genuine quote is refused -- blocking, but
    safe. THE LATIN-1 CASE IS THE DANGEROUS ONE: it yields a plausible, pronounceable body
    that would match a quote typed with the same mangling, so a wrong reading could verify.
    And these are exactly the encodings of the languages skills/multilingual-research_SKILL.md
    obliges: Shift_JIS/EUC-JP, GB18030/Big5, EUC-KR, Windows-1256, ISO-8859-x.

    THE ORDER IS CHOSEN TO AVOID A SECOND TRAP, not merely to try things. A server that
    MIS-declares its charset is common, and honouring a wrong declaration over bytes that
    are plainly UTF-8 would manufacture mojibake from a body that was fine. So valid strict
    UTF-8 always wins: it is a strong signal, because real text in a legacy encoding is
    almost never accidentally valid UTF-8. Only when strict UTF-8 FAILS does a declaration
    get consulted, and then the HTTP header first (the spec's authority), then the document's
    own XML declaration or HTML meta.

    NO STATISTICAL DETECTION, deliberately. A guessed encoding in a FIDELITY check could
    produce a body that looks right and is not, which is the failure this whole module
    exists to prevent. Undecodable is returned as undecodable and reported by the caller.
    """
    for bom, enc in _BOMS:
        if raw.startswith(bom):
            # THE BOM IS STRIPPED EXPLICITLY, not left to the codec. Only `utf-8-sig`
            # consumes its own mark; `utf-16-le` and friends decode it as a literal
            # U+FEFF and prepend it to the text. Caught in testing 2026-09-17: a
            # BOM-bearing UTF-16 document round-tripped to '﻿' + body, which
            # normalise_quote then silently discarded as a non-alphanumeric -- so the
            # bug would have been invisible here and surfaced as an off-by-one somewhere
            # that cared about the first character.
            try:
                return raw[len(bom):].decode(enc), enc
            except UnicodeDecodeError:
                break
    try:
        return raw.decode("utf-8"), "utf-8"          # STRICT, no errors= -- see above
    except UnicodeDecodeError:
        pass
    cands = []
    if declared:
        m = _CHARSET_RE.search(declared.encode("ascii", "ignore"))
        if m:
            cands.append(m.group(1).decode("ascii", "ignore"))
    head = raw[:4096]
    for rx in (_XMLDECL_RE, _CHARSET_RE):
        m = rx.search(head)
        if m:
            cands.append(m.group(1).decode("ascii", "ignore"))
    for enc in cands:
        try:
            return raw.decode(enc), enc
        except (UnicodeDecodeError, LookupError):
            continue
    return None, ("not valid UTF-8 and no usable charset declaration"
                  + (" (tried %s)" % ", ".join(cands) if cands else ""))


def quote_in_artefacts(quote, ref_id=None, session=None):
    """Does `quote` occur in a persisted retrieval artefact? Returns (found, detail).

    THE DISCIPLINE THIS SERVES (CLAUDE.md 5(c)). On 2026-08-19 all five sources in the
    first research batch were stored with invented co-authors -- including the deletion
    of the autistic community co-authors from a Co-1 paper whose Co-1 warrant IS their
    co-authorship. Six gates passed it, because each asked whether the fields were
    POPULATED, never whether they were TRUE. This is the mechanical form of "never write
    a field from memory when a payload is in hand", and it lives here rather than in
    db.py because this module owns the bytes and is deliberately outside the write path.

    SCOPING IS REPORTED, NOT FAKED. When `ref_id` is given, artefacts fetched FOR that
    ref_id are searched first and a hit there is the strong result. A hit in some other
    source's payload is still returned as found -- the words really are in the corpus --
    but the detail says UNSCOPED, because the manifest only began carrying a structured
    ref_id on 2026-09-13 and every artefact retrieved before that has none. Claiming a
    corpus-wide match proves attribution would be the same "populated, not true" error one
    level along; saying which kind of match it was lets a caller decide.

    EXAMINED is in the detail on a miss (CLAUDE.md 5(a)): a check that reports "not found"
    without saying how much it looked at is indistinguishable from one that looked at
    nothing.

    A THIN WRAPPER OVER `locate_quote` since 2026-10-09 (tooling T1). `observe-term` must
    tell a scoped hit from an unscoped one to REFUSE the second, and parsing this
    function's prose for the word UNSCOPED would make a sentence load-bearing. The
    matching rule has one home, below; this keeps the (found, detail) shape every older
    caller reads, with the detail strings unchanged.
    """
    kind, detail = locate_quote(quote, ref_id=ref_id, session=session)
    return kind != "missing", detail


# Per-process memo of the persisted artefacts, keyed on the log root and the session
# filter. ADDED 2026-10-09 (tooling T1) BECAUSE A CHECK NEEDS IT: decoding and normalising
# every artefact for every quote made verifying the corpus's observations take minutes.
# The memo is invalidated by any manifest changing (mtime or size of every manifest.jsonl,
# plus the set of session directories), so an artefact persisted later in the same process
# is seen; artefact files themselves are written once under a content-derived name and
# never rewritten. Each entry decodes and normalises its file on FIRST USE, not when the
# index is built: a CLI verb is a fresh process, so an eager index paid for the whole log
# on every call, when a quote is nearly always in a file saved for its own source.
_ARTEFACT_INDEX = {}


class _Artefact:
    """One manifest line's saved file; `body()` reads, decodes and normalises it once."""
    __slots__ = ("dname", "artefact", "ref_id", "path", "content_type", "derived", "_done",
                 "_body", "_enc")

    def __init__(self, dname, artefact, ref_id, path, content_type, derived=False):
        self.dname, self.artefact, self.ref_id = dname, artefact, ref_id
        self.path, self.content_type, self.derived = path, content_type, derived
        self._done, self._body, self._enc = False, None, None

    def body(self):
        """(normalised body, encoding), or (None, why) when the bytes cannot be read."""
        if not self._done:
            try:
                raw = self.path.read_bytes()
            except OSError as exc:
                self._body, self._enc = None, "unreadable: %s" % type(exc).__name__
            else:
                text, self._enc = decode_artefact(raw, self.content_type)
                self._body = normalise_quote(text) if text is not None else None
            self._done = True
        return self._body, self._enc


def _artefact_index(session=None):
    """[_Artefact] for every manifest line that names an existing FILE, in manifest order."""
    root = LOG_ROOT
    dirs = [root / _session_stem(session)] if session else sorted(
        p for p in root.iterdir() if p.is_dir())
    sig = []
    for d in dirs:
        man = d / "manifest.jsonl"
        if man.exists():
            st = man.stat()
            sig.append((d.name, st.st_mtime_ns, st.st_size))
    key = (str(root.resolve()), session)
    hit = _ARTEFACT_INDEX.get(key)
    if hit is not None and hit[0] == sig:
        return hit[1]
    entries = []
    for d in dirs:
        if not d.is_dir():
            continue
        for rec in _manifest_records(d.name):
            art = d / rec.get("artefact", "")
            if art.is_file():
                entries.append(_Artefact(d.name, rec.get("artefact", ""), rec.get("ref_id"),
                                         art, rec.get("content_type"),
                                         bool(rec.get("derived"))))
    _ARTEFACT_INDEX[key] = (sig, entries)
    return entries


def locate_quote(quote, ref_id=None, session=None):
    """Where does `quote` occur? Returns (kind, detail), kind in scoped|unscoped|missing.

    `scoped`   -- in an artefact whose manifest line carries `ref_id`: the strong result.
    `unscoped` -- only in some other artefact (no structured ref_id, or another one): the
                  words are in the corpus, which does not prove they came from this source.
    `missing`  -- in no persisted, decodable artefact; the detail says how much was
                  examined and names any bytes that could not be decoded.
    See `quote_in_artefacts` above for why each distinction is kept.

    The files saved for `ref_id` are read FIRST and a hit there returns without opening
    any other file; only a scoped miss has to read the rest, to tell unscoped from missing.
    """
    needle = normalise_quote(quote)
    if not needle:
        return "missing", "the quote contains no letters or digits to match"
    root = LOG_ROOT
    if not root.exists():
        return "missing", "EXAMINED: 0 -- %s/ does not exist" % root

    entries = _artefact_index(session)
    if ref_id:
        for a in entries:
            if a.ref_id == ref_id:
                body, _enc = a.body()
                if body is not None and needle in body:
                    return "scoped", "found in %s/%s, retrieved for %s" % (
                        a.dname, a.artefact, ref_id)
    unscoped_hit = None
    examined = scoped_examined = 0
    undecodable = []
    for a in entries:
        examined += 1
        if ref_id and a.ref_id == ref_id:
            scoped_examined += 1
        body, enc = a.body()
        if body is None:
            # NEVER SILENTLY SKIPPED. A miss below reports EXAMINED, and an artefact
            # whose bytes could not be read is not examined -- saying "not found" over
            # it would be CLAUDE.md §5(a) at the input, which is the same error this
            # function's own docstring names one level up.
            undecodable.append("%s/%s (%s)" % (a.dname, a.artefact, enc))
            continue
        if unscoped_hit is None and needle in body:
            unscoped_hit = "%s/%s" % (a.dname, a.artefact)
    if unscoped_hit:
        return "unscoped", ("found in %s -- UNSCOPED: that artefact carries no structured "
                            "ref_id, or one that is not %s, so this proves the words are in "
                            "the corpus, not that they came from this source"
                            % (unscoped_hit, ref_id or "(none given)"))
    detail = ("EXAMINED: %d persisted artefact(s) under %s/*/%s"
              % (examined, root,
                 " (%d retrieved for %s)" % (scoped_examined, ref_id)
                 if ref_id else ""))
    if undecodable:
        # The miss is now qualified, because it has to be: these bytes were held and not
        # read, so "not found" is a statement about what could be searched, not about the
        # corpus. Naming them is what lets the next reader tell the two apart.
        detail += (" -- %d NOT SEARCHED, bytes undecodable: %s"
                   % (len(undecodable), "; ".join(undecodable[:5])))
    return "missing", detail


#: The ledger marker an observation's `notes` carries when its quote is exempt from the
#: saved-text check. The observation writers build it with `exempt_marker` and the readers
#: test `EXEMPT_MARK in notes`. (extraction_relations notes keep their own, unbracketed
#: `VERBATIM-EXEMPT: <reason>` form, which nothing here reads.)
EXEMPT_MARK = "[VERBATIM-EXEMPT:"


def exempt_marker(reason, tail=""):
    """`[VERBATIM-EXEMPT: <reason>]` (+ `tail`), the form `EXEMPT_MARK` is the head of."""
    return "%s %s]%s" % (EXEMPT_MARK, reason, tail)


def phrase_in_quote(phrase, quote):
    """Does `phrase` occur in `quote` under `normalise_quote`? The one phrase-in-sentence test."""
    return normalise_quote(phrase) in normalise_quote(quote)


def classify_observation(surface, quote, notes, ref_id):
    """(kind, detail, phrase_inside_quote) for one observed term, kind in
    scoped|unscoped|missing|exempt.

    One reading of an observation's quote for every caller -- `db.py add-alias` refuses
    on it, `observation_verbatim_audit.py` counts on it. A recorded exemption is read
    FIRST and not searched for; a blank quote is `missing`; otherwise `locate_quote`
    decides, scoped by `ref_id`.
    """
    inside = bool(quote) and phrase_in_quote(surface, quote)
    if EXEMPT_MARK in (notes or ""):
        return "exempt", "recorded exemption on the row", inside
    if not (quote or "").strip():
        return "missing", "no context_quote", inside
    kind, detail = locate_quote(quote, ref_id=ref_id)
    return kind, detail, inside


# ---------------------------------------------------------------------------
# Which saved files belong to a source, and how much of a document a text covers
# ---------------------------------------------------------------------------
# ADDED 2026-10-09 (tooling T1, catalogue-plan-v2 section 3.8). `db.py record-scan`
# refuses a reading of a file not saved for the source, and `full_text.py` must find the
# held PDF or HTML to derive a full text from. Both ask the same question of the same
# manifests, so it has one home here, beside the bytes, rather than one per caller.

#: The page marker every derived PDF text in this log carries, one per page, at the head
#: of the page's text. Batch 23 wrote it by hand (`[PDF page 27 of 79]`) and
#: `full_text.py` writes the same form, so coverage is countable from the file alone.
PAGE_MARKER = re.compile(r"^\[PDF page (\d+) of (\d+)\]\s*$", re.M)


def find_fetched_artefact(name, prefer_dir=None):
    """(session_dir, manifest record) for an artefact file name, or (None, None).

    Artefact names are content-derived (sha256 prefix), so a name found in another
    session's log is the same bytes. `prefer_dir` is tried first because a derivation
    usually sits beside its source.
    """
    roots = []
    if prefer_dir is not None:
        roots.append(prefer_dir)
    roots += [m.parent for m in sorted(LOG_ROOT.glob("*/manifest.jsonl"))
              if m.parent != prefer_dir]
    for d in roots:
        for rec in _manifest_records(d.name):
            if rec.get("artefact") == name and not rec.get("derived"):
                return d, rec
    return None, None


def artefacts_for_source(ref_id, url=None):
    """Every manifest line that holds bytes FOR this source, with how it was matched.

    Returns a list of dicts: session, artefact, path, exists, sha256, derived,
    derived_from, url, ref_id, content_type, derivation_kind, via. `via` is one of:

      ref_id        the manifest line carries this ref_id (the strong match);
      url           a fetched (non-derived) artefact at the source's own address --
                    every artefact retrieved before 2026-09-13 carries no ref_id;
      derived-from  the fetched artefact a held derivation was made from (the whole PDF
                    behind a partial `-text.txt` registered under the ref_id);
      derivation    a derived artefact made from a held one.

    One step each way, never transitively: a chain longer than that is a provenance
    question for a person, not a match this function should widen silently.
    """
    out = {}

    def add(d, rec, via):
        key = (d.name, rec.get("artefact"))
        if key in out or not rec.get("artefact"):
            return
        path = d / rec["artefact"]
        out[key] = {"session": d.name, "artefact": rec["artefact"], "path": path,
                    "exists": path.exists(), "sha256": rec.get("sha256"),
                    "derived": bool(rec.get("derived")),
                    "derived_from": rec.get("derived_from"), "url": rec.get("url"),
                    "ref_id": rec.get("ref_id"), "via": via,
                    "content_type": rec.get("content_type"),
                    "derivation_kind": rec.get("derivation_kind")}

    recs = [(m.parent, r) for m in sorted(LOG_ROOT.glob("*/manifest.jsonl"))
            for r in _manifest_records(m.parent.name)]
    for d, rec in recs:
        if ref_id and rec.get("ref_id") == ref_id:
            add(d, rec, "ref_id")
    if url:
        for d, rec in recs:
            if not rec.get("derived") and rec.get("url") == url:
                add(d, rec, "url")
    held = list(out.values())
    for h in held:
        if h["derived"] and h["derived_from"]:
            sd, srec = find_fetched_artefact(h["derived_from"], prefer_dir=LOG_ROOT / h["session"])
            if srec is not None:
                add(sd, srec, "derived-from")
    names = {h["artefact"] for h in held if not h["derived"]}
    for d, rec in recs:
        if rec.get("derived") and rec.get("derived_from") in names:
            add(d, rec, "derivation")
    return sorted(out.values(), key=lambda r: (r["session"], r["artefact"]))


def pdf_page_count(path):
    """The page count of a PDF on disk, or None when it cannot be read here.

    pymupdf is the `research` battery's declared reader (governance/check-registry.yaml);
    a container without it degrades to None rather than raising, and callers say so.
    """
    try:
        import pymupdf
    except Exception:                                    # noqa: BLE001
        return None
    try:
        with pymupdf.open(str(path)) as doc:
            return doc.page_count
    except Exception:                                    # noqa: BLE001
        return None


def pdf_text_pages(path):
    """(page texts, 1-based numbers of the pages with no text layer), or None without pymupdf.

    The one-page test is `normalise_quote(page.get_text())`, the test `full_text.pdf_text`
    reports its `empty` pages by. A PDF pymupdf cannot open yields ([], []): it holds no text
    this module can read. None means the READER is missing, which is not the same fact.
    """
    try:
        import pymupdf
    except Exception:                                    # noqa: BLE001
        return None
    texts, empty = [], []
    try:
        with pymupdf.open(str(path)) as doc:
            for i, page in enumerate(doc, start=1):
                t = page.get_text()
                if not normalise_quote(t):
                    empty.append(i)
                texts.append(t)
    except Exception:                                    # noqa: BLE001
        return [], []
    return texts, empty


def page_coverage(path):
    """(pages_read, pages_total) for a saved file, each None when it is not countable.

    A derived text carrying `[PDF page N of M]` markers: pages_read is the number of
    DISTINCT pages present, pages_total the largest M any marker states. A PDF: its page
    count as the total, and pages_read None -- what was read of a PDF is not knowable from
    the file, which is why `record-scan` refuses a `full` reading of one and asks for the
    text to be derived first. Anything else (a web page, an API record): (None, None).
    """
    path = Path(path)
    if path.suffix.lower() == ".pdf":
        return None, pdf_page_count(path)
    try:
        raw = path.read_bytes()
    except OSError:
        return None, None
    text, _enc = decode_artefact(raw)
    if text is None:
        return None, None
    pages, total = set(), 0
    for m in PAGE_MARKER.finditer(text):
        pages.add(int(m.group(1)))
        total = max(total, int(m.group(2)))
    if not pages:
        return None, None
    return len(pages), total


def identifying_locator(url):
    """(host, value): what identifies a fetched payload's URL to the search that found it.

    `value` is the URL's longest non-numeric query value, percent-decoded;
    a URL with no query string contributes its full percent-decoded path instead,
    never just its final segment -- DR-2026-09-26 section 2.2(b): "a final segment
    such as fullTextXML is too generic to identify anything."

    `host` drops a leading "www." -- a search logged by R8's verbatim rule quotes
    the query as typed, and a session typing a URL by hand drops "www." far more
    often than a server's own hostname does. Measured live: batch 19's own exec 91
    writes "ebi.ac.uk/europepmc" for a payload whose actual host is
    "www.ebi.ac.uk", so an exact-hostname match refused C3 and C6 -- two of the
    four Co-1 payloads the DR's own section 2.1 derivation links to that search.
    """
    parsed = urllib.parse.urlsplit(url or "")
    host = parsed.hostname or ""
    if host.startswith("www."):
        host = host[len("www."):]
    values = [urllib.parse.unquote_plus(v)
              for _, v in urllib.parse.parse_qsl(parsed.query, keep_blank_values=True)
              if not v.isdigit()]
    value = max(values, key=len) if values else urllib.parse.unquote(parsed.path)
    return host, value


def resolve_chain(rel_path, _max_depth=25):
    """Follow a persisted artefact's `derived_from` chain(s) to its fetched, 2xx root(s).

    `rel_path` is the DB's own pointer shape, `search_execution_artefacts.artefact`
    and `search_candidates.surfaced_in` (DR-2026-09-26 section 2.2b):
    "retrieval-log/<session stem>/<file>". Returns a LIST of (root_record,
    root_session, chain) tuples, where `chain` lists every (session, record)
    walked for that candidate, the named artefact first and the fetched root
    last. Raises ValueError, naming why, only when EVERY candidate fails.

    MORE THAN ONE RESULT is possible because the manifest is keyed on content, not
    on identity: the same content-addressed bytes fetched for two purposes within
    one session share one filename but log TWO manifest lines (measured live:
    batch 19's `d03a6fc8797e5f99.json` is both "T7 Templer ... ERIC full-text" and
    "C4 Co-1: ERIC, wheelchair users + ramp", a byte-identical empty result for
    both queries). A caller naming only session+filename cannot distinguish them,
    so this returns every reading and lets `check_artefact_link` accept whichever
    one satisfies the search it is being checked against -- the shape the
    migration's own many-to-many junction exists for. An EARLIER version returned
    only the first manifest line in file order, which made the second of any such
    pair permanently unlinkable regardless of which search actually returned it.

    PATH SAFETY on the RESOLVED path, not the string -- see dbcore.resolve_under's
    own docstring for the bypasses (`x/../y`, `x/./y`) a prefix or parts check alone
    admits, demonstrated live during this project's RC4 review.

    CROSS-SESSION LOOKUP reuses derive()'s own resolution: a `derived_from` name is
    searched in the artefact's own session first, then in every session's manifest,
    because derive() itself may resolve a source_artefact that way (a fetched PDF can
    live in the session that fetched it, not the one that transcribed it). Only the
    ENTRY file (rel_path itself) is checked for more than one manifest line; a
    `derived_from` target is assumed unambiguous, since a derivation names one
    specific source artefact rather than being looked up by filename alone.
    """
    dbcore = dbcore_module()
    boundary = dbcore.REPO_ROOT / "retrieval-log"
    resolved = dbcore.resolve_under(boundary, rel_path)
    if resolved is None or resolved.parent.parent != boundary:
        raise ValueError(
            f"{rel_path!r}: expected retrieval-log/<session>/<file> under {boundary}/.")
    session, filename = resolved.parent.name, resolved.name

    # ANCHORED ON `boundary` (dbcore.REPO_ROOT-based), NOT `_manifest_records`/LOG_ROOT.
    # LOG_ROOT is cwd-relative unless GUIDEBOOK_RETRIEVAL_LOG overrides it -- exactly
    # right for fetch()/derive()'s real writes, wrong here: the DB's own stored paths
    # ("retrieval-log/<session>/<file>", the fixed convention `search_execution_
    # artefacts.artefact` and `search_candidates.surfaced_in` use) are repo-root-
    # relative regardless of where a script runs from. page_image.py's own comment
    # already records this exact divergence biting once ("Measured from /tmp the two
    # disagreed").
    def _records(home_session):
        man = boundary / home_session / "manifest.jsonl"
        if not man.exists():
            return []
        return [json.loads(line) for line in man.read_text(encoding="utf-8").splitlines()
                if line.strip()]

    def _find_all(fname, home_session):
        """Every manifest line naming `fname`, home session first."""
        matches = [rec for rec in _records(home_session) if rec.get("artefact") == fname]
        if matches:
            return [(home_session, rec) for rec in matches]
        for m in sorted(boundary.glob("*/manifest.jsonl")):
            if m.parent.name == home_session:
                continue
            matches = [rec for rec in _records(m.parent.name) if rec.get("artefact") == fname]
            if matches:
                return [(m.parent.name, rec) for rec in matches]
        return []

    def _find_one(fname, home_session):
        found = _find_all(fname, home_session)
        return found[0] if found else (None, None)

    def _walk(entry_session, entry_rec):
        chain = [(entry_session, entry_rec)]
        seen = {(entry_session, entry_rec.get("artefact"))}
        found_session, rec = entry_session, entry_rec
        for _ in range(_max_depth):
            if not rec.get("derived"):
                break
            parent = rec.get("derived_from")
            if not parent:
                raise ValueError(
                    f"{rel_path!r}: {found_session}/{rec['artefact']} is derived but "
                    f"names no derived_from.")
            if (found_session, parent) in seen:
                raise ValueError(f"{rel_path!r}: derived_from cycle at "
                                 f"{found_session}/{parent}.")
            found_session, rec = _find_one(parent, found_session)
            if rec is None:
                raise ValueError(
                    f"{rel_path!r}: no manifest line names {parent!r} in any session.")
            seen.add((found_session, rec.get("artefact")))
            chain.append((found_session, rec))
        else:
            raise ValueError(f"{rel_path!r}: derived_from chain exceeds {_max_depth} links.")
        # THE SAME RULE _failed_retrievals() USES, not a fresh one: exit != 0, or a
        # STATED status outside 2xx, is a failure; a MISSING status (every manifest
        # line written before the field existed on 2026-09-13) is UNKNOWN, never
        # treated as failed -- silence is not evidence of failure any more than it
        # was evidence of success. An earlier version of this check required status
        # to be an int in [200, 300), which refused roughly half the real corpus
        # (every pre-2026-09-13 fetch) with "status None, not 2xx".
        exit_code, status = rec.get("exit", 0), rec.get("status")
        failed = exit_code != 0 or (status is not None and not (200 <= status < 300))
        if failed:
            raise ValueError(
                f"{rel_path!r}: chain root {found_session}/{rec['artefact']} is a "
                f"failed retrieval (exit {exit_code}, status {status!r}).")
        return rec, found_session, chain

    entries = _find_all(filename, session)
    if not entries:
        raise ValueError(f"{rel_path!r}: no manifest line names {session}/{filename}.")
    results, errors = [], []
    for entry_session, entry_rec in entries:
        try:
            results.append(_walk(entry_session, entry_rec))
        except ValueError as e:
            errors.append(str(e))
    if not results:
        raise ValueError("; ".join(errors))
    return results


def check_artefact_link(rel_path, *, mined_ref_id=None, query_text=None):
    """Verify `rel_path` as a legitimate linked payload of the search described.

    The ONE evaluation of DR-2026-09-26 section 2.2(b)'s refusal: `db.py`'s
    log-search/amend-search writers and `provenance_artefact_audit.py` both call
    this, so the write-time refusal and its re-derivation from bytes can never drift
    apart (rule 5, one level up from a table).

    Exactly one of `mined_ref_id` (a mining search) or `query_text` (any other
    search) is given. Returns a dict describing the accepted link; raises
    ValueError, naming why, on refusal.
    """
    if bool(mined_ref_id) == bool(query_text):
        raise ValueError(
            "check_artefact_link(): give exactly one of mined_ref_id, query_text.")
    # resolve_chain returns every candidate reading of `rel_path` (more than one when
    # the same content-addressed bytes were logged for two purposes in one session,
    # e.g. T7/C4 in the module docstring's example). Succeed on the FIRST candidate
    # that satisfies the search being checked against; report every candidate's
    # refusal only if none does.
    candidates = resolve_chain(rel_path)
    errors = []
    for root_rec, root_session, chain in candidates:
        leaf_session, leaf_rec = chain[0]
        try:
            if mined_ref_id:
                candidate_ref = leaf_rec.get("ref_id") or root_rec.get("ref_id")
                if not candidate_ref:
                    raise ValueError(
                        f"{rel_path!r}: carries no structured ref_id (a payload "
                        f"fetched before 2026-09-13) and cannot be linked to a "
                        f"mining search.")
                if candidate_ref != mined_ref_id:
                    raise ValueError(
                        f"{rel_path!r}: ref_id {candidate_ref!r} does not match "
                        f"mined_ref_id {mined_ref_id!r}.")
                return {"root": f"{root_session}/{root_rec['artefact']}",
                        "matched_ref_id": candidate_ref}
            host, value = identifying_locator(root_rec.get("url"))
            # query_text is prose that often embeds the verbatim, still percent-encoded
            # URL (log-search's own `--query-text` on batch 19: "...%22Templer%22...").
            # Decoding it before normalising is what lets a decoded `value` match a
            # query_text that quotes the URL as fetched -- normalise_quote alone would
            # keep the literal "22" from each %22 as digit noise splitting the words
            # it is supposed to match contiguously.
            q = normalise_quote(urllib.parse.unquote_plus(query_text or ""))
            if not (host and normalise_quote(host) in q and normalise_quote(value) in q):
                raise ValueError(
                    f"{rel_path!r}: query_text does not contain the payload URL's "
                    f"host ({host!r}) and identifying value ({value!r}).")
            return {"root": f"{root_session}/{root_rec['artefact']}",
                    "host": host, "value": value}
        except ValueError as e:
            errors.append(str(e))
    raise ValueError(errors[0] if len(errors) == 1 else "; ".join(errors))


def read_artefact_bytes(rel_path):
    """The raw, persisted bytes at `rel_path` (the DB's own pointer shape).

    Path-traversal-safe: containment is checked on the RESOLVED path, not the
    string (dbcore.resolve_under).
    """
    dbcore = dbcore_module()
    resolved = dbcore.resolve_under(dbcore.REPO_ROOT / "retrieval-log", rel_path)
    if resolved is None:
        raise ValueError(f"{rel_path!r} is not under retrieval-log/.")
    if not resolved.is_file():
        raise ValueError(f"{rel_path!r}: no such file.")
    return resolved.read_bytes()


def dbcore_module():
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    import dbcore                                                      # noqa: E402
    return dbcore


def _require_all_in(identifiers, text, surfaced_in):
    """Raise ValueError naming the first of `identifiers` absent from `text`."""
    needle_text = normalise_quote(text)
    for ident in identifiers:
        if normalise_quote(ident) not in needle_text:
            raise ValueError(f"identifier {ident!r} does not occur in {surfaced_in!r}.")


def check_surfaced_in(exec_id, surfaced_in, surfaced_quote, locator, conn=None):
    """Verify a staged candidate's `surfaced_in`/`surfaced_quote` against persisted bytes.

    The ONE evaluation of DR-2026-09-26 section 2.2(d)'s refusal: db.py's
    add-candidate/reattribute-candidate writers and provenance_artefact_audit.py's
    re-derivation both call this (rule 5). Returns "PAYLOAD" or "TRANSCRIPT-ONLY" on
    success; raises ValueError, naming why, otherwise.

    `conn`, if given, is used read-only for the search_execution_artefacts check --
    for a caller already iterating many rows over its own open connection
    (provenance_artefact_audit.py), so it is not paying for a fresh connection per
    row. Left unset, this opens and closes its OWN connection, on purpose: a WRITER
    (db.py) must never verify a claim against the very transaction that is about to
    make it (dbcore.py's own docstring: "a writer that verifies itself verifies
    nothing"), the same reason `verify_authors` and `backfill` above open their own
    connections instead of sharing a caller's.
    """
    dbcore = dbcore_module()
    surfaced_in = (surfaced_in or "").strip()
    if not surfaced_in:
        raise ValueError("surfaced_in is required (RC1, DR-2026-09-26 2.2d).")
    # BOTH are verified when both are given, not just whichever "wins" the fallback.
    # A first version checked only `doi or quote`, so a candidate with a DOI in its
    # locator could carry an ARBITRARY, unverified surfaced_quote -- populated,
    # never true, the exact shape CLAUDE.md 6(c) names as the worst failure here.
    # DR-2026-09-26 2.2(c) still calls surfaced_quote required "only when the
    # candidate carries no DOI"; that governs whether it must be SUPPLIED, not
    # whether a supplied one goes unchecked.
    doi = dbcore.single_doi_in(locator)
    quote = (surfaced_quote or "").strip()
    identifiers = [i for i in (doi, quote) if i]
    if not identifiers:
        raise ValueError("locator carries no single DOI, so surfaced_quote is required: pass "
                         "--surfaced-quote with a verbatim string from --surfaced-in.")
    # CONTAINMENT ON THE RESOLVED PATH, never a string prefix test -- a bare
    # `surfaced_in.startswith("transcripts/")` accepts `transcripts/../governance/x`,
    # exactly the bypass RC4's own adversarial review demonstrated against a prefix
    # check (dbcore.resolve_under's docstring) and this function's own first version
    # reintroduced. resolve_under returns None for anything that does not genuinely
    # resolve under transcripts/, so a traversal attempt falls through to the payload
    # branch below and is refused there instead of silently accepted here.
    transcript_path = dbcore.resolve_under(dbcore.REPO_ROOT / "transcripts", surfaced_in)
    if transcript_path is not None:
        if not dbcore.is_tracked(surfaced_in):
            raise ValueError(
                f"{surfaced_in!r} is not a tracked file. An untracked transcript is "
                f"not yet an artefact (CLAUDE.md rule 6).")
        text = transcript_path.read_text(encoding="utf-8", errors="replace")
        _require_all_in(identifiers, text, surfaced_in)
        return "TRANSCRIPT-ONLY"
    if exec_id is None:
        raise ValueError(
            f"surfaced_in {surfaced_in!r} does not resolve under transcripts/, so it "
            f"must be a linked payload -- but this candidate carries no exec_id to "
            f"check it against.")
    owns_conn = conn is None
    if owns_conn:
        conn = sqlite3.connect(f"file:{DB_PATH}?mode=ro", uri=True)
    try:
        linked = conn.execute(
            "SELECT 1 FROM search_execution_artefacts WHERE exec_id=? AND artefact=?",
            [exec_id, surfaced_in]).fetchone()
    finally:
        if owns_conn:
            conn.close()
    if not linked:
        raise ValueError(
            f"(exec {exec_id}, {surfaced_in!r}) is not a row of "
            f"search_execution_artefacts. Link it first (log-search --result-artefact "
            f"or amend-search --add-result-artefact).")
    raw = read_artefact_bytes(surfaced_in)
    text, enc = decode_artefact(raw)
    if text is None:
        raise ValueError(f"{surfaced_in!r} could not be decoded ({enc}).")
    _require_all_in(identifiers, text, surfaced_in)
    return "PAYLOAD"


def _index_by_doi(payloads):
    """Every logged payload that identifies a DOI, whatever service produced it.

    Until 2026-09-02 this read `message.DOI` alone — the shape Crossref returns for
    a single work. Unpaywall files the DOI at top level and its authors under
    `z_authors`; a Crossref SEARCH files works under `message.items`. Three of this
    batch's eight sources were logged only in those shapes, and the verifier
    reported them as "NO LOGGED RETRIEVAL … not verifiable offline" — a shrug
    printed over evidence that was sitting on disk. An indexer that sees one
    vendor's envelope and calls the rest unlogged is CLAUDE.md 2(a) at the input.

    Richer envelopes win: a Crossref work carries volume/issue/page that Unpaywall
    does not, so it must not be displaced by a thinner record of the same DOI.
    """
    ranked = {}
    def offer(doi, msg, rank):
        if not doi:
            return
        doi = str(doi).strip().lower()
        if doi and rank >= ranked.get(doi, (-1, None))[0]:
            ranked[doi] = (rank, msg)

    for _url, m in payloads.items():
        if not isinstance(m, dict):
            continue
        msg = m.get("message")
        if isinstance(msg, dict) and msg.get("DOI"):
            offer(msg["DOI"], msg, 3)                       # Crossref, single work
        elif isinstance(msg, dict) and isinstance(msg.get("items"), list):
            for it in msg["items"]:                         # Crossref, search result
                if isinstance(it, dict) and it.get("DOI"):
                    offer(it["DOI"], it, 2)
        elif m.get("doi") and ("z_authors" in m or "title" in m):
            offer(m["doi"], _from_unpaywall(m), 1)          # Unpaywall
    return {d: msg for d, (_r, msg) in ranked.items()}


def _from_unpaywall(m):
    """Re-shape an Unpaywall record into the Crossref keys this module compares.

    Only the fields Unpaywall states are carried across. It has no volume, issue or
    page, and inventing empties for them here would turn silence into a claim.
    """
    out = {"DOI": m.get("doi"), "title": [m.get("title")] if m.get("title") else [],
           "author": [a for a in (m.get("z_authors") or []) if isinstance(a, dict)]}
    if m.get("year"):
        out["issued"] = {"date-parts": [[int(m["year"])]]}
    return out


def _author_conflict(real, stored):
    """Do the payload's authors and the DB's disagree about WHO they are?

    Family names must line up in order. Given names are then checked for
    substitution — the check this module did not have on 2026-09-02, when
    REF-00976 stored HASEGAWA Toshiyuki over a payload that said HASEGAWA Naoji
    and printed CLEAN, because five surnames matched and nothing looked further.
    """
    real = [_split_whole_name(r, st) for r, st in zip(real, stored)] + list(real[len(stored):])
    if [_norm(f) for f, _ in real] != [_norm(f) for f, _ in stored]:
        return True
    return any(_given_conflict(gr, gs) for (_, gr), (_, gs) in zip(real, stored))


def _payload_byline(msg):
    """(byline, repeated): the payload's authors as (family, given) pairs, and the name it repeats, or None.

    A repeat is a malformed deposit (see repeated_author_name), reported under its own word. It is not a licence to
    stop comparing: the human authors (Crossref files a person under `family`/`given` and an affiliation under `name`
    alone) are still a byline, de-duplicated in order, so a correct stored byline does not cross over the repeat."""
    authors = msg.get("author", [])
    repeated = repeated_author_name(authors)
    if not repeated:
        return [((a.get("family") or a.get("name") or ""), (a.get("given") or "")) for a in authors], None
    seen, real = set(), []
    for a in authors:
        key = _norm(a.get("family")) + "|" + _norm(a.get("given"))
        if a.get("family") and key not in seen:
            seen.add(key)
            real.append((a["family"], (a.get("given") or "")))
    return real, repeated


def _stored_byline(cx, ref_id):
    return [tuple(r) for r in cx.execute(
        "SELECT last_name, COALESCE(first_name,'') FROM evidence_source_authors "
        "WHERE ref_id=? AND role='author' ORDER BY position", (ref_id,))]   # a contributor is not on a byline


def _split_whole_name(pair, stored):
    """A deposit that files a whole name under `family` with no `given` (REF-01033's Crossref record: 'Hashizume
    Tsutomu') is read as family and given, in whichever order puts the stored family name first; else unchanged. Every
    word is still compared, so a substituted or omitted author still crosses."""
    family, given = pair
    words = (family or "").split()
    if given or len(words) < 2:
        return pair
    for i in (0, len(words) - 1):
        if _norm(words[i]) == _norm(stored[0]):
            return words[i], " ".join(w for j, w in enumerate(words) if j != i)
    return pair


def _disp(family, given):
    return ", ".join(x for x in (family, given) if x) or "?"


def repeated_author_name(authors):
    """The first name a payload's author array lists twice, or None.

    A byline never repeats an author, so a repeat means the deposit filed something else
    (affiliations, as REF-01034's Crossref record does; derive it from the `author` array
    of its logged payload) as authors. One
    home for the test: db.py correct-source refuses to write from such a payload, and
    verify_authors reports the source as MALFORMED-PAYLOAD rather than as a cross.
    """
    seen = set()
    for a in authors or ():
        key = _norm((a.get("family") or a.get("name") or "")) + "|" + _norm(a.get("given") or "")
        if key.strip("|") and key in seen:
            return (a.get("family") or a.get("name") or "").strip()
        seen.add(key)
    return None


#: The manifest `derivation_kind` `scripts/research/page_image.py` records for a page picture
#: (its `retrieval_log.record_file(..., kind="page-render")`); one value, read here by name.
PAGE_RENDER_KIND = "page-render"

#: Appended to a held PDF by `decodable_body_artefacts` when pymupdf cannot be imported: the
#: text layer was not examined, so the caller refuses naming the dependency, never passes.
UNEXAMINABLE_PDF = " (unexaminable: pymupdf missing)"


def _source_url(ref_id):
    """The source's own address in evidence_sources, or None: a held PDF is often matched by it."""
    try:
        cx = sqlite3.connect(f"file:{DB_PATH}?mode=ro", uri=True)
        try:
            row = cx.execute("SELECT url FROM evidence_sources WHERE ref_id=?", (ref_id,)).fetchone()
        finally:
            cx.close()
    except sqlite3.Error:
        return None
    return row[0] if row else None


def decodable_body_artefacts(ref_id):
    """'session/artefact' for each held artefact of `ref_id` that carries a decodable BODY.

    A body is: a fetched `text/*` page; a derived text (the manifest's `derived` flag, no
    declared content type) whose text, PAGE_MARKER lines removed, is not empty -- a scan-only
    PDF's derivation is markers alone and is not a body; or a held `.pdf` on which at least
    one page yields text under `pdf_text_pages`, the test `full_text.py` reports "no text
    layer" by. Without pymupdf a `.pdf` is returned with UNEXAMINABLE_PDF appended. A metadata
    record (JSON, XML), an image and bytes that do not decode are not bodies. "Held" is
    `artefacts_for_source`: the manifest's ref_id, else the source's own address.

    Read by db.py's `--verbatim-exempt` refusal. The exemption is for a quote read off a
    persisted page image (`page_render_artefacts`) or from a source holding nothing decodable;
    nothing here curates a list of files or sources.
    """
    out = []
    for h in artefacts_for_source(ref_id, _source_url(ref_id)):
        if not h["exists"]:
            continue
        ct = (h["content_type"] or "").lower()
        name = "%s/%s" % (h["session"], h["artefact"])
        if not h["derived"] and h["artefact"].lower().endswith(".pdf"):
            pages = pdf_text_pages(h["path"])
            if pages is None:
                out.append(name + UNEXAMINABLE_PDF)
            elif len(pages[0]) > len(pages[1]):
                out.append(name)
            continue
        if not (ct.startswith("text/") or (h["derived"] and not ct)):
            continue
        text, _enc = decode_artefact(h["path"].read_bytes(), h["content_type"])
        if text is not None and h["derived"]:
            text = PAGE_MARKER.sub("", text)
        if text is not None and normalise_quote(text):
            out.append(name)
    return out


def page_render_artefacts(ref_id):
    """'session/artefact' for each held derived artefact of `ref_id` whose manifest
    `derivation_kind` is PAGE_RENDER_KIND: the persisted page pictures R10 requires before a
    transcription is trusted over a damaged text layer. Held as `decodable_body_artefacts`."""
    return ["%s/%s" % (h["session"], h["artefact"])
            for h in artefacts_for_source(ref_id, _source_url(ref_id))
            if h["exists"] and h["derived"] and h["derivation_kind"] == PAGE_RENDER_KIND]


def _biblio_divergences(msg, row):
    """Return (mismatches, gaps) for one source against its payload.

    The distinction is the whole point, and it is the distinction the 2026-08-19
    batch collapsed:

      MISMATCH  the DB asserts a value the payload contradicts. That is a FALSE
                bibliographic field — the same defect class as a fabricated author,
                one field over. REF-00968 carried `pages = '2645738'` while its
                payload filed 2645738 as `article-number` with `page` null: a true
                value in the wrong column, which reads downstream as a page range.
      GAP       the DB is NULL where the payload has a value. Incompleteness, not
                falsehood — reported, never failed. But a row stamped
                metadata_quality='COMPLETE' with gaps is asserting something untrue
                ABOUT ITSELF, so the count is printed where a reader will see it.

    Added 2026-08-22. Until then this module compared authors only, which is why it
    printed CLEAN over five rows whose volume, issue, pages_*, article_number and
    issn were all NULL while the payloads on disk supplied every one of them. A
    checker that examines one field class and reports on the record as a whole is
    the vacuity CLAUDE.md 2(a) names, at field granularity.
    """
    mismatches, gaps = [], []
    artno = str(msg.get("article-number") or "").strip()
    for col, get in _BIBLIO_FIELDS:
        want = get(msg)
        have = row[col] if col in row.keys() else None
        if want in (None, ""):
            # The payload asserts nothing for this field. Usually nothing to say —
            # EXCEPT the mis-file signature: the DB holds a value here that the
            # payload files under a DIFFERENT key. Caught by equality with
            # article-number, which is provable rather than inferred, so this
            # cannot fire on a row whose editor simply had a better source than
            # Crossref. This is the REF-00968 case and the reason this branch
            # exists: `pages = '2645738'` with `page` null and
            # `article-number = '2645738'` is a true value in a false column, and
            # every gate in the repository passed it.
            if col == "pages" and have not in (None, "") and str(have).strip() == artno and artno:
                mismatches.append((col, have,
                                   f"<null>  — the payload files {artno!r} as article-number, "
                                   f"not as a page range; this is a MIS-FILE, move it"))
            continue
        if have in (None, ""):
            gaps.append((col, want))
        elif str(have).strip() != str(want).strip():
            mismatches.append((col, have, want))

    want_title = next((t for t in (msg.get("title") or []) if t), None)
    if want_title:
        haves = [row[c] for c in _TITLE_COLS if c in row.keys() and row[c]]
        if not haves:
            gaps.append(("pub_title", want_title))
        elif not any(_norm_title(h) == _norm_title(want_title) for h in haves):
            mismatches.append(("pub_title", haves[0], want_title))
    return mismatches, gaps


def _locator_evidence(row, manifest):
    """For a source with no DOI: which logged artefact, if any, stands behind it.

    Returns (label, locator, [(artefact, url), ...]). A hit proves a retrieval was
    made for that locator; it does NOT prove the authors are right, and this
    function never claims it does. Matching is on the manifest URL containing the
    locator, which is provable from the bytes rather than inferred.
    """
    for col in _ALT_LOCATORS:
        val = row[col] if col in row.keys() else None
        val = (str(val).strip() if val is not None else "")
        if not val:
            continue
        hits = [(r["artefact"], r.get("url", "")) for r in manifest
                if val in (r.get("url") or "")]
        return col, val, hits
    return None, None, []


# ---------------------------------------------------------------------------
# Presence mode: record against artefact, for a session with no JSON payload
# ---------------------------------------------------------------------------
#
# WHAT IT IS AND IS NOT (I6, 2026-10-01). A session whose payloads are publication pages
# and PDFs has no Crossref record to diff against, and verify_authors used to stop at
# INDETERMINATE there, so a person-author typed from memory onto a Co-1, DPO or standards
# source -- exactly the material that never arrives as JSON -- passed every gate (CLAUDE.md
# §5(c)). Presence mode asks the one question those bytes CAN answer: does each stored
# surname, and the title, occur in the text that was actually retrieved for this source?
#
#   * It is a record-versus-artefact check, not a tautology: the record is the DB row,
#     the artefact is the persisted bytes, and an invented surname is absent from them.
#   * It CANNOT see an omitted author -- a person deleted from the row leaves every
#     remaining name present. That is the 2026-08-19 Co-1 failure's other half, and only
#     a diff against an authoritative author list catches it. The verdict says so on
#     every run, and it is never the JSON path's CLEAN.
#   * A name present in the bytes may be present as someone else (a cited author, a
#     reviewer). Presence is necessary for truth, not sufficient.

# Where a title's first segment ends. A typed title often carries a subtitle the page
# sets differently (a line break, a different dash), so only the head is asserted. " -- "
# is the ASCII spelling of the dash in typed titles, and " (" opens the English gloss this
# project adds after a native title -- both measured on batch 22's rows, where without
# them a Finnish decree's genuine title read as absent. "（" opens a Japanese law's number
# after its title (REF-00990), which e-Gov's law data holds in a separate element.
_TITLE_SEPARATORS = (" — ", " – ", " -- ", ": ", " - ", " (", "（")


def _title_head(title):
    """`title` up to its first separator, or the whole title if it has none.

    A head of one word ('FAQ' of 'FAQ: Environmental and Home Modifications') is not
    evidence of anything -- it occurs on most pages -- so the whole title is asserted
    instead.
    """
    t = (title or "").strip()
    cuts = [i for i in (t.find(s) for s in _TITLE_SEPARATORS) if i > 0]
    head = t[:min(cuts)] if cuts else t
    return head if len(_fold_tokens(head)) > 1 else t


def _fold_tokens(text):
    """The words of `text`, each folded by normalise_quote, in order.

    normalise_quote alone deletes the spaces, so a short surname matches inside any
    longer word: 'Li' is in 'reliable', 'Ward' in 'towards'. A presence check that a
    two-letter fabrication passes is the §5(a) failure in miniature. Words are split
    after NFKC, so a composed 'é' stays inside its word and is then folded to 'e'.
    """
    s = unicodedata.normalize("NFKC", _TAG.sub(" ", text or ""))
    return [w for w in (normalise_quote(x) for x in re.findall(r"\w+", s)) if w]


def _presence_haystack(text):
    """One decoded artefact, folded the two ways presence is tested on.

    HTML entities are unescaped first: a page that writes 'P&eacute;rez' names Pérez.
    """
    text = html.unescape(text)
    return {"flat": normalise_quote(text),
            "words": " " + " ".join(_fold_tokens(text)) + " "}


def _name_in(name, hay):
    """Is the person name `name` in this artefact? None when there is nothing to seek.

    A name that folds to ASCII is matched as WHOLE WORDS, in order ('O'Brien' is the
    words 'o brien'). A name in a script written without spaces (Japanese, Chinese,
    Korean), or keeping a letter NFKD does not fold (ø, ł), is matched as a substring of
    the folded text, because there are no word boundaries to require. That is weaker,
    and it is never stricter than the bytes allow.
    """
    flat = normalise_quote(name)
    if not flat:
        return None
    if flat.isascii():
        return (" " + " ".join(_fold_tokens(name)) + " ") in hay["words"]
    return flat in hay["flat"]


def _host(url):
    """The host of `url`, lower case and without a leading 'www.'; '' for none."""
    h = (urllib.parse.urlsplit(url or "").hostname or "").lower()
    return h[4:] if h.startswith("www.") else h


def _presence_artefacts(row, manifest):
    """The manifest lines that stand behind one source, and their text renderings.

    A fetched line belongs to the source when its url is the row's url (or a Wayback copy of it), when its url carries
    the row's DOI, or when it is tagged with the row's ref_id AND was fetched from the row's url's host (a row recording
    neither url nor DOI has nothing to agree with, and its tag stands alone). Otherwise a ref_id tag is not enough: a line tagged by mistake, or a fixture's line tagged with a live id, would hand the source
    another work's bytes, and with them its VERIFIED check and its Co-1 credit (PR-1 adversarial finding 9: REF-01051,
    a paper on autism and acoustics, was read against a Portuguese book chapter). A DERIVED line belongs when it is a text extraction of one of those
    (derivation_kind 'text-extraction', 'page-text-extraction'): that is how a PDF's text
    is reached, since PDF bytes are not read here. Other derivations are left out on
    purpose, including when they are tagged with the ref_id themselves -- a 'pdf-bibliography'
    is the source's reference LIST, other works' authors, and would let an invented name match
    a cited one; a 'page-render' is an image.
    """
    ref, url = row["ref_id"], (row["url"] or "").strip()
    doi = ((row["doi"] if "doi" in row.keys() else None) or "").strip().lower()
    text_kind = lambda m: str(m.get("derivation_kind") or "").endswith("text-extraction")  # noqa: E731

    fetched_url = {m["artefact"]: m.get("url") or "" for m in manifest if m.get("artefact") and not m.get("derived")}

    def fetched_for(m):
        # a tagged text extraction is judged by the url its parent was fetched from
        got = fetched_url.get(m.get("derived_from"), "") if m.get("derived") else (m.get("url") or "")
        return bool((url and (got == url or (got.startswith("https://web.archive.org/") and got.endswith(url))))
                    or (doi and doi in got.lower())
                    or ((m.get("ref_id") or "").strip() == ref and (_host(got) == _host(url) if url else not doi)))
    own = [m for m in manifest if m.get("artefact") and (not m.get("derived") or text_kind(m)) and fetched_for(m)]
    names = list(dict.fromkeys(m["artefact"] for m in own))
    children = [m for m in manifest if m.get("derived") and m.get("artefact")
                and m.get("derived_from") in names and text_kind(m)]
    lines = {}
    for m in own + children:
        # One line per artefact; where the same bytes carry two lines, a usable
        # retrieval's line wins over a failed one's.
        held = lines.get(m["artefact"])
        if held is None or (_failure_reason(held) and not _failure_reason(m)):
            lines[m["artefact"]] = m
    return list(lines.values())


def _row_haystacks(row, manifest, session=None):
    """(lines, haystacks, unread) for one source: its manifest lines (`_presence_artefacts`), the decoded text of
    each readable one, and why each other one was not read. A line's bytes are under its own `_session` when it
    carries one (the corpus-wide pass), else under `session`."""
    lines = _presence_artefacts(row, manifest)
    hays, unread = [], []
    for m in lines:
        p = LOG_ROOT / (m.get("_session") or session) / m["artefact"]
        failed = _failure_reason(m)
        if failed:
            # A 403 challenge page is evidence of an attempt, not the source's text
            # ("Just a moment..." would make every title read as absent).
            unread.append(f"{m['artefact']} (failed retrieval: {failed})")
            continue
        if not p.exists():
            unread.append(f"{m['artefact']} (missing from disk)")
            continue
        raw = p.read_bytes()
        if raw.lstrip()[:5] == b"%PDF-":
            # PDF syntax can be ASCII and so "decode"; its text is still compressed
            # streams. Only a text extraction child reads what the page says.
            unread.append(f"{m['artefact']} (PDF bytes; no text extraction logged)")
            continue
        text, why = decode_artefact(raw, m.get("content_type"))
        if text is None:
            unread.append(f"{m['artefact']} ({why})")
            continue
        if text.lstrip()[:1] in ("{", "["):
            # A JSON payload escapes non-ASCII ('Rosas-P\\u00e9rez'); read the names as written.
            try:
                text = json.dumps(json.loads(text), ensure_ascii=False)
            except ValueError:
                pass
        hays.append((m["artefact"], _presence_haystack(text)))
    return lines, hays, unread


def _presence_missing(row, people, hays):
    """What of one source's stored person surnames and title occurs in none of `hays`: a list (empty when all are
    present), or None when the row has no person author and no title to look for."""
    persons = [a for a in people if not a["is_corporate"] and normalise_quote(a["last_name"])]
    titles = list(dict.fromkeys(
        _title_head(row[c]) for c in _TITLE_COLS
        if c in row.keys() and normalise_quote(_title_head(row[c] or ""))))
    if not persons and not titles:
        return None
    missing = [f"{a['role'] or 'author'} {a['position']} last_name {a['last_name']!r}"
               for a in persons if not any(_name_in(a["last_name"], h) for _, h in hays)]
    if titles and not any(normalise_quote(t) in h["flat"] for t in titles for _, h in hays):
        absent = list(dict.fromkeys(w for t in titles for w in _fold_tokens(t)
                                    if not any(f" {w} " in h["words"] for _, h in hays)))
        missing.append("title " + " / ".join(repr(t) for t in titles) + (
            f" (words not in the bytes: {', '.join(absent)})" if absent
            else " (every word is in the bytes, but not in this order)"))
    return missing


def corporate_names(person):
    """The names an organisation row is sought by: its corporate_name, that name without a parenthetical gloss (the text
    before '（' or ' ('; 'DPI日本会議（DPI-Japan, ...）' is credited as 'DPI日本会議'), and its corporate_name_en."""
    full = (person["corporate_name"] or "").strip()
    head = re.split(r"（| \(", full, maxsplit=1)[0].strip()
    en = ((person["corporate_name_en"] if "corporate_name_en" in person.keys() else None) or "").strip()
    return [n for n in dict.fromkeys((full, head, en)) if normalise_quote(n)]


def _credited_in(person, hays):
    """Does one evidence_source_authors row (author or contributor) occur in any of `hays`? A person by surname, as
    whole words (`_name_in`); an organisation by any of `corporate_names`, folded. Pure."""
    if person["is_corporate"]:
        return any(normalise_quote(n) in h["flat"] for n in corporate_names(person) for _, h in hays)
    return any(_name_in(person["last_name"] or "", h) for _, h in hays)


def bytes_check(row, people, records=None):
    """What a writer needs to hold one source's record against the bytes logged for it in any session: (missing,
    credited, unread). `missing` is `_presence_missing` (the core the corpus pass, author_fidelity, also runs): the
    stored surnames and title absent from the bytes, None when no readable text is logged or there is nothing to seek.
    `credited` is the `people` rows found in the bytes; `unread` says why each other logged line was not read.
    db.py add-source, amend-source (a move to Co-1) and correct-source --contributor are the callers."""
    _lines, hays, unread = _row_haystacks(row, all_manifest_records() if records is None else records)
    return (_presence_missing(row, people, hays) if hays else None,
            [a for a in people if _credited_in(a, hays)], unread)


def _verify_presence(session, unparsed):
    """PRESENCE MODE for a session whose logged payloads include no JSON. See above.

    IN SCOPE: every evidence_sources row this session created, plus every row its
    manifest tags by ref_id or url. Each in-scope row with no decodable artefact is
    listed UNEXAMINABLE with the reason; EXAMINED counts only rows that had one.

    ASSERTED, and failed when absent from every one of the row's artefacts: each stored
    PERSON's last_name (is_corporate=0), and the title's first segment -- from any of
    _TITLE_COLS, checked as a set as the JSON path does, because a non-English source
    stores its native title in pub_title or original_title.
    REPORTED, never failed: a corporate_name that is absent. A corporate author is often
    a gloss this project adds ('Republic of Korea' on a Korean statute), which is a
    convention and not a fabrication.

    Exit 1 when any asserted field is absent or nothing was examined; else 0.
    """
    manifest = _manifest_records(session)
    tagged = {(m.get("ref_id") or "").strip() for m in manifest} - {""}
    urls = {m.get("url") for m in manifest if m.get("url")}
    cx = sqlite3.connect(f"file:{DB_PATH}?mode=ro", uri=True)
    cx.row_factory = sqlite3.Row
    try:
        rows = [r for r in cx.execute("SELECT * FROM evidence_sources ORDER BY ref_id")
                if r["created_by_session"] == session or r["ref_id"] in tagged
                or ((r["url"] or "").strip() and r["url"] in urls)]
        people = {r["ref_id"]: cx.execute(
            "SELECT position, is_corporate, last_name, corporate_name, role "
            "FROM evidence_source_authors WHERE ref_id=? ORDER BY position",
            (r["ref_id"],)).fetchall() for r in rows}
    finally:
        cx.close()

    print("=" * 74)
    print(f"retrieval_log --verify-authors  session={session}  -- PRESENCE MODE")
    print("=" * 74)
    print(f"  None of the {len(manifest)} logged payload(s) is JSON, so no source here can be")
    print("  diffed against a Crossref record. Instead, each in-scope source's stored person")
    print("  surnames and title are looked for in the decoded bytes of the artefacts tagged")
    print("  with its ref_id or url, and in their text extractions.")
    print(f"  In scope: {len(rows)} source(s) -- created by this session, or tagged in its "
          f"manifest.")

    examined, present, unexaminable, absent, corporate_absent = 0, 0, [], [], []
    for row in rows:
        ref = row["ref_id"]
        lines, hays, unread = _row_haystacks(row, manifest, session)
        missing = _presence_missing(row, people[ref], hays)
        if not hays:
            unexaminable.append((ref, "no manifest line is tagged with this ref_id or url"
                                 if not lines else "no readable artefact: " + "; ".join(unread)))
            continue
        if missing is None:
            unexaminable.append((ref, "no person author and no title to look for"))
            continue
        examined += 1
        for a in people[ref]:
            if a["is_corporate"] and normalise_quote(a["corporate_name"]) and not any(
                    normalise_quote(a["corporate_name"]) in h["flat"] for _, h in hays):
                corporate_absent.append((ref, a["corporate_name"]))
        if missing:
            absent.append((ref, missing, [n for n, _ in hays], unread))
        else:
            present += 1

    if unexaminable:
        print(f"\n  UNEXAMINABLE -- {len(unexaminable)} in-scope source(s) with nothing to read. "
              f"REPORTED, never")
        print("  skipped: the result below does not speak for them.")
        for ref, why in unexaminable:
            print(f"      {ref}  {why}")
    for ref, missing, read, unread in absent:
        print(f"  ✗ {ref}  NOT FOUND in {', '.join(read)}:")
        for what in missing:
            print(f"          {what}")
        if unread:
            print(f"          (also tagged, not read: {'; '.join(unread)})")
    if corporate_absent:
        print(f"\n  REPORTED, not failed -- {len(corporate_absent)} corporate author(s) absent "
              f"from the bytes (often a")
        print("  gloss the project adds; check it is not a substitution):")
        for ref, name in corporate_absent:
            print(f"      {ref}  {name!r}")

    print(f"\n  EXAMINED: {examined}")
    print(f"  PRESENT-IN-BYTES: {present} of {examined} source(s); not Crossref-diffed; "
          f"cannot detect an omitted author")
    if examined == 0:
        print("\n  INDETERMINATE -- no in-scope source has a decodable artefact. Not a pass.")
        return 1
    if absent:
        print(f"\n  {len(absent)} source(s) carry a person or a title that occurs in none of "
              f"the bytes")
        print("  retrieved for them. Read each against its artefact before treating it as a")
        print("  fabrication: a composed title, a name broken across a line, or a romanised")
        print("  name over a native-script page are the known false FAILs.")
        return 1
    if unexaminable:
        print("  NOT A WHOLE-SESSION RESULT: see UNEXAMINABLE above.")
    return 0


def verify_authors(session):
    """Diff stored authors against the LOGGED payload. Offline. No network.

    EXAMINES EVERY evidence_sources ROW as of 2026-09-10, not only DOI-bearing ones,
    and prints its denominator. A row this module cannot author-diff is now named in
    an UNEXAMINABLE block with the reason, and its existence is carried into the
    closing verdict, so "CLEAN" can never again read as a statement about the whole
    corpus while a source sits silently outside the query that selected it.
    """
    session = _session_stem(session)
    payloads = _logged_payloads(session)
    if not payloads:
        # TWO DIFFERENT STATES WERE PRINTED AS ONE, and the wrong one is the common
        # one. `_logged_payloads` is JSON ONLY by contract, so a session whose
        # payloads are all HTML and PDF lands here with a full retrieval log and was
        # told "no logged retrievals" — false on its face, and false for precisely the
        # evidence R1 exists to reach: Co-1, DPO and standards material arrives as a
        # publication page or a PDF and never as Crossref JSON. Batch 09 hit it with
        # eight artefacts on disk (2026-09-16). `_unparsed_payloads` already exists to
        # make this visible and its own docstring says callers MUST consult it; this
        # branch returned before it ever did.
        #
        # Until 2026-10-01 that branch then printed INDETERMINATE and stopped, so a
        # fabricated person-author on an HTML or PDF source passed every gate (I6). It
        # now runs the PRESENCE pass below, which is a weaker check and says so.
        unparsed_only = _unparsed_payloads(session)
        if unparsed_only:
            return _verify_presence(session, unparsed_only)
        print(f"  no retrieval log for session {session!r} under {LOG_ROOT}/")
        print("  EXAMINED: 0")
        print("\n  INDETERMINATE — a session with no logged retrievals cannot be")
        print("  verified offline. That is the gap this module exists to close;")
        print("  it is not a pass.")
        return 1
    by_doi = _index_by_doi(payloads)

    # A MANIFEST ref_id THAT NAMES NO ROW IS A BOOBY TRAP FOR THE NEXT ADMISSION.
    # `fetch(..., ref_id=...)` takes whatever the caller passes and writes it into the
    # manifest, with nothing asserting the id exists or was ever allocated. Measured
    # 2026-09-18: batch 17 hand-wrote REF-01005 into the manifest for a paper whose
    # `add-source` was then REFUSED, so the id was never minted -- and REF-01005 is
    # exactly what `dbcore.next_ref_id()` returns next. The next admitted source, of any
    # work whatsoever, takes that id and inherits this session's Crossref payload as its
    # scoped verification artefact, under `quote_in_artefacts(quote, ref_id=...)`. That
    # is CLAUDE.md §5(c)'s control -- the one control against a fabricated bibliography
    # -- pre-poisoned, silently, by a manifest line.
    #
    # Fail it here, where the manifest is already parsed. The remedy is to rebind the
    # line (the id it should carry, or none at all), not to mint the id to match.
    _orphans = []
    try:
        _c = sqlite3.connect(f"file:{DB_PATH}?mode=ro", uri=True)
        for _rec in _manifest_records(session):
            _rid = (_rec.get("ref_id") or "").strip()
            if not _rid:
                continue
            _hit = _c.execute(
                "SELECT 1 FROM evidence_sources WHERE ref_id=? "
                "UNION ALL SELECT 1 FROM source_locators WHERE ref_id=?",
                (_rid, _rid)).fetchone()
            if not _hit and _rid not in [o[0] for o in _orphans]:
                _orphans.append((_rid, _rec.get("artefact") or _rec.get("sha256") or "?"))
        _c.close()
    except sqlite3.Error as _e:
        print(f"  (manifest ref_id check skipped: {_e})")

    manifest = _manifest_records(session)
    unparsed = _unparsed_payloads(session)
    failed = _failed_retrievals(session)

    cx = sqlite3.connect(f"file:{DB_PATH}?mode=ro", uri=True)
    cx.row_factory = sqlite3.Row
    rows = cx.execute("SELECT * FROM evidence_sources ORDER BY ref_id").fetchall()
    n_rows = len(rows)
    n_doi = sum(1 for r in rows if (r["doi"] or "").strip())
    examined, bad, unlogged, unexaminable = 0, [], [], []
    biblio_bad, biblio_gap, malformed = [], [], []
    for row in rows:
        ref_id, doi = row["ref_id"], (row["doi"] or "").strip()
        if not doi:
            # NOT a skip. A source with no DOI is located by whatever locator it
            # does have and reported, with or without a hit.
            col, val, hits = _locator_evidence(row, manifest)
            unexaminable.append((ref_id, col, val, hits))
            continue
        msg = by_doi.get(doi.lower())
        if msg is None:
            unlogged.append((ref_id, doi))
            continue
        examined += 1
        real, repeated = _payload_byline(msg)
        stored = _stored_byline(cx, ref_id)
        if repeated:
            malformed.append((ref_id, repeated))
        if (real or not repeated) and _author_conflict(real, stored):
            bad.append((ref_id, [_disp(*a) for a in real], [_disp(*a) for a in stored]))
        mm, gp = _biblio_divergences(msg, row)
        if mm:
            biblio_bad.append((ref_id, mm))
        if gp:
            biblio_gap.append((ref_id, gp, row["metadata_quality"]))

    print("=" * 74)
    print(f"retrieval_log --verify-authors  session={session}")
    print("=" * 74)
    print(f"  logged payloads: {len(payloads)} parsed of {len(manifest)} manifest line(s)"
          f"   DOI-bearing: {len(by_doi)}")
    print(f"  EXAMINED: {examined} of {n_rows} evidence_sources row(s) "
          f"— {n_doi} carry a DOI, {n_rows - n_doi} do not")
    if unexaminable:
        n = len(unexaminable)
        print(f"\n  UNEXAMINABLE — {n} source{'' if n == 1 else 's'} carr"
              f"{'ies' if n == 1 else 'y'} no DOI, so this module cannot")
        print("  diff its authors against a Crossref-shaped payload. REPORTED, never")
        print("  skipped: the CLEAN verdict below does not speak for it.")
        for ref_id, col, val, hits in unexaminable:
            if col is None:
                print(f"      {ref_id}  no DOI and no alternative locator on the row at all")
                continue
            shown = str(val)[:78] + ("…" if len(str(val)) > 78 else "")
            print(f"      {ref_id}  no DOI; locator {col}={shown}")
            if hits:
                for art, _u in hits:
                    print(f"          logged artefact {art} matches this locator — the retrieval "
                          f"happened; its bytes are not author-diffable here")
            else:
                print("          NO logged artefact matches this locator — not verifiable offline")
    if unparsed:
        tally = {}
        for art, _u, _w in unparsed:
            tally[Path(art).suffix or "(none)"] = tally.get(Path(art).suffix or "(none)", 0) + 1
        print(f"\n  NOT INGESTED — {len(unparsed)} of {len(manifest)} logged payload(s) are bytes")
        print("  this module cannot parse: " + ", ".join(
            f"{n}×{ext}" for ext, n in sorted(tally.items(), key=lambda kv: -kv[1])) + ".")
        print("  They were retrieved and are on disk, and they are outside every comparison")
        print("  above — including the PubMed/PMC XML that carries the study DESIGN from which")
        print("  evidence_sources.scope is derived.")
        for art, url, why in unparsed:
            print(f"      {art}  {why}")
            print(f"          {url[:96]}")
    if failed:
        print(f"\n  FAILED RETRIEVALS — {len(failed)} of {len(manifest)} logged attempt(s) did not")
        print("  reach a usable HTTP response (see `status`/`exit` on the manifest line). The")
        print("  artefact and manifest line exist as evidence of the attempt; nothing here is")
        print("  treated as a payload by any comparison in this module.")
        for art, url, why in failed:
            print(f"      {art}  {why}")
            print(f"          {url[:96]}")
    if unlogged:
        print(f"  NO LOGGED RETRIEVAL for {len(unlogged)} source(s) — not verifiable offline:")
        for ref_id, doi in unlogged[:6]:
            print(f"      {ref_id}  {doi}")
    for ref_id, real, stored in bad:
        print(f"  ✗ {ref_id}\n      logged: {'; '.join(real)}\n      stored: {'; '.join(stored)}")
    if malformed:
        print(f"\n  MALFORMED-PAYLOAD — {len(malformed)} source(s) whose payload repeats an "
              f"author name; a byline never does, so the deposit filed an affiliation as an")
        print("  author, or an author twice. The stored rows are still compared with the payload's family-named "
              "authors (a disagreement shows above as a cross); correct-source refuses to "
              "write authors from this payload. The malformed deposit itself is reported, "
              "not failed.")
        for ref_id, name in malformed:
            print(f"      {ref_id}  repeats {name!r}")

    # A GAP IS INCOMPLETENESS. A GAP UNDER 'COMPLETE' IS A FALSE SELF-DESCRIPTION,
    # AND THAT IS A DIFFERENT THING. This module's own docstring said so from the day
    # the gap class was written -- "a row stamped metadata_quality='COMPLETE' with gaps
    # is asserting something untrue ABOUT ITSELF" -- and then reported both under one
    # "reported, not failed" verdict, so nothing ever acted on it. Measured 2026-09-18:
    # four anchors this repository had just mined and persisted payloads for carried 10
    # payload-supplied NULLs between them, every one stamped COMPLETE, across two
    # batches and one code review. `metadata_quality` is an argparse assertion with no
    # CHECK and no derivation -- rule 8's "a field that can only be right or wrong,
    # never informative" -- so the stamp is only worth anything if something tests it.
    # It is tested here, where the payload that falsifies it is already open.
    false_complete = [(r, g) for r, g, mq in biblio_gap if mq == "COMPLETE"]
    if biblio_gap:
        n = sum(len(g) for _, g, _ in biblio_gap)
        print(f"\n  BIBLIOGRAPHIC GAPS — {n} field(s) NULL in the DB that the payload supplies.")
        print("  Incompleteness, not falsehood: reported, not failed — EXCEPT under "
              "metadata_quality='COMPLETE', which is the row asserting the opposite.")
        for ref_id, gp, mq in biblio_gap:
            flag = "  <-- while stamped metadata_quality='COMPLETE'" if mq == "COMPLETE" else ""
            print(f"      {ref_id}{flag}")
            for col, want in gp:
                print(f"          {col} is NULL; payload has {want!r}")
    for ref_id, mm in biblio_bad:
        print(f"  ✗ {ref_id} BIBLIOGRAPHIC MISMATCH")
        for col, have, want in mm:
            print(f"          {col}: stored {have!r}, payload {want!r}")

    if _orphans:
        print(f"\n  ORPHAN MANIFEST ref_id — {len(_orphans)} id(s) bound to persisted "
              f"bytes but present in NO table:")
        for _rid, _art in _orphans:
            print(f"      ✗ {_rid}  ->  {_art}")
        print("  The next id the allocator hands out will inherit these bytes as its "
              "verification artefact. Rebind the manifest line to the id the payload "
              "really belongs to, or to none; do not mint the id to make this pass.")

    if bad or biblio_bad or false_complete or _orphans:
        if bad:
            print(f"\n  {len(bad)} source(s) disagree with the payload on AUTHORS.")
        if biblio_bad:
            print(f"  {len(biblio_bad)} source(s) assert a bibliographic field the payload contradicts.")
        if false_complete:
            _n = sum(len(g) for _, g in false_complete)
            print(f"\n  {len(false_complete)} source(s) are stamped "
                  f"metadata_quality='COMPLETE' over {_n} field(s) their own persisted "
                  f"payload supplies. Fix with `db.py correct-source --field <col>`, "
                  f"which rewrites FROM the logged payload, or amend the stamp to say "
                  f"what the row actually is.")
            for ref_id, gp in false_complete:
                print(f"      ✗ {ref_id}: {', '.join(c for c, _ in gp)}")
        return 1
    if examined == 0:
        print("\n  INDETERMINATE — nothing verifiable. Not a pass.")
        return 1
    tail = "" if not biblio_gap else (" Bibliographic gaps above are reported, not "
                                      "failed — none of them sits under a COMPLETE stamp.")
    scope = (f"the {examined} of {n_rows} source(s) examined"
             if examined != n_rows else f"all {n_rows} source(s)")
    print(f"\n  CLEAN FOR {scope.upper()} — their stored authors and asserted")
    print("  bibliographic fields match the retrieved payloads, byte-for-byte source." + tail)
    if unexaminable or unlogged or unparsed or failed:
        print("  NOT A WHOLE-CORPUS PASS: see the block(s) above for what this verdict")
        print("  does not cover. A source outside the comparison is not a source that agreed.")
    return 0


def all_manifest_records():
    """Every manifest line of every session, each carrying its session as `_session`."""
    return [dict(rec, _session=man.parent.name)
            for man in sorted(LOG_ROOT.glob("*/manifest.jsonl"))
            for rec in _manifest_records(man.parent.name)]


def manifest_lines_for(ref_id=None, url=None, doi=None, records=None):
    """The usable retrievals logged for one source in any session: a fetched (not derived) manifest line tagged with
    its ref_id (a derivation of the retrieved bytes counts when tagged), fetched from its url, or fetched from a URL
    that carries its DOI, whose retrieval did not fail
    (`_failure_reason`). The test a VERIFIED standing needs (db.py add-source and amend-source) and the subject of
    the corpus-wide --verify-authors: one home."""
    records = all_manifest_records() if records is None else records
    ref_id, url, doi = (ref_id or "").strip(), (url or "").strip(), (doi or "").strip().lower()
    return [m for m in records if not _failure_reason(m) and (
        (ref_id and (m.get("ref_id") or "").strip() == ref_id)
        or not m.get("derived") and ((url and m.get("url") == url) or (doi and doi in (m.get("url") or "").lower())))]


def verify_corpus():
    """--verify-authors --all-sessions: every source against every session's logged retrievals. Offline.

    A source whose DOI has a JSON payload is author-diffed against it, which detects an invented, substituted or
    OMITTED author. A source with only non-JSON bytes (a page, a PDF's text extraction) gets the presence check:
    each stored surname and the title must occur in them. Presence CANNOT see an omitted author -- a deleted Co-1
    co-producer leaves every remaining name present (the 2026-08-19 failure) -- so each such source is printed
    NOT-DETECTABLE and counted apart in the EXAMINED line, never as a pass on authorship.

    Exit 1 on an author cross, a VERIFIED source's stored name or title absent from its bytes, or a VERIFIED source
    with no usable retrieval logged; else 0. An UNVERIFIED source's absent name is reported (its standing already
    says it was not verified; a cell whose shown value it states is refused, OD-99).
    """
    records = all_manifest_records()
    payloads = {}
    for sess in sorted({m["_session"] for m in records}):
        payloads.update(_logged_payloads(sess))
    by_doi = _index_by_doi(payloads)
    cx = sqlite3.connect(f"file:{DB_PATH}?mode=ro", uri=True)
    cx.row_factory = sqlite3.Row
    rows = cx.execute("SELECT * FROM evidence_sources ORDER BY ref_id").fetchall()
    diffed, crossed, notdet, absent, unread, nolog, unverified_nolog = [], [], [], [], [], [], []
    for row in rows:
        ref, doi = row["ref_id"], (row["doi"] or "").strip().lower()
        msg = by_doi.get(doi) if doi else None
        if msg is not None:
            real, repeated = _payload_byline(msg)
            diffed.append(ref)
            if (real or not repeated) and _author_conflict(real, _stored_byline(cx, ref)):
                crossed.append((ref, [_disp(*a) for a in real],
                                [_disp(*a) for a in _stored_byline(cx, ref)]))
            continue
        if not manifest_lines_for(ref, row["url"], doi, records):
            (nolog if row["verification_status"] == "VERIFIED" else unverified_nolog).append(ref)
            continue
        _lines, hays, why = _row_haystacks(row, records)
        people = cx.execute("SELECT position, is_corporate, last_name, corporate_name, role FROM "
                            "evidence_source_authors WHERE ref_id=? ORDER BY position", (ref,)).fetchall()
        missing = _presence_missing(row, people, hays) if hays else None
        if not hays or missing is None:
            unread.append((ref, "; ".join(why) if not hays and why else
                           "no text of the source is logged (only renders or bibliographies)" if not hays
                           else "no person author and no title to look for"))
        elif missing:
            absent.append((ref, missing, row["verification_status"] == "VERIFIED"))
        else:
            notdet.append(ref)
    cx.close()
    n_logged = len(diffed) + len(notdet) + len(absent) + len(unread)
    print("=" * 74)
    print("retrieval_log --verify-authors --all-sessions  (every source, every session's retrievals)")
    print("=" * 74)
    for ref, real, stored in crossed:
        print(f"  ✗ {ref} AUTHORS DISAGREE WITH THE PAYLOAD\n      logged: {'; '.join(real)}\n"
              f"      stored: {'; '.join(stored)}")
    for ref, missing, verified in absent:
        print(f"  {'✗' if verified else '(reported, UNVERIFIED)'} {ref} NOT FOUND in the bytes retrieved for it: "
              f"{'; '.join(missing)}")
    for ref in nolog:
        print(f"  ✗ {ref} is VERIFIED and no usable retrieval names its ref_id, url or DOI (re-retrieve, or amend "
              f"it UNVERIFIED with the reason)")
    if notdet:
        print(f"\n  NOT-DETECTABLE -- {len(notdet)} source(s) checked by presence only: every stored surname and the "
              f"title occur in the bytes, but an OMITTED author cannot be seen without a JSON byline:")
        print("      " + " ".join(notdet))
    if unread:
        print(f"\n  UNREADABLE -- {len(unread)} source(s) with a logged retrieval whose bytes this module cannot read:")
        for ref, why in unread:
            print(f"      {ref}  {why[:150]}")
    if unverified_nolog:
        print(f"\n  NO RETRIEVAL LOGGED -- {len(unverified_nolog)} UNVERIFIED source(s): " + " ".join(unverified_nolog))
    print(f"\nEXAMINED: {n_logged} of {len(rows)} source(s) with a logged retrieval -- {len(diffed)} author-diffed "
          f"against a JSON byline, {len(notdet)} NOT-DETECTABLE (presence only: an omitted author cannot be seen), "
          f"{len(absent)} with a name or title absent, {len(unread)} unreadable; {len(nolog)} VERIFIED and "
          f"{len(unverified_nolog)} UNVERIFIED with none")
    return 1 if crossed or any(v for *_, v in absent) or nolog or not n_logged else 0


def backfill(session, sleep=1.0):
    """Log payloads for a session's existing DOI-bearing sources.

    Honest about what this is: a retrieval made NOW, not a recovery of what the
    authoring session received. Marked as such in the manifest so it is never
    mistaken for contemporaneous evidence.
    """
    import time
    cx = sqlite3.connect(f"file:{DB_PATH}?mode=ro", uri=True)
    rows = cx.execute("SELECT ref_id, doi FROM evidence_sources "
                      "WHERE COALESCE(doi,'') <> '' ORDER BY ref_id").fetchall()
    for ref_id, doi in rows:
        fetch(f"https://api.crossref.org/works/{doi}", session,
              purpose=f"BACKFILL (not contemporaneous) crossref metadata for {ref_id}")
        print(f"  logged {ref_id}  {doi}")
        time.sleep(sleep)
    return 0


def reconstruct_manifest(session):
    """Build a manifest for payloads that are on disk with no manifest line.

    WHY THIS EXISTS, AND WHY backfill() CANNOT DO IT. backfill() iterates
    `evidence_sources WHERE doi <> ''` and re-fetches. That input is exactly what a
    retraction deletes, so a session whose evidence was retracted can never be
    reconstructed by it -- measured 2026-09-02 on the 2026-09-01 circulation batch:
    58 payload files on disk, evidence_sources at 0 rows, backfill exiting 0 in
    silence having logged nothing. And _logged_payloads() returns {} without a
    manifest, so those files are invisible to --verify-authors: the anti-fabrication
    check cannot see the very artefacts written to defeat fabrication.

    WHAT THIS IS, STATED SO IT CANNOT BE MISREAD. Every line it writes carries
    `"reconstructed": true`. The URL is derived from the DOI INSIDE each payload,
    never from its filename -- a filename is a claim by whoever named it, the
    payload's own message.DOI is the retrieved bytes speaking. `retrieved_at` is the
    file mtime, which is when the file was written and not necessarily when the
    request was made.

    THE PROVENANCE HALF IS WEAKER THAN A CONTEMPORANEOUS LINE AND MUST NOT BE
    TREATED AS EQUAL. sha256 here verifies the file against itself, which proves
    nothing about what a server sent. What this DOES restore is the half that caught
    the 2026-08-19 fabrication: the content check, stored author rows against the
    author array in the payload the session actually held. That check is real
    whether the manifest line was written at fetch time or reconstructed after.
    """
    session = _session_stem(session)
    d = LOG_ROOT / session
    if not d.is_dir():
        print(f"  no retrieval log directory for {session!r}")
        print("  EXAMINED: 0")
        return 1
    man = d / "manifest.jsonl"
    known = set()
    if man.exists():
        for line in man.read_text(encoding="utf-8").splitlines():
            if line.strip():
                known.add(json.loads(line).get("artefact"))
    written = skipped = 0
    lines = []
    for f in sorted(d.iterdir()):
        if not f.is_file() or f.name == "manifest.jsonl" or f.name in known:
            continue
        raw = f.read_text(encoding="utf-8", errors="replace")
        try:
            doc = json.loads(raw)
        except Exception:
            skipped += 1          # not JSON: a PDF, a .doc, an HTML error page
            continue
        msg = doc.get("message") if isinstance(doc, dict) else None
        doi = msg.get("DOI") if isinstance(msg, dict) else None
        if not doi:
            skipped += 1          # JSON, but not a single-work Crossref payload
            continue
        lines.append(json.dumps({
            "retrieved_at": datetime.fromtimestamp(
                f.stat().st_mtime, tz=timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "url": f"https://api.crossref.org/works/{doi}",
            "purpose": ("RECONSTRUCTED 2026-09-02 from a payload already on disk. NOT a "
                        "contemporaneous fetch record: the URL is derived from the payload's "
                        "own message.DOI, retrieved_at is the file mtime, and sha256 hashes "
                        "the stored file rather than a server response. Restores the CONTENT "
                        "check only."),
            "sha256": hashlib.sha256(raw.encode("utf-8")).hexdigest(),
            "bytes": len(raw), "exit": 0, "artefact": f.name,
            # No `status` key. This line was never produced by fetch() reading curl's
            # -w output -- there is no HTTP status to report, and "200" would be a
            # fabrication of exactly the kind this module exists to catch. `exit: 0`
            # is kept as a literal true fact (the file read cleanly), not a stand-in
            # for a status this path never observed. `_failed_retrievals()` reads a
            # missing `status` as unknown, never as failed, for the same reason.
            "reconstructed": True,
        }, ensure_ascii=False))
        written += 1
    if lines:
        with open(man, "a", encoding="utf-8") as fh:
            fh.write("\n".join(lines) + "\n")
    print(f"  reconstructed {written} manifest line(s); skipped {skipped} "
          f"non-Crossref file(s) (PDF/doc/HTML/query results carry no single message.DOI)")
    print(f"  EXAMINED: {written + skipped}")
    return 0


def main():
    p = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    p.add_argument("--session")
    p.add_argument("--verify-authors", action="store_true")
    p.add_argument("--all-sessions", action="store_true",
                   help="with --verify-authors: every source against every session's retrievals (no --session)")
    p.add_argument("--backfill", action="store_true")
    p.add_argument("--reconstruct-manifest", action="store_true",
                   help="rebuild manifest lines for payloads already on disk; "
                        "marks every line reconstructed=true")
    # A COMMITTED ROUTE TO derive(). Without one, the only way to write a derived artefact
    # was an ad-hoc script outside the repository -- so the next session meeting a damaged
    # scan finds no sanctioned path and reaches for fetch() with a pretend URL, the one
    # thing derive() exists to prevent. CLAUDE.md §8: an uncalled function is the same
    # defect as an unread field or an unregistered check.
    p.add_argument("--derive", metavar="JSON_FILE",
                   help="persist this JSON file as a DERIVED artefact of --source-artefact")
    p.add_argument("--source-artefact",
                   help="the persisted artefact the derivation was made FROM; must resolve")
    p.add_argument("--kind", default="extraction",
                   help="derivation kind recorded on the manifest line")
    p.add_argument("--ref-id", help="evidence_sources.ref_id this derivation is about")
    p.add_argument("--purpose", default="", help="why this derivation was made")
    a = p.parse_args()
    if a.verify_authors and a.all_sessions:
        sys.exit(verify_corpus())
    if not a.session:
        p.error("--session is required (or --verify-authors --all-sessions)")
    if a.derive:
        if not a.source_artefact:
            p.error("--derive requires --source-artefact: a derivation with no stated "
                    "source is an assertion, not provenance")
        with open(a.derive, encoding="utf-8") as fh:
            payload = json.load(fh)
        out = derive(payload, a.session, a.source_artefact, purpose=a.purpose,
                     ref_id=a.ref_id, kind=a.kind)
        print(f"  {out}")
        print(f"EXAMINED: 1 derivation from {a.source_artefact}")
        sys.exit(0)
    if a.reconstruct_manifest:
        sys.exit(reconstruct_manifest(a.session))
    if a.backfill:
        sys.exit(backfill(a.session))
    if a.verify_authors:
        sys.exit(verify_authors(a.session))
    p.error("choose --verify-authors, --backfill or --reconstruct-manifest")


if __name__ == "__main__":
    main()
