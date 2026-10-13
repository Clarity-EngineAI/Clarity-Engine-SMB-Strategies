# Clarity Engine separate client record operations

Internal operating evidence and proposed manual method. CE-GUIDED-142 v1.0 Review, 13 October 2026. Delivery decision approved; real-client use and storage controls remain separate gates. No new launcher or application code was created.

## What identifies a record

A database is a saved file containing the client's answers and related records. This app uses one SQLite database file per managed business record. Its exact file path identifies the record. A browser tab, business name, port number or copied launcher does not create a separate record.

Checked current routes:

| Route | Actual saved file relative to the app folder | Behaviour |
|---|---|---|
| OPEN_FORM.command / START_WALKTHROUGH.command | .local/privacy-review.sqlite3 | Reopens the fixed populated review record on 8772. |
| START_LOCAL.command | .local/privacy-blank.sqlite3 | Reopens the fixed blank-mode record on 8773, including any previously saved answers. It is not a new-client action. |
| Existing server.py with explicit --data | Exactly the chosen file | Creates revision 0 if that file does not exist, otherwise reopens its saved content. |

launch.py can copy earlier design records when its fixed destination is absent. Do not use its blank mode as a clean-client guarantee. Copying the whole application folder may copy answers, keys and history. Do not clone populated runtime folders or rename an old client's record for a new client.

## Supported manual method for review

This uses existing functionality. It needs a technical helper until a simpler client selection route is separately scoped and reviewed. Do not create real client files before intended use and handling arrangements are cleared.

1. In the protected client area chosen by Brad, assign a non-identifying client code. Record the exact client folder, database file, output folder, service port and session reference in the private client register. Do not put actual client paths or keys in this master repository. For a new client, confirm the database path does not already exist. For a returning client, select the existing file and verify its saved business/version. Never overwrite a file to make it blank.
2. Confirm the computer has the existing Python runtime and that the chosen local address is free. The app defaults to port 8765; it accepts a different port. Do not reuse an occupied port or run two services against the same database. The existing review services on 8772/8773 must remain undisturbed.
3. The helper starts the existing server with an explicit absolute data path and --open. The pattern below is for an authorised terminal session, after replacing both placeholders. PYTHON is the already available runtime, not an installation instruction. CLIENT_FILE is a new empty path for creation or the exact existing path for reopening. PORT is a checked free number.

```text
PYTHON "/Users/admin/Developer/____Clarity Engine Business Setup/02_Discovery/Review/CE-S137-LOCALBUILD-20261013-f8c1/server.py" --data "CLIENT_FILE" --port PORT --open
```

4. Keep its terminal/service running while using the form. Check the intended database path before screen sharing. The form opens an authenticated managed view; the access link contains a private key. Do not paste or screen-share it. The service's health record identifier is a hash of the selected path, useful to a helper checking the destination without showing answers.
5. On first opening, set that client's actual handling terms. New databases do not inherit approved terms. Agree choices before discovery answers. Once authorised, enter the business name, save and verify it against the private register. On every later reopening, repeat the identity/version check before editing.
6. Save and confirm the version before stopping the dedicated service with Control-C in its terminal. To resume, use exactly the same command and data file, with --open. Restarting creates a fresh managed access key, so use the new opening route. Do not use a saved old admin link or the fixed review launcher. Preserve assigned links privately; their assignment records remain in that client's database, but access still requires the local service at the recorded address.
7. If a service fails or a save conflicts, keep the tab and saved files. Preserve incoming changes, compare them with the current version and apply only specific checked corrections. Do not force an overwrite or start another copy against the same file.

The separate-data-file behaviour was checked with two invented businesses and stopped/reopened services, through the existing application functions. A native terminal-to-browser --open launch and Brad's real screen-share operating sequence were not exercised. This is a supported technical route, not a finished beginner client chooser.

## Recovery and history

The database keeps answer revisions, exact acceptance receipts, settings/handling terms, staff/owner assignments, returns and conflicts. Save managed recovery copy downloads only the latest managed answer object. Its JSON file does not contain those other tables or the complete history. Restore/import adds answers to the currently open record and removes permission answers. It does not create/select a client database. Always check the destination first; never import one client's recovery file into another client's record.

For full recovery, propose a consistent copy of the complete client database in an agreed protected recovery location, with an actual restore test including history, terms and staff returns. A qualified helper can use SQLite's backup operation or a verified copy after the dedicated service is safely stopped. Do not copy an actively changing database casually. Private key handling, output copies, encryption, backup location, retention and return/disposal coverage need Brad's separate agreement. No client backup destination, copy, deletion or access setting was implemented here.
