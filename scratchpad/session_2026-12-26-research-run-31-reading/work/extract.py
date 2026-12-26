"""Cuts section 4 (pages 446 to 517) out of the fetched handbook and gives the cut its own line in the retrieval log. Run once."""
import sys, os, hashlib, json, warnings
warnings.filterwarnings("ignore"); R = "/home/user/guidebook"; sys.path[:0] = [R + "/scripts/research", R + "/scripts"]; os.chdir(R)
import pymupdf, retrieval_log as rl
S = open("scratchpad/CURRENT").read().strip(); src = "e55a07b3793990c6.pdf"; D = f"retrieval-log/{S}/"
d = pymupdf.open(D + src); o = pymupdf.open(); o.insert_pdf(d, from_page=445, to_page=516); t = D + "cut.pdf"; o.save(t, garbage=4, deflate=True, no_new_id=True)
h = hashlib.sha256(open(t, "rb").read()).hexdigest(); n = D + h[:16] + ".pdf"; os.rename(t, n)
rl.record_file(n, S, src, purpose="Pages 446 to 517 of the fetched handbook (section 4, Safety), cut out unchanged so that the section can be read and quoted as the source; page N of this file is printed page N + 445", ref_id=sys.argv[1], kind="page-extract")
print(n, len(o), os.path.getsize(n))
