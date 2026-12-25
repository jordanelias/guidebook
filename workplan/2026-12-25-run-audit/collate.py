#!/usr/bin/env python3
"""Collate the research runs' register, hand fixes, critic findings and unregistered errors.

    python3 workplan/2026-12-25-run-audit/collate.py

Writes derived/items.jsonl (one item per line, each with an id) and derived/register.md (the same
items, organized). Reads the database read-only; the only writes are those two files and a
throwaway database copy for `db.py load-issues --dry-run`.
"""
import json
import os
import shutil
import sqlite3
import subprocess
import sys
import tempfile
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


# ---------- core: pure ----------

def one_line(text, width=0):
    flat = " ".join(str(text or "").split())
    return flat if not width or len(flat) <= width else flat[:width] + "…"


def tool_key(tool):
    return (tool or "?").replace("scripts/", "")


def register_items(gaps, occurrences, fixes, since):
    """One item per software gap that happened or was fixed in the window, or is still open."""
    occ, fix = defaultdict(list), defaultdict(list)
    for o in occurrences:
        occ[o["gap_id"]].append(o)
    for f in fixes:
        fix[f["gap_id"]].append(f)
    items = []
    for g in gaps:
        o, h = occ[g["gap_id"]], fix[g["gap_id"]]
        o_in = [x for x in o if x["occurred_in_session"] >= since]
        h_in = [x for x in h if x["fixed_in_session"] >= since]
        if not (o_in or h_in or g["status"] == "OPEN"):
            continue
        shapes = {}
        for x in sorted(o, key=lambda x: x["occurred_at"]):
            shapes[(tool_key(x["tool"]), one_line(x["message"], 90))] = x
        samples = list(shapes.values())[-3:]
        items.append({
            "id": g["gap_id"], "kind": "register", "status": g["status"], "priority": g["priority"],
            "tool": Counter(tool_key(x["tool"]) for x in o).most_common(1)[0][0] if o else "(no occurrence)",
            "description": g["description"], "resolution": g["resolution_ref"],
            "resolution_kind": g["resolution_kind"], "resolved_at": g["resolved_at"],
            "occurrences_total": len(o), "occurrences_in_window": len(o_in),
            "since_closed": sum(1 for x in o if g["resolved_at"] and x["occurred_at"] > g["resolved_at"]),
            "sessions": sorted({x["occurred_in_session"] for x in o}),
            "samples": [{"session": x["occurred_in_session"], "message": x["message"],
                         "command": x["command"], "held_back": x["held_back"]} for x in samples],
            "handfixes": [{"table": x["table_name"], "column": x["column_name"], "row": x["row_key"],
                           "before": x["value_before"], "after": x["value_after"], "reason": x["reason"],
                           "statement": x["statement"], "session": x["fixed_in_session"]} for x in h],
        })
    return items


def finding_items(findings):
    return [{"id": f"F-{f['finding_id']}", "kind": "finding", "session": f["subject_session"],
             "lens": f["lens"], "verdict": f["verdict"], "severity": f["severity"],
             "disposition": f["disposition"], "disposition_ref": f["disposition_ref"],
             "subject": f"{f['subject_table']} {f['subject_key']}", "claim": f["claim_attacked"],
             "method": f["method"]} for f in findings]


def transcript_errors(lines):
    """(command, error text, timestamp) for each tool result that failed or printed a traceback."""
    calls, out = {}, []
    for line in lines:
        content = (line.get("message") or {}).get("content")
        if not isinstance(content, list):
            continue
        for block in content:
            if not isinstance(block, dict):
                continue
            if block.get("type") == "tool_use":
                inp = block.get("input") or {}
                calls[block.get("id")] = (block.get("name"), inp.get("command") or json.dumps(inp))
            elif block.get("type") == "tool_result":
                body = block.get("content")
                if isinstance(body, list):
                    body = "\n".join(b.get("text", "") for b in body if isinstance(b, dict))
                body = str(body or "")
                name, command = calls.get(block.get("tool_use_id"), ("?", ""))
                crashed = name == "Bash" and "Traceback (most recent call last)" in body
                if block.get("is_error") or crashed:
                    out.append((name, command, body, line.get("timestamp") or ""))
    return out


def error_line(body):
    """The line that names the failure: the last exception or refusal line, else the last line."""
    lines = [ln.strip() for ln in body.splitlines() if ln.strip()]
    named = [ln for ln in lines if ln.startswith(("REFUSING", "REFUSED")) or "Error:" in ln.split(" ")[0]
             or ln.split(":")[0].endswith(("Error", "Exception"))]
    return (named or lines or [""])[-1]


