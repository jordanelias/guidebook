# H. Review of the code merged in #289, with a shorter look at #284 and #285

Written 2026-12-24 by an independent reviewer. Everything below was run on scratch copies of `data/guidebook.db` and in a
private clone at `10b33f7`; the repository's database was not written (sha256 the same before and after). In the commands,
`$DB` is a scratch copy and `S` a scratch session. The diffs were applied together in the clone and tested there.

## What holds

- **The three runs by hand read right.** Germany in German is off the jurisdiction list (31 of 32 left). Run 2's two topics are done in German
  (1327 of 1330 left; the third was done earlier). Run 3's unit (ramp gradient, DE/DEU) is `open`: 10 counted searches, unread leads,
  GAP-711 unaddressed, no run of three that found nothing.
- **Next item:** Canada in French, then the EU in French. That follows the documented order (group, then the language with fewest topics done).
- **The queue does not stick.** 90 simulated runs with every search answered, and 90 with 35 percent of searches failing: it alternated
  jurisdiction and topics, offered nothing done a second time, and offered no failed item more than twice in the 90.
- **Economics:** no economics or grant topic is offered, no source is filed under one, no parameter is a cost.
- **The backlog moves.** An adjudicated phrase leaves (tried with `DEFERRED`); a source marked `no-full-text` leaves.
- **WebSearch capture works end to end.** Run on the response shape found in committed transcripts: the list is saved, `log-search` accepts it with the
  right count and refuses a wrong count or another query, `amend-search` refuses the same, and after its results were screened the
  search counted towards the stopping rule (10 to 11). An empty list, a text error and a malformed list are each handled. **Not tested:** the hook on a live WebSearch call.
- `worklist` refuses `--limit 0` and an inactive parameter. `load-issues` twice adds nothing.
- The faster `normalise_quote` of #284 gave the same result as the old one on 300,000 random strings.
- The query in step 7 of research-run.md names run 3's repair migration. Step 0's pull request half listed #297's migrations; its branch half
  finished with no line, but took over two minutes in a new clone.
- **Tests, unmodified code:** issue_register 24/24, saturation 66/66, db_amend_writers 410/410, record_command_session 31/31, run_pipeline_refusals
  633 cases passed with 3 skipped for want of a fixture, scan_contract 238/238.

## Must fix before run 4

### H1. A topic's search that names a country finishes that country's jurisdiction item

Run 4 itself is not harmed; the topics run after it is. It is listed here because the fix also changes what run 4 is told to do.

```
log-search --slug mobility-built-environment --language FR --jurisdiction CAN --target-evidence-type co1 ... --results-found 9
log-search --slug mobility-built-environment --language FR --jurisdiction CAN --target-evidence-type co2 ... --absence-class wrong_index
log-search --slug jurisdiction-matrix-accessibility-standards --language FR --jurisdiction CAN --target-evidence-type code ...
next-run   ->  jurisdictions 31 of 32   (right: co2 is still owed)
# a LATER session, on a topic:
log-search --session session_2026-12-24-later --slug wayfinding-global-south --language FR --jurisdiction CAN --target-evidence-type co2 ...
next-run   ->  jurisdictions 30 of 32   (wrong: Canada's occupational therapy bodies were never sought)
```

**Consequence.** Once a jurisdiction's standards search is logged, any later `co1` or `co2` search naming the country clears what it owes. The queue makes
this likely: after a partly failed jurisdiction it sends the next run to topics in the same language, and run 2 named DEU on every topic
search. The country then never comes back, and its disabled people's organisations read as covered. The function's own text says a search for one
parameter does not cover a country, but the code holds that only for earlier searches.

**Fix.** The session that began the jurisdiction counts as now; a later one counts only under the jurisdiction slug.

