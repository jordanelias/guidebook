"""Shared by the loaders of this folder: calls db.py on the scratch database, keeps what succeeded, so each loader can be run again."""
import json, os, re, subprocess, sys
W = os.path.dirname(os.path.abspath(__file__)); R = "/home/user/guidebook"; S = open(R + "/scratchpad/CURRENT").read().strip()
import io, contextlib
sys.path.insert(0, R + "/scripts")
def call(argv):
    """One db.py verb in this process: the interpreter is started once, not once a row."""
    import db
    o, e, old = io.StringIO(), io.StringIO(), sys.argv; sys.argv = ["scripts/db.py", *argv]; rc = 0; os.chdir(R)
    try:
        with contextlib.redirect_stdout(o), contextlib.redirect_stderr(e): rc = db.main() or 0
    except SystemExit as x:
        rc = x.code if isinstance(x.code, int) else (0 if x.code is None else 1)
        if isinstance(x.code, str): e.write(x.code)
    except db.Refusal as x: rc = 1; db._record(str(x)); e.write(f"REFUSING: {x}")
    except Exception as x: rc = 1; db._record(f"{type(x).__name__}: {x}"); e.write(repr(x))
    finally: sys.argv = old
    return rc, o.getvalue(), e.getvalue()
class Run:
    def __init__(self, name):
        self.p = f"{W}/{name}.json"; self.d = json.load(open(self.p)) if os.path.exists(self.p) else {}; self.fails = []
    def __call__(self, key, *a):
        if key in self.d: return self.d[key]
        rc, out, err = call([*map(str, a), "--session", S])
        if rc: t = (err or out).strip(); self.fails.append((key, t[max(t.find('REFUSING'), 0):][-700:])); return None
        m = re.search(r"\{.*\}", out, re.S); self.d[key] = json.loads(m.group(0)) if m else {}
        json.dump(self.d, open(self.p, "w"), ensure_ascii=False, indent=0); return self.d[key]
    def end(self):
        print(os.path.basename(self.p), "done", len(self.d), "fails", len(self.fails))
        for f in self.fails: print(*f, sep=" | "); print()
