"""Whole text of a PDF whose lettered lists and headings are pictures: the text layer's lines, and OCR (tesseract, 300 dpi) of every line the layer lacks,
in reading order, OCR lines marked with a leading bar '¦' in the working copy only. pages.py PDF OUT"""
import sys, re, subprocess, os
from concurrent.futures import ProcessPoolExecutor
import pymupdf
def page(a):
    path, i, tmp = a; d = pymupdf.open(path); p = d[i]; z = 300 / 72
    png = f"{tmp}/p{i+1:03d}.png"; p.get_pixmap(dpi=300).save(png)
    tsv = subprocess.run(["tesseract", png, "-", "--psm", "4", "-l", "eng", "tsv"], capture_output=True, text=True, env=dict(os.environ, OMP_THREAD_LIMIT="1")).stdout
    lay = [(l["bbox"], "".join(s["text"] for s in l["spans"])) for b in p.get_text("dict")["blocks"] for l in b.get("lines", [])]
    lay = [(b, t) for b, t in lay if t.strip()]
    W = [(w[0], w[1], w[2], w[3]) for w in p.get_text("words") if w[4].strip()]
    ln = {}
    for r in tsv.split("\n")[1:]:
        c = r.split("\t")
        if len(c) < 12 or c[0] != "5" or not c[11].strip() or float(c[10]) < 20: continue
        x, y, w, h = (int(v) / z for v in c[6:10]); cx, cy = x + w / 2, y + h / 2
        if any(b[0] - 1 <= cx <= b[2] + 1 and b[1] <= cy <= b[3] for b in W): continue
        ln.setdefault(tuple(c[1:5]), []).append((x, y, x + w, y + h, c[11], float(c[10])))
    out = [(b[1] + (b[3] - b[1]) / 2, b[0], t.rstrip(), 0) for b, t in lay]
    for ws in ln.values():
        ws.sort(); out.append((sum((w[1] + w[3]) / 2 for w in ws) / len(ws), ws[0][0], " ".join(w[4] for w in ws), 1 if min(w[5] for w in ws) >= 60 else 2))
    out.sort(); rows = []
    for o in out:
        if rows and abs(rows[-1][0][0] - o[0]) < 4: rows[-1].append(o)
        else: rows.append([o])
    return i, "\n".join(" ".join(("" if o[3] == 0 else "¦" if o[3] == 1 else "¦?") + o[2] for o in sorted(r, key=lambda o: o[1])) for r in rows), d.page_count
if __name__ == "__main__":
    path, out = sys.argv[1:3]; tmp = os.path.dirname(out) + "/png"; os.makedirs(tmp, exist_ok=True); n = pymupdf.open(path).page_count
    with ProcessPoolExecutor(os.cpu_count()) as e: R = sorted(e.map(page, [(path, i, tmp) for i in range(n)]))
    open(out, "w").write("\n\n".join(f"[PDF page {i+1} of {n}]\n{t}" for i, t, _ in R))