```diff
@@ -2060,5 +2066,5 @@ def next_run(contract: dict = None) -> dict:
     one has been done once; a parameter unit (`worklist`) only after that. A search counts when it ran (_SEARCH_RAN) and
     was planned. A jurisdiction's searches count from the session that first searched its instruments under the configured
-    slug, and from any later one: an earlier search for one parameter that named the country did not cover the country.
+    slug; a later one finishes it under that slug, since a topic's or a parameter's search that names the country does not cover it.
 
     Nothing holds the queue up: an item whose every owed kind of search was logged and failed (deferred, or classed as a
@@ -2101,5 +2107,5 @@ def next_run(contract: dict = None) -> dict:
             by_topic.setdefault((r["slug"], r["lang"]), []).append(row)
             first, run = begun.get((r["jur"], r["lang"]), (None, None))
-            if first and (r["exec_id"] >= first or r["run"] == run) and (
+            if first and (r["run"] == run or r["exec_id"] >= first and r["slug"] == cfg["jurisdiction_slug"]) and (
                     r["stratum"] not in cfg["jurisdiction_strata"][-1] or instruments(r)):
                 by_jur.setdefault((r["jur"], r["lang"]), []).append(row)
```

```diff
diff --git a/.claude/commands/research-run.md b/.claude/commands/research-run.md
index 23375de9..2e9a7ea9 100644
--- a/.claude/commands/research-run.md
+++ b/.claude/commands/research-run.md
@@ -39,5 +39,5 @@ hours is taken for abandoned. Read `db.py issues --open`, so that a problem met
   serves; then its standards and codes (`code`, `national_fw`) **under the slug `jurisdiction-matrix-accessibility-standards`**. All name the
   jurisdiction. Log the search for standards even if the run must stop early: from that session on, the queue counts what was searched for the
-  jurisdiction, and a later run does only what strata_owed still names.
+  jurisdiction, and a later run does only what strata_owed still names, logging each of those searches (`co1`, `co2` too) under that same slug.
 - **A topic:** one search at least of each kind in strata_owed, under the topic's slug.
 - **A parameter unit:** offered only when everything has been covered once; `db.py worklist` gives its next search.
diff --git a/scripts/tests/test_saturation.py b/scripts/tests/test_saturation.py
index 99fbda75..534147dc 100644
--- a/scripts/tests/test_saturation.py
+++ b/scripts/tests/test_saturation.py
@@ -700,5 +700,7 @@ ran("mobility-built-environment", "co2", L, J, "session_2026-01-02-jur", deferre
 ran("mobility-built-environment", "co2", other, J, "session_2026-01-02-jur")
 record("Q03", "a refused search, and one in another language, leave the jurisdiction owed", owed() == ALL_OWED)
-ran("mobility-built-environment", "co2", L, J, "session_2026-01-03-resumed")
+ran("mobility-built-environment", "co2", L, J, "session_2026-01-02-topic")
+record("Q03a", "a later topic's search that names the country does not finish the country", owed() == ALL_OWED)
+ran(JSLUG, "co2", L, J, "session_2026-01-03-resumed")
 record("Q03b", "a jurisdiction begun in one session is finished by another that runs only what was still owed",
        owed_strata == ["co2"] and owed() == ALL_OWED - 1, owed_strata)
```

test_saturation passes 67/67 with it, Q03a being new. Q03b changes because it asserted the old behaviour.

## Can wait

### H2. Two different problems with short messages become one register row, and a hand fix lands under the wrong one (#284)

`issues.jsonl` held `norm site blocks` (standard.no, "HTTP 403") and `wrong page render` (page_image.py, "HTTP 500"), with two hand fixes under the second key.

```
load-issues --folder scratchpad/$S --session $S ; issues --match "norm site"
3x  GAP-757  OPEN P3  sessions 1, ... hand fixes 2
      standard.no: HTTP 403
```

**Consequence.** With numbers removed both messages read "HTTP <N>", and that outranks the key the run gave. The page-render problem gets no row of its own,
and its hand fixes show as fixes of the blocked site, which is the tie step 7b relies on. The live register has one such merge: GAP-654 holds `pubmed-connector-not-witnessed` and `witness-check-one-sided-unescape`, whose messages are the same long sentence. The fix below does not separate that kind, since the message itself does not tell them apart.
**Fix.** A message whose shape is under 40 characters is matched together with its tool. The threshold is my choice. Result: two rows, the fixes under the right one; 24/24.