def error_items(errors, signature, known):
    """One item per shape of failure that the register does not already hold."""
    groups = defaultdict(list)
    for name, command, body, ts, source in errors:
        line = error_line(body)
        shape = signature(line.removeprefix("REFUSING: "))
        if shape in known:
            continue
        groups[(name, shape)].append((ts, source, command, body, line))
    items = []
    for n, ((name, _), hits) in enumerate(sorted(groups.items(), key=lambda kv: (-len(kv[1]), kv[0])), 1):
        hits.sort()
        ts, source, command, body, line = hits[-1]
        items.append({"id": f"U-{n}", "kind": "unregistered", "tool": name, "count": len(hits),
                      "first": hits[0][0], "last": ts, "source": source, "message": line,
                      "command": command[:600], "output_tail": body[-900:]})
    return items


def render(items, sessions, unloaded, stamp):
    reg = [i for i in items if i["kind"] == "register"]
    fnd = [i for i in items if i["kind"] == "finding"]
    unr = [i for i in items if i["kind"] == "unregistered"]
    out = ["# Research runs: register, hand fixes, critic findings and errors", "",
           f"Generated {stamp} by `python3 workplan/2026-12-25-run-audit/collate.py`. Do not edit; re-run.",
           "Full text of every item: `derived/items.jsonl`, keyed on the ids below.", "",
           "## 1. By session", "",
           "| session | problem occurrences | hand-fixed cells | findings sustained (C/H/M/L) | disputed or rejected |",
           "|---|---|---|---|---|"]
    for s in sessions:
        mine = [f for f in fnd if f["session"] == s["session"] and f["verdict"] == "SUSTAINED"]
        sev = Counter(f["severity"] for f in mine)
        out.append(f"| {s['session'].removeprefix('session_')} | {s['occurrences']} | {s['handfixes']} | "
                   f"{sev['CRITICAL']}/{sev['HIGH']}/{sev['MEDIUM']}/{sev['LOW']} | "
                   f"{sum(1 for f in mine if f['disposition'] != 'REPAIRED')} |")
    for title, keep in (("2. Open problems", lambda i: i["status"] == "OPEN"),
                        ("3. Problems closed", lambda i: i["status"] != "OPEN")):
        chosen = [i for i in reg if keep(i)]
        out += ["", f"## {title} ({len(chosen)}), by the tool that raised them", ""]
        by_tool = defaultdict(list)
        for i in chosen:
            by_tool[i["tool"]].append(i)
        for tool, rows in sorted(by_tool.items(), key=lambda kv: -sum(r["occurrences_total"] for r in kv[1])):
            out += [f"### {tool} — {len(rows)} problems, {sum(r['occurrences_total'] for r in rows)} occurrences", ""]
            for r in sorted(rows, key=lambda r: (r["priority"] or "", -r["occurrences_total"], r["id"])):
                extra = "" if r["status"] == "OPEN" else f" [{r['status']}]"
                extra += f" [recurred {r['since_closed']}x after closing]" if r["since_closed"] else ""
                extra += f" [{len(r['handfixes'])} cells by hand]" if r["handfixes"] else ""
                out.append(f"- **{r['id']}** {r['priority']} ×{r['occurrences_total']}{extra} "
                           f"{one_line(r['description'], 240)}")
            out.append("")
    cells = defaultdict(list)
    for r in reg:
        for h in r["handfixes"]:
            if h["session"] >= sessions[0]["session"]:
                cells[(h["table"], h["column"])].append((r["id"], h))
    out += ["## 4. Hand-fixed cells, by table and column", "", "| table.column | cells | problems | one reason given |",
            "|---|---|---|---|"]
    for (table, column), hits in sorted(cells.items(), key=lambda kv: -len(kv[1])):
        ids = sorted({g for g, _ in hits})
        out.append(f"| {table}.{column} | {len(hits)} | {', '.join(ids[:6])}{' …' if len(ids) > 6 else ''} | "
                   f"{one_line(hits[-1][1]['reason'], 160).replace('|', '/')} |")
    out += ["", "## 5. Critic findings that stood or await the owner, by lens", ""]
    by_lens = defaultdict(list)
    for f in fnd:
        by_lens[f["lens"]].append(f)
    for lens, rows in sorted(by_lens.items(), key=lambda kv: -len(kv[1])):
        out += [f"### {lens} — {len(rows)}", ""]
        out += [f"- **{f['id']}** {f['severity'] or f['verdict']} {f['disposition'] or ''} "
                f"{one_line(f['claim'], 170)}" for f in sorted(rows, key=lambda f: f["id"])]
        out.append("")
    out += [f"## 6. Failures in the transcripts that the register does not hold ({len(unr)})", "",
            "Matched by message shape, so a failure worded differently in the register appears here too.", ""]
    out += [f"- **{u['id']}** ×{u['count']} {u['tool']}: {one_line(u['message'], 220)}" for u in unr]
    out += ["", "## 7. Log lines written after the register was last loaded", ""]
    out += [f"- {u['session']}: {u['occurrences']} occurrence(s), {u['handfixes']} hand fix(es)" for u in unloaded] or ["- none"]
    return "\n".join(out) + "\n"


