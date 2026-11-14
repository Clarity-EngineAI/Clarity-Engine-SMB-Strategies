# Clarity Engine current guided delivery route

13 October 2026: Brad selected guided sessions on his own computer, in person or by screen sharing. [Guided-session guide](revisions/CE-S142-GUIDED-20261013-4e71/GUIDE_REVIEW.md), [separate-client record operations](revisions/CE-S142-GUIDED-20261013-4e71/CLIENT_RECORD_OPERATIONS_REVIEW.md) and [decision/gates](revisions/CE-S142-GUIDED-20261013-4e71/DECISION.md). Documentation and existing form wording remain Review; real-client use is a separate gate. Current launchers reopen fixed review files, not a new record for each client. Do not copy launchers or populated runtime folders to create client records. Earlier fixed-record opening instructions below remain applicable to their review records only.

# Current Clarity Engine form | v1.3 REVIEW

13 October 2026: Getting started guide, support address and Open form reconnection correction. Current review `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-S140-GETTINGSTARTED-20261013-b9d4/REVIEW.md`. Save any current edits before normal reopening. Main runtime/records unchanged; previous content below is historical where this correction applies.

# Current Clarity Engine form | v1.2 REVIEW

13 October 2026: privacy-first opening and acceptance corrections completed under D-PRIVACY-139-a7c2. Current review: `02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/revisions/CE-S139-PRIVACY-20261013-a7c2/REVIEW.md`. Open OPEN_FORM.command; new copied saved record on port 8772, separate empty route 8773. Original runtime/answers preserved. The agent did not accept terms on Brad’s behalf. The open local review subsequently recorded acceptance at revision 4; this is not master approval. Next: Brad reviews opening/policies/questions. New wording remains Review; confidential-client storage/recovery/deletion checks and release are unresolved. Earlier instructions below are historical where this revision changes them.

# Clarity Engine business discovery

Double-click OPEN_FORM.command in Finder to open the form. It starts the form on this computer and opens the current access link. Double-click it again to return to saved answers. Once the form has opened, the launcher window can close. If it will not open, read START_HERE.html or email Brad at brad@clarityengine.co.nz. Say what you opened and what appeared; leave out passwords, access links and private answers.

START_WALKTHROUGH.command opens the same separate populated record. START_LOCAL.command opens a separate empty form. These revised launchers preserve all earlier S137 walkthrough and blank records.

1. Read the information-use details and make each choice separately. The empty managed form needs its actual terms set first with Save proposed terms. Permission to review is separate from permission to change tools or business records.
2. Start with the business, experience, people and existing tools. Answer what you know; leave unknown answers for later.
3. Use the section list, or the section selector on a narrow screen. Continue saves changed answers before moving. Use Save answers before closing the tab.
4. Add shared people, tools and materials once. Reuse them in each relevant workflow. Record actual tasks, checks, approvals and handovers; display order does not create a connection.
5. Prepare reports and diagrams from a saved version. After changing answers, regenerate outputs before relying on them. Earlier versions are kept.
6. Assigned views contain only the specifically assigned questions/workflows/context. Reopen their latest assigned access link in a separate browser/profile. Returns remain separate until reviewed; downloads start off. The managed launcher is for the local Clarity Engine reviewer.

Nothing is sent automatically. This computer must be running; links cannot be opened from another device. Recovery copies and access links need a protected location. Runtime files/keys stay in .local/ and are excluded from GitHub. Local bearer links are not identity verification or a remote client service. Previously downloaded files/screenshots cannot be recalled.

The existing Python runtime is used; no installation is automatic. PDF/PNG require the existing bundled rendering tools and licensed Liberation Sans font. The local logo retains its original bytes and proportions; its binary is excluded from Git saving while exact redistribution rights remain unresolved. A source-only restore needs that local artwork for the logo.

[Internal review and checks](REVIEW.md). [Original implementation scope](Background/APPROVALS.md). [Current correction scope](revisions/CE-S138-FORMREVIEW-20261013-d4b7/AUTHORITY.md). Client use, adoption, remote hosting and publication remain separate decisions.

## Running the tests

Run the Python tests from this folder with the form's private Python, not the Mac's built-in one (that one lacks the PDF and image libraries, so 5 tests fail for the wrong reason):

```
.venv/bin/python -m unittest discover -p "test_*.py"
```

## Setting up a new Mac or a new worktree

1. Make sure the main Clarity Engine folder is on the same computer and holds the brand fonts (`01_Brand_System/Current/fonts/`), `web/assets/clarity-engine-logo.png` and `.local/design-blank.sqlite3`. None of the three is saved to git.
2. Double-click SET_UP_PYTHON.command (needs the internet once). In a worktree it copies the three items from the main folder by itself.
3. If it ends with "Setup is NOT finished", it lists what is missing and where to copy it from. Do that, then run it again.
4. Run the tests with the command above. All 261 should pass.

A Mac with no main folder and no brand fonts can use the free Liberation Sans font instead: set `CE_FONT_SOURCE` to a folder holding `LiberationSans-Regular.ttf`, `LiberationSans-Bold.ttf` and `LICENSE_LIBERATION`. The logo and the blank database still have to come from the main folder.
