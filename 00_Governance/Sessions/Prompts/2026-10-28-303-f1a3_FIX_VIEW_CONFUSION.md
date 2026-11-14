Fix view confusion F18 to F20: resume Clarity Engine from 00_Governance/NEXT_SESSION.md.

**DONE (marked 14 Nov 2026 by audit 2 part 2, CE-AUDIT2-20261114; evidence: 34d38bf1 (adds showAdminBand, web/app.js:150); PROJECT_MANIFEST.md:260). Do not resume from this file. The live handoff is `00_Governance/NEXT_SESSION.md`.**

Manifest v4.36. Task CE-S303-RELEASE-20261027-f1a3, status REVIEW. Model: Claude Sonnet 5.5, medium.

Objective: make it obvious which view Brad is in, and stop the silent sign-out, then test F1.
Sources: `00_Governance/Reviews/CE-S303-RELEASE-20261027-f1a3/RELEASE_CHECK.md`, section "Second repeat owner trial"; form code in `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/` (`web/app.js`, `web/style.css`, `server.py` lines 174 and 208 for the sign-in cookie, line 273 for the admin-only message).
Work:
1. F19: give Brad's own view a clear, plain visual difference from the client view, for example a band across the top saying it is Brad's Clarity Engine view. Keep it restrained; this is not a brand standard. Client view stays plain.
2. F20: when a tab's screen no longer matches who the form thinks is signed in, say so in plain words and tell Brad to reopen OPEN_FORM.command. Do not loosen the one-sign-in-per-browser safety. Make the "use separate browser profiles" advice easier to see next to "Open <view>".
3. F18 (recommended path, Brad to confirm): keep owner boxes blank so the owner gives their own answers; add one short line in the view setup saying Brad's answers do not appear in the owner's boxes unless he ticks them as shared context, and then only as read-only.
4. Test F1 on a throwaway copy: type a limit in the owner view and see "You wrote a limit...". Check Back to top in the owner view.
Approvals: F1 to F20 wait for Brad. Release, client-run delivery, account instruction text and publication are not approved. B1, B2 and T7 wait for Brad. Start only after Brad confirms the recommended path.
Constraints: never touch Brad's .local records; made-up details only; keep originals with hashes under `revisions/CE-S303-RELEASE-20261027-f1a3/`; plain wording.
Output: a "View confusion fixes" section in RELEASE_CHECK.md.
Checks: `node --check web/app.js`; private Python `.venv/bin/python -m unittest discover -p "test_*.py"` from the form folder (plain python3 lacks reportlab, PIL and pypdf); save and retention checks; browser check on a throwaway copy.
Next action: Brad confirms the recommended path. Approval gate: Brad approves or rejects F1 to F20 after a short repeat on his Mac.
Recommended next-session model: Claude Sonnet 5.5. Reasoning level: medium. Reason: two small screen changes, one line of wording and a browser check.
