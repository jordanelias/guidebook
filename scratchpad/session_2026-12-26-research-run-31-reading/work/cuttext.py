"""The text of the cut section, by the function and in the form of scripts/research/full_text.py, which takes no page range and refuses a cut file. Run once."""
import sys, os, hashlib; R = "/home/user/guidebook"; sys.path[:0] = [R + "/scripts/research", R + "/scripts"]; os.chdir(R)
import full_text as ft, retrieval_log as rl
from pathlib import Path
S = open("scratchpad/CURRENT").read().strip(); D = Path(f"retrieval-log/{S}"); src = "7897b543773c822c.pdf"
t, n, empty, pic = ft.pdf_text(D / src); p = D / "7897b543773c822c-full-text.txt"; p.write_bytes(t.encode())
sha = rl.record_file(p, S, src, purpose=f"PyMuPDF text extraction, all {n} pages of the cut (printed pages 446 to 517 of the handbook), each headed '[PDF page N of M]'; REF-01263", ref_id="REF-01263", kind="text-extraction")
print(n, "empty", empty, "pictured", pic, sha)
