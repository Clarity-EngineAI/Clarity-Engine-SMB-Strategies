# Clarity Engine: start the next research session

1. **Do this:** Open the research working folder in Claude Code: `/Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business`.
1. **Do this:** Ask the current assistant for the exact next task prompt, including its full file path. For the present handover, paste:

```text
Review the research checkers: read /Users/admin/Developer/____Clarity Engine Business Setup/.claude/worktrees/chatgpt-business/13_Research_Programme/Prompts/S02_review-the-checkers.md and do exactly what it says.
```

1. **Check this:** Claude says it is doing S02, reviewing the two research checkers, and that S01 is Done. If it talks about the old training samples, stop it and repeat the exact task-file instruction.
1. **Expected result:** Claude follows S02 and saves its review in the places that prompt permits. S01 is not treated as PASS merely because it is Done.

For later sessions, use the next eligible row in the [research queue](../../13_Research_Programme/STATUS.md). Do not keep reusing the S02 instruction once S02 is finished. If a row is already Running, check who owns it before starting another chat.

The older work remains available. A fresh folder is only a proposal; nothing has been moved or deleted. [Read the boundary and recommendation](../../13_Research_Programme/SESSION_ROUTING.md).

[Back to main menu](../../USER_GUIDE.md)