```diff
@@ -348,5 +348,8 @@ def load_issues(folder, session: str, dry_run: bool = False) -> dict:
     def shape(message, tool):
         message = re.sub(r"^REFUSING: ", "", str(message))
-        return f"{tool}: {message}" if re.match(r"\w+(Error|Exception)\b", message) else rr.signature(message)
+        text = rr.signature(message)
+        if re.match(r"\w+(Error|Exception)\b", message):
+            return f"{tool}: {message}"
+        return text if len(text) >= 40 else f"{tool}: {text}"      # 'HTTP <N>' alone names no problem: its tool does
 
     def when(ts):      # one form, so that a time sorts against gaps.resolved_at; None when it is not a time
```

### H3. `issues --open` hides a problem that was closed as fixed and has come back (#284)

`issues --gap-id GAP-478` prints `10x GAP-478 CLOSED-FIXED ... 1 since it was closed`; `issues --open | grep -c "GAP-478 "` prints 0.

**Consequence.** Step 1 tells a run to read only `issues --open`, so a fix that did not hold is met as new. **Fix** (rows closed as invalid, which are correct refusals, stay hidden):

```diff
@@ -441,5 +444,6 @@ def print_issues(match: str = None, open_only: bool = False, gap_id: str = None)
     with connect(readonly=True) as conn:
         rows = conn.execute(
-            "SELECT * FROM v_issue_register r WHERE (? IS NULL OR gap_id = ?) AND (NOT ? OR " + _OPEN_GAP + ") "
+            "SELECT * FROM v_issue_register r WHERE (? IS NULL OR gap_id = ?) AND (NOT ? OR " + _OPEN_GAP
+            + " OR (status = 'CLOSED-FIXED' AND since_closed > 0)) "
             "AND (? IS NULL OR instr(lower(description), lower(?)) > 0 OR EXISTS (SELECT 1 FROM gap_occurrences o "
             "WHERE o.gap_id = r.gap_id AND instr(lower(COALESCE(o.tool, '') || ' ' || o.issue_key), lower(?)) > 0)) "
```

### H4. A finding can be marked REPAIRED by a migration older than the finding (not introduced by #284)

```
dispose-adversarial-finding --finding-id 440 --disposition REPAIRED --ref scripts/migrations/data_20260812205308_2026-08-12-baseline-and-retirements.sql
-> accepted; finding 440 was raised 2026-12-23 06:21   (its disposition was emptied on the scratch copy for this test)
```

**Consequence.** An unrepaired finding reads as repaired, a disposition cannot be changed afterwards, and step 7 sends the next critic to the wrong migration.
**Fix.** The old file is then refused and the real one accepted:

```diff
@@ -7061,5 +7070,5 @@ def dispose_adversarial_finding(finding_id: int, disposition: str, ref: str, ses
     with connect(dry_run) as conn:
         row = conn.execute(
-            "SELECT finding_id, verdict, disposition FROM adversarial_findings "
+            "SELECT finding_id, verdict, disposition, created_at FROM adversarial_findings "
             "WHERE finding_id=?", [finding_id]).fetchone()
         if row is None:
@@ -7088,4 +7097,7 @@ def dispose_adversarial_finding(finding_id: int, disposition: str, ref: str, ses
                     f"existing file under scripts/migrations/ matching "
                     f"migrate_db.DATA_PATTERN; got {ref!r}.")
+            if re.search(r"\d{12}", Path(ref).name)[0] < re.sub(r"\D", "", row["created_at"])[:12]:
+                raise Refusal(f"finding {finding_id}: {ref} is older than the finding ({row['created_at']}), so it cannot "
+                              f"have repaired it. Name the migration that carries the repair.")
         elif disposition == "OWNER-RULED":
             m = dbcore.LEDGER_REF_RE.match(ref or "")
```

### H5. Retyping a source to `grey` leaves its flag at 0 and says nothing

`amend-source --ref-id REF-01104 --field evidence_type --replacement grey` leaves `('grey', grey_flag 0, grey_reason None)`. The new `grey_flag` code calls that state a contradiction when it is reached
from the other side, and no check I found reads the flag.

