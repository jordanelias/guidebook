#!/usr/bin/env python3
"""Derive the WHOLE text of a source's held PDF, web page or XML (JATS) file, registered under its ref_id.

WHY THIS EXISTS (catalogue-plan-v2 section 3.3 step 1; tooling T1, owner approval D8,
2026-10-09). The scan contract reads every admitted source against the whole parameter
list, and a reading can only be as complete as the text it reads. Batch 23 extracted text
by hand from PDFs it held whole -- REF-01027's derived text covers 4 of its 79 pages -- and
nothing could say how much of a document a reading had actually seen. A reading recorded
as `full` over four pages would make the catalogue imply "no code sets a requirement"
where nobody read the code (the GAP-061 shape). This derives ALL pages, in the page-marker
form the batch 23 texts already use (`[PDF page N of M]`), so `db.py record-scan` can
COMPUTE pages read against pages held instead of being told.

IT IS NOT A SECOND COPY OF THE LOG'S MECHANISMS. Which files belong to a source is
`retrieval_log.artefacts_for_source`; the manifest line is `retrieval_log.record_file`
(kind `text-extraction`, the kind batch 23 used); decoding a web page is
`retrieval_log.decode_artefact`. The derived text carries the source's ref_id, so quotes
read from it verify SCOPED (`retrieval_log.locate_quote`) -- which is what lets
`observe-term` refuse a quote found only in some other source's bytes.

NO NETWORK. It reads bytes already persisted under retrieval-log/. A source with no held
PDF, HTML or XML has nothing to derive from, and the reading is recorded as partial, fragment
or abstract (or the document is retrieved first, R10).

    python3 scripts/research/full_text.py --ref-id REF-01027 --session <session>
    python3 scripts/research/full_text.py --ref-id REF-01027 --session <session> \\
        --artefact 1bc0a3fe0bdf78f2.pdf        # when the source holds several files

`--session` names the retrieval-log directory the derived text is written into: the
session doing the reading, not the one that fetched the PDF (the manifest line names the
PDF it was derived from). Prints pages read / pages total, the pages with no text layer
(render those with page_image.py and read them), the sha256, and the record-scan call.

A LINE THAT IS A PICTURE is not in the text, and the page still has text, so nothing above says
it (GAP-1087: a source's lettered lists and headings were pictures; its text held little more than
half its words). The pages holding pictures the size of a line of text are listed: read each image.

Exit 0 written or already registered; 1 nothing derivable; 2 refused or ambiguous.
"""
import argparse
import collections
import hashlib
import html
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))
import retrieval_log                                                  # noqa: E402
import dbcore                                                         # noqa: E402

_DERIVABLE = (".pdf", ".html", ".xml")
_SCRIPT_STYLE = re.compile(r"<(script|style|noscript)\b[^>]*>.*?</\1\s*>", re.I | re.S)
_BLOCK = re.compile(r"<\s*(br|/p|/div|/li|/tr|/h[1-6]|/td|/th|/section|/article|/title|/sec|/caption|/list-item|/ref)\b[^>]*>",
                    re.I)
# A tag opens with "<" then a letter, "/", "!" or "?" (HTML's own rule). Any other "<" is text: "a gap < 5 mm" or
# "<=13 mm" read as a tag swallowed everything up to the next ">" (GAP-1254).
_TAGS = re.compile(r"<(?=[A-Za-z/!?])[^>]*>")


def _line_pictures(page):
    """(content, box) of each picture on the page shaped like a line of text, with no word of the text layer over
    it (a picture under text is a background, and the text is there). The shape, in points as the page is shown:
    wider than 80, 6 to 30 high (the measure of GAP-1090). Contents are hashed only for a page that has one: hashing
    decodes every picture, which on a scanned document costs far more than the text does."""
    import pymupdf

    def shaped(info):
        shown = pymupdf.Rect(info["bbox"]) * page.rotation_matrix
        return shown.width > 80 and 6 <= shown.height <= 30 and shown.intersects(page.rect)

    if not any(map(shaped, page.get_image_info())):
        return []
    words = [(x0 + x1, y0 + y1) for x0, y0, x1, y1, *_ in page.get_text("words")]
    found = []
    for info in filter(shaped, page.get_image_info(hashes=True)):
        x0, y0, x1, y1 = box = info["bbox"]
        if not any(x0 <= x / 2 <= x1 and y0 <= y / 2 <= y1 for x, y in words):
            found.append((info["digest"], tuple(round(v) for v in box)))
    return found


