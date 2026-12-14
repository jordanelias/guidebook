#!/usr/bin/env bash
# Before a question is put to the owner through the question tool: say to look it up first. Does not block.
printf '%s\n' '{"hookSpecificOutput":{"hookEventName":"PreToolUse","additionalContext":"Before asking the owner: look this question up in governance/owner-rulings-guide.md (section 2 by type, section 4 worked cases) with governance/glossary.md. If a ruling settles it, apply it and cite it instead of asking. If not, ask once, numbered with the next OD-n, framed by what it changes in the book."}}'