**Consequence.** A regrade under OD-172 can leave a grey source unflagged and without its reason. **Fix.** The verb says what is still owed. (Refusing instead broke 8 assertions of
test_db_amend_writers, so I dropped that; this version passes 410/410.)

```diff
@@ -8392,4 +8404,7 @@ def amend_source(ref_id: str, field: str, replacement: str, reason: str,
         if retype is not None:
             out.update(retype["out"])
+            if replacement == "grey" and not conn.execute("SELECT grey_flag FROM evidence_sources WHERE ref_id=?",
+                                                          [ref_id]).fetchone()[0]:
+                out["still_owed"] = "grey_flag is 0 on a grey source: amend --field grey_reason, then --field grey_flag 1"
         return out
```

### H6. `correct-cell` files a search under a merged topic (#284)

`correct-cell --table search_executions --row 377 --set slug=hearing-impairment-built-environment ...` is accepted; that topic is MERGED, and `log-search` has a refusal for the same slug.

**Consequence.** Small: `next-run` follows the merge, but a reader that goes by the topic name misses the search. **Fix:**

```diff
@@ -524,4 +528,6 @@ def correct_cell(table: str, row_key: str, sets: dict, reason: str, session: str
                           f"Nothing was written.")
         if table == "search_executions":
+            if sets.get("slug"):
+                _check_slug_filable(conn, sets["slug"])
             if "slug" in sets and conn.execute("SELECT 1 FROM search_candidates WHERE exec_id=? AND found_under_slug IS NOT ?",
                                                (row_key, sets["slug"])).fetchone():
```

### H7. 26 unread leads are listed nowhere by `next-run`

Of 230 leads waiting (`PENDING-VERIFICATION` or `REHOME`), 204 are listed under a topic and 26 have none, 16 of them from research-run-3-lrv-contrast.

**Consequence.** PLAN section 5 says a lead is listed with its topic. These have no topic, so no coverage run sees them. **Fix.** Print their ids:

```diff
@@ -2119,4 +2125,6 @@ def next_run(contract: dict = None) -> dict:
                              ).fetchall()
         backlog = _backlog(conn)
+        homeless = [r[0] for r in conn.execute("SELECT candidate_id FROM search_candidates WHERE disposition = 'PENDING-VERIFICATION' "
+                                               "AND COALESCE(suggested_slug, found_under_slug) IS NULL ORDER BY 1")]
     done_in, topics_owed, last_topic = {s["language"]: 0 for s in scope}, [], 0
     for lang in done_in:
@@ -2158,4 +2166,5 @@ def next_run(contract: dict = None) -> dict:
             "if_blocked": items[spare:2 * spare], "given_up": given_up, "run_size": size,
             "left": {"backlog": {w: sum(b["why"] == w for b in backlog) for w in dict.fromkeys(b["why"] for b in backlog)},
+                     "leads_without_topic": homeless,
                      "jurisdictions": f"{n_jur} of {len(primary)}",
                      "topics": f"{n_top} of {len(topics) * len(done_in)}"}}
```

## Gates changed in #284 and #285: could one now pass that should fail?

- `research_batch_dod.py` R12 always passes. It says NOT TESTED, by the owner's instruction on economics.
- `research_protocol_audit.py` no longer counts a source with no admitting search. It still names them, and R17 (whose test for it, G03, passes) fails a new one. Its population check now
  covers tiers 1 to 3 only; a verified source with no tier would escape it, and there is none.
- `research_priority` through the older two-letter codes (#285): its test holds each country to its own group.
- I found no other weakened check. I read these diffs and ran their tests; I did not try to break every branch.

## State of the fixes

All the diffs above sit together in the clone. After the last edit I re-ran test_saturation (67/67) and test_issue_register (24/24).
test_db_amend_writers (410/410) ran before H7 and the text changes of H1 were added. test_run_pipeline_refusals (633 passed) ran before H7 and with an earlier version of H5.
Run the four again when applying them.
