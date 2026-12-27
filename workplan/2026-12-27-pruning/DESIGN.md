# Pruning the database, and the check that keeps it pruned

Design for the owner (instruction of 2026-12-27, `references/project-standards.md`). Sizes and verdicts below
come from trials on copies of `main` at 30a4748 by two subagents; I have not rerun them. [CONFIDENCE: medium]

## The check

One script compares the database a change produces with the one on `main`. A research run meets it before it can
write its changes out, and every pull request meets it again.

It stops a change when:

1. **Copied text:** what the change writes is mostly text the database already holds (in the same column, or in
   the record it points to).
2. **Rewritten lists:** a new answer repeats more of the old answer's list than it changes.
3. **Growth:** the file grows far more than the new text in it accounts for.

Nobody types a limit: each is taken from `main` or from the file's own page size. Where `main` already breaks a
rule, the check lists that as a debt and does not fail; each piece of pruning removes its own debts.

| Tried on | Result |
|---|---|
| `main` against itself | passes |
| Research run 37 | **fails**: one notes field 66 KB copied against 30 KB new; also a second, smaller field |
| Value session 4 | passes, with debts listed (2,237 list rows rewritten, 28 different) |
| Planted copies (a repeated sentence, a parent's value under another name, a useless index) | fails each |

It cannot see reworded copies, a quotation inside a longer text the row does not point to, copied numbers, or
whether new text is worth keeping.

## The pruning, in order

| Step | What | Saves |
|---|---|---|
| 1 | Explanations in each answer's list stored once (built; being attacked) | 92 to 74 MB |
| 2 | Repeated notes and the second field run 37 failed on, then switch the check on as blocking | part of step 3's total |
| 3 | Repeated labels, dates, reasons and quotations pointed to instead of copied | to about 50 MB |
| 4 | Stop rewriting a whole list when an answer is redone; hold each link once | about 1.6 MB, and most future growth of the lists |

Nothing is deleted by steps 1 to 4, and every original value can still be read back.

**Reasonable size: about 50 MB today** (32 MB of text, 8 MB of indexes, the rest numbers, row overhead and
unfilled page space), growing with what is read.

Pruning does not shrink downloads of the repository's history much: the database compresses almost as well
either way.

## Still to settle before building step 4

Redoing an answer copies its list because any change to the figures marks the answer out of date, and the old
record is reused only if nothing at all differs. Letting it be reused when links were only added needs links that
can carry their own date; a later schema change can add that, so step 1 does not wait on it.