def pictured_lines(pages):
    """{page number: count} from each page's `_line_pictures`. The same picture at the same place on three pages or
    more is a running head or a logo, not a line the text lost."""
    seen = collections.Counter(p for found in pages for p in set(found))
    counts = {i: sum(seen[p] < 3 for p in found) for i, found in enumerate(pages, start=1)}
    return {i: n for i, n in counts.items() if n}


def pdf_text(path):
    """(text, pages_total, empty_pages, pictured) -- every page, each headed by its marker; `pictured` is
    `pictured_lines` over the pages.

    The join reproduces the batch 23 files byte-for-byte in shape: the marker line, the
    page's text as PyMuPDF returns it, and one blank line before the next marker.
    """
    import pymupdf
    with pymupdf.open(str(path)) as doc:
        n = doc.page_count
        parts, empty, pictures = [], [], []
        for i, page in enumerate(doc, start=1):
            t = page.get_text()
            if not retrieval_log.normalise_quote(t):
                empty.append(i)
            pictures.append(_line_pictures(page))
            parts.append(f"[PDF page {i} of {n}]\n{t}")
    return "\n".join(parts), n, empty, pictured_lines(pictures)


def html_text(path, content_type=None):
    """Visible text of saved markup: a web page or a JATS/Europe PMC XML file (scripts and styles dropped, tags stripped)."""
    body, enc = retrieval_log.decode_artefact(Path(path).read_bytes(), content_type)
    if body is None:
        raise ValueError(f"{path.name}: bytes not decodable ({enc})")
    body = _SCRIPT_STYLE.sub(" ", body)
    body = _BLOCK.sub("\n", body)
    body = html.unescape(_TAGS.sub(" ", body))
    lines = [re.sub(r"[ \t ]+", " ", ln).strip() for ln in body.splitlines()]
    return "\n".join(ln for ln in lines if ln) + "\n"


def _refuse(args, sentence, lead="REFUSING: ", code=2):
    """Say a refusal as `REFUSING: <sentence>` on stderr and keep it (T-088); the exit code is 2. `args` is the parsed
    namespace: argparse takes abbreviations of any length, so the session is read from it. What is not a refusal (nothing
    to derive, several files, no reader) is said without the lead and kept the same way."""
    dbcore.record_refusal("scripts/research/full_text.py", sys.argv[1:], sentence, session=args.session)
    print(f"{lead}{sentence}", file=sys.stderr)
    return code


