"""Shared by the loaders of this folder: calls db.py on the scratch database, keeps what succeeded, so each loader can be run again."""
import json, os, re, subprocess, sys
W = os.path.dirname(os.path.abspath(__file__)); R = "/home/user/guidebook"; S = "session_2026-12-23-research-run-2-topics-de"
class Run:
    def __init__(self, name):
        self.p = f"{W}/{name}.json"; self.d = json.load(open(self.p)) if os.path.exists(self.p) else {}; self.fails = []
    def __call__(self, key, *a):
        if key in self.d: return self.d[key]
        p = subprocess.run([sys.executable, "scripts/db.py", *map(str, a), "--session", S], cwd=R, capture_output=True, text=True)
        if p.returncode: t = (p.stderr or p.stdout).strip(); self.fails.append((key, t[max(t.find('REFUSING'), 0):][:600])); return None
        m = re.search(r"\{.*\}", p.stdout, re.S); self.d[key] = json.loads(m.group(0)) if m else {}
        json.dump(self.d, open(self.p, "w"), ensure_ascii=False, indent=0); return self.d[key]
    def end(self):
        print(os.path.basename(self.p), "done", len(self.d), "fails", len(self.fails))
        for f in self.fails: print(*f, sep=" | "); print()
