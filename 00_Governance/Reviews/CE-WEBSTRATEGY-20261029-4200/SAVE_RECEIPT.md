# Save receipt: website strategy

In plain words: the website strategy, its diagrams and the session records are saved to the private GitHub repository on their own branch. Nothing was merged.

- Policy: `00_Governance/CE-130_ROUTINE_SAVING_POLICY.md` (D-SAVE-130-3f82). Saver: Claude. Brad said yes to the save in chat on 29 October 2026.
- Repository: Clarity-EngineAI/Clarity-Engine-SMB-Strategies (private, checked with `gh repo view`).
- Branch: `claude/website-strategy-20261029-4200`, cut from `claude/step5-connect-302` at 2b775249. Not merged. No pull request opened.
- Content commit: cf37a9be9cff0e39edd7e0d50bcc36f02cc5e599. Remote tip matched by a fresh clone at 2026-10-29T06:30:11Z.
- Included (10 explicit paths): WEBSITE_STRATEGY.md; WEBSITE_STRATEGY_DIAGRAMS.html (fonts removed); STRATEGY_READY checkpoint; REVIEW_AND_NEXT prompt; the S337-end checkpoint and prompt; Website_v8_2_First_Screen_Copy/README.md; PROJECT_MANIFEST.md; NEXT_SESSION.md; NEXT_SESSION_MANIFEST.md.
- Restore check: a fresh clone of the branch into a separate folder matched all 10 files by SHA-256 against the isolated worktree, and the 9 unchanged files also matched the working folder. The diagrams file differs from the local copy by design.
- Excluded on purpose: the licensed PP Frama and PP Neue Montreal fonts embedded in the local and published diagrams page (they stay on this Mac, as `assets/brand-fonts/.gitignore` already says). The saved diagrams copy falls back to the system font.
- Not in this save: all other uncommitted and untracked files in the working folder (for example Website_Mockup_v3 edits, older governance files, `.mcp.json`). Their off-device recovery is unverified.
- Shared records: the three manifest files also carry the S338 palette-test and image-prompt entries that other sessions left uncommitted. They were reviewed as records and saved with this group.
- Lock: `.git/clarity-engine-save.lock` was absent at start, claimed by this session, released after this receipt.
- Limits: a scoped remote save is not a complete backup. The published Artifact link is a separate private page.