def main():
    ap = dbcore.RecordingArgumentParser(description=__doc__,
                                        formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ref-id", required=True)
    ap.add_argument("--session", required=True,
                    help="the reading session; the derived text is written into its log")
    ap.add_argument("--artefact", help="which held PDF/HTML/XML to derive from, by file name")
    ap.add_argument("--dry-run", action="store_true",
                    help="derive and report, write nothing")
    args = ap.parse_args()
    ref = dbcore.fold_ref(args.ref_id)

    with dbcore.connect(readonly=True) as conn:
        row = conn.execute("SELECT url, superseded_by_ref_id FROM evidence_sources "
                           "WHERE ref_id = ?", (ref,)).fetchone()
    if row is None:
        return _refuse(args, f"{ref} is not an admitted source.")
    if row["superseded_by_ref_id"]:
        return _refuse(args, f"{ref} is superseded by {row['superseded_by_ref_id']} -- a "
                       f"tombstone is never read again; derive the replacement's text instead.")

    held = retrieval_log.artefacts_for_source(ref, row["url"])
    cands = [h for h in held if not h["derived"] and h["exists"]
             and h["path"].suffix.lower() in _DERIVABLE]
    if args.artefact:
        pick = [h for h in cands if h["artefact"] == args.artefact]
        if not pick:
            return _refuse(args, f"--artefact {args.artefact!r} is not a PDF, HTML or XML file saved "
                           f"for {ref}. Saved for it: "
                           f"{[h['artefact'] for h in held] or 'nothing'}")
        src = pick[0]
    else:
        pdfs = [h for h in cands if h["path"].suffix.lower() == ".pdf"]
        pages = [h for h in cands if h["path"].suffix.lower() != ".pdf"]
        if len(pdfs) == 1:
            src = pdfs[0]
        elif not pdfs and len(pages) == 1:
            src = pages[0]
        elif not cands:
            return _refuse(args, f"NOTHING TO DERIVE: no PDF, HTML or XML is saved for {ref} "
                           f"(saved: {[h['artefact'] for h in held] or 'nothing'}). Record the "
                           f"reading at the scope the bytes allow, or retrieve the document (R10).", lead="", code=1)
        else:
            return _refuse(args, f"AMBIGUOUS: {ref} holds several derivable files; name one with --artefact:"
                           + "".join(f"\n  {h['artefact']}  ({h['via']}, {h['session']})" for h in cands), lead="")

    if src["path"].suffix.lower() == ".pdf":
        try:
            text, total, empty, pictured = pdf_text(src["path"])
        except ImportError:
            return _refuse(args, "pymupdf is not installed: run .claude/hooks/ensure-deps.sh (it is the "
                           "research battery's declared reader).", lead="")
        how = (f"PyMuPDF text extraction, all {total} page(s), each headed "
               f"'[PDF page N of M]' (scripts/research/full_text.py)")
    else:
        text, total, empty, pictured = html_text(src["path"]), None, [], {}
        how = ("markup visible-text extraction, whole document (scripts/research/full_text.py: "
               "script/style dropped, tags stripped, html.unescape)")

    body = text.encode("utf-8")
    sha = hashlib.sha256(body).hexdigest()
    session = retrieval_log._session_stem(args.session)
    out_dir = retrieval_log.LOG_ROOT / session
    dest = out_dir / f"{Path(src['artefact']).stem}-full-text.txt"

    registered = [r for r in retrieval_log._manifest_records(session)
                  if r.get("artefact") == dest.name and r.get("ref_id") == ref
                  and r.get("sha256") == sha]
    if dest.exists() and hashlib.sha256(dest.read_bytes()).hexdigest() != sha:
        return _refuse(args, f"{dest} exists with different bytes. Artefacts are written once; "
                       f"derive into another session's log instead.")

    print(f"source:      {ref} <- {src['session']}/{src['artefact']} ({src['via']})")
    if total is not None:
        print(f"pages read:  {total} of {total}")
        if empty:
            print(f"NO TEXT LAYER on {len(empty)} page(s): {empty[:20]}"
                  + (" ..." if len(empty) > 20 else "")
                  + " -- render them (scripts/research/page_image.py) and read the "
                    "images; a missing text layer is a fact about the layer, not the page")
        if pictured:
            print(f"TEXT LIKELY INCOMPLETE on {len(pictured)} page(s): pictures the size of a line of text stand "
                  f"there with no text layer, and what they show is not in the derived text. Page (pictures): "
                  + ", ".join(f"{i} ({n})" for i, n in pictured.items())
                  + " -- render each (scripts/research/page_image.py) and read the image")
    else:
        print("pages read:  not paged (a web page or XML document is read whole)")
    print(f"sha256:      {sha}")
    print(f"derived:     {dest}")
    if args.dry_run:
        print("DRY RUN: nothing written.")
        return 0
    if registered:
        print("ALREADY REGISTERED: this text is already in the log under this ref_id.")
    else:
        out_dir.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(body)
        retrieval_log.record_file(dest, session, src["artefact"], purpose=f"{how}; {ref}",
                                  ref_id=ref, kind="text-extraction")
        print("WROTE and registered under the ref_id (retrieval_log.record_file).")
    print("record the reading with:\n"
          f"  db.py record-scan --ref-id {ref} --mode catalogue --file-sha256 {sha} "
          f"--text-scope <full|partial|fragment|abstract> --method full-read "
          f"[--open-pass-done] --session {session}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:   # a defect, kept (session by argv scan) and then raised unchanged
        dbcore.record_refusal("scripts/research/full_text.py", sys.argv[1:], f"{type(exc).__name__}: {exc}")
        raise
