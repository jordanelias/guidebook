# Pruning the database, and the check that keeps it pruned

Design for the owner (instruction of 2026-12-27, `references/project-standards.md`). Sizes and verdicts below
come from trials on copies of `main` at 30a4748 by two subagents; I have not rerun them. [CONFIDENCE: medium]

## The owner's answer (OD-203, 2026-12-27): stop new copying; the old copies stay

Built:

- **The check**, `scripts/audit/copied_text_audit.py`. It compares the database a change produces with the one on
  `main`. A research run meets it before it can write its changes out (`emit_batch_sql.py`), and every pull request
  meets it again. It stops a change that writes into a column more copied text than new text, from the size set in
  `ALLOWED` up. Columns `main` already repeats past that size are listed as debts and take more copies without
  failing.
- **A passed second reading writes no sentence on the figure** (`db.py amend-extraction`). The reader's report names
  the rows it read.
- **An answer that comes back unchanged keeps its row** and gains only the new links (`assess_cell.py`, migration 184).

**What still grows.** Columns that already repeat keep repeating, mainly the reason written on each link from a
figure to a group of disabled people, and the translation review notes. Stopping those needs a table that holds each
reason once. The check also sees only exact copies: a changed word or number passes, as do repeated link rows and a
list written again because its answer changed.

**Dropped after an independent critic's trials.** Folding the same open question into one row would have narrowed the
answers the question flags. A rule on the size of the file failed ordinary work that wrote no text.

**Tried.** On the past changes to the database, with the passed-reading sentences left out: the latest runs and value
sessions pass. With those sentences in, research runs 28 to 31, 35 and 37 fail.

Not built, by the answer above: converting the tables to remove copies already stored (the earlier steps 2 to 4).
