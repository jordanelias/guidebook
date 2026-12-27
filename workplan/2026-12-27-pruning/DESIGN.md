# Pruning the database, and the check that keeps it pruned

Design for the owner (instruction of 2026-12-27, `references/project-standards.md`). Sizes and verdicts below
come from trials on copies of `main` at 30a4748 by two subagents; I have not rerun them. [CONFIDENCE: medium]

## The owner's answer (OD-203, 2026-12-27): stop new copying; the old copies stay

Built:

- **The check**, `scripts/audit/copied_text_audit.py`. It compares the database a change produces with the one on
  `main`. A research run meets it before it can write its changes out (`emit_batch_sql.py`), and every pull request
  meets it again. It stops a change that copies into a column more than it newly writes there (from one page of
  bytes up), or that grows the file by more than its new text accounts for. Columns `main` already repeats are
  listed as debts and take more copies without failing.
- **A passed second reading writes no sentence on the figure** (`db.py amend-extraction`). The reader's report names
  the rows it read.
- **One finding is one open question** (`db.py raise-determination-gate`): the same words raised for another lens
  join the entry that holds them.
- **An answer that comes back unchanged keeps its row** and gains only the new links (`assess_cell.py`, migration 184).

The check cannot see reworded copies, a quotation inside a longer text the row does not point to, copied numbers,
who-and-when stamps, or a list written again because its answer changed.

Not built, by the answer above: converting the tables to remove copies already stored (the earlier steps 2 to 4).