# ---------- edges ----------

def rows(con, sql, *args):
    con.row_factory = sqlite3.Row
    return [dict(r) for r in con.execute(sql, args)]


def read_transcripts(folder, since_date):
    for path in sorted(folder.rglob("*.jsonl")):
        lines = []
        for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
            try:
                lines.append(json.loads(raw))
            except ValueError:
                continue
        first = next((ln.get("timestamp") for ln in lines if ln.get("timestamp")), "")
        if first[:10] >= since_date:
            for name, command, body, ts in transcript_errors(lines):
                yield name, command, body, ts, str(path.relative_to(ROOT))


def unloaded_lines(db_path, folders, loader_session):
    out = []
    with tempfile.TemporaryDirectory() as tmp:
        copy = Path(tmp) / "dry.db"
        shutil.copy(db_path, copy)
        for folder in folders:
            if not any((folder / n).is_file() for n in ("issues.jsonl", "refusals.jsonl", "spot-repairs.jsonl")):
                continue
            got = subprocess.run(
                [sys.executable, str(ROOT / "scripts/db.py"), "load-issues", "--folder", str(folder),
                 "--session", loader_session, "--dry-run"],
                capture_output=True, text=True, env={**os.environ, "GUIDEBOOK_DB_PATH": str(copy)}, check=True)
            d = json.loads(got.stdout)
            if d["occurrences_added"] or d["handfixes_added"] or d.get("problems"):
                out.append({"session": folder.name, "occurrences": d["occurrences_added"],
                            "handfixes": d["handfixes_added"], "problems": d.get("problems", [])})
    return out


def main():
    cfg = json.loads((HERE / "config.json").read_text(encoding="utf-8"))
    sys.path[:0] = [str(ROOT / "scripts"), str(ROOT / "scripts/audit")]
    from refusal_register import signature

    db_path = ROOT / cfg["database"]
    since = cfg["since_session"]
    con = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    gaps = rows(con, "SELECT * FROM gaps WHERE category = ?", cfg["register_category"])
    occurrences = rows(con, "SELECT * FROM gap_occurrences")
    fixes = rows(con, "SELECT * FROM gap_handfixes")
    marks = ",".join("?" * len(cfg["finding_verdicts"]))
    findings = rows(con, "SELECT f.*, p.subject_session FROM adversarial_findings f JOIN adversarial_passes p "
                         f"USING (pass_id) WHERE p.subject_session >= ? AND f.verdict IN ({marks}) "
                         "ORDER BY f.finding_id", since, *cfg["finding_verdicts"])
    con.close()

    known = set()
    for o in occurrences:
        msg = str(o["message"])
        known.add(signature(msg.removeprefix("REFUSING: ")))
        known.add(signature(error_line(msg).removeprefix("REFUSING: ")))
    folders = sorted(p for p in (ROOT / cfg["session_folders"]).glob("session_*") if p.name >= since)
    sessions = [{"session": p.name,
                 "occurrences": sum(1 for o in occurrences if o["occurred_in_session"] == p.name),
                 "handfixes": sum(1 for f in fixes if f["fixed_in_session"] == p.name)} for p in folders]

    items = (register_items(gaps, occurrences, fixes, since) + finding_items(findings)
             + error_items(read_transcripts(ROOT / cfg["transcripts"], cfg["since_date"]), signature, known))
    ids = [i["id"] for i in items]
    assert len(ids) == len(set(ids)), "two items share an id"

    out = HERE / cfg["derived"]
    out.mkdir(exist_ok=True)
    head = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "--short", "HEAD"],
                          capture_output=True, text=True, check=True).stdout.strip()
    stamp = f"{datetime.now(timezone.utc):%Y-%m-%d %H:%M} UTC at commit {head}"
    (out / "items.jsonl").write_text("".join(json.dumps(i, ensure_ascii=False) + "\n" for i in items), encoding="utf-8")
    text = render(items, sessions, unloaded_lines(db_path, folders, folders[-1].name), stamp)
    (out / "register.md").write_text(text, encoding="utf-8")

    missing = [i for i in ids if f"**{i}**" not in text]
    print(f"items {len(items)}: {dict(Counter(i['kind'] for i in items))}")
    print(f"ids missing from register.md: {len(missing)} {missing[:5]}")
    print(f"EXAMINED: {len(occurrences)} occurrences, {len(fixes)} hand fixes, {len(findings)} findings, "
          f"{len(folders)} session folders")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
