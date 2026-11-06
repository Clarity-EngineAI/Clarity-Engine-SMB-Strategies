# Fictional transcript mapping review

ID: CE-005-TEXT-TRIAL-029. Version: 0.1. Status: Review.
Date: 9 October 2026, Pacific/Auckland. Authority: Brad's current fictional transcript-mapping request, D38, within the D37 short test. Master approval: NOT CONFIRMED.
Purpose: Check whether the six interview answers can be found in a transcript without reliable speaker labels. This is fictional test evidence, not the real Clarity Engine business profile.

## What was collected

Business name: Clarity Engine, as stated in the fictional interview. Interview date: 9 October 2026. Brad Friis is named as interviewer; “Clarity Engine” is named as responder. The transcript labels the entire passage “Unknown 0:01”. Actual turns cannot be verified from that label. Business owner/account holder is not established.

| Question | Existing reference | Result | What needs checking |
|---|---|---|---|
| Business activity | CE-Q01-01 | Answer present | AI setup for small to medium Auckland businesses |
| AI experience | CE-Q01-06 | Needs review | “Chat Claude”; email tidying, reports and questions about financial spreadsheets |
| People | CE-Q02-01 | Answer present | “Myself”, office administrator and sales team described as three people; no individual identities or account permissions established |
| Tools | CE-Q03-01 | Needs review | “ChatGPT Zero, Asana CRM”; Outlook email/calendar, some staff using Gmail/Google Calendar, Excel for financials |
| Information to protect | CE-Q04-04 | Needs review | “Client and buy prices”; supplier contracts; respondent unsure about AI security and what to include/exclude |
| Slow or repeated work | CE-Q10-01 | Answer present | Moving between customer emails, meetings and meeting outcomes, then creating team action lists |

The JSON record and review document retain the answer wording rather than silently correcting it. Notes ask whether “Chat Claude” means Claude, what “ChatGPT Zero” means, whether Asana is the CRM or separate, and what “client and buy prices” means. Xero is a possible interpretation of “Zero”, not a confirmed tool. Client/selling prices and purchase prices are possible interpretations, not adopted answers.

Question wording and numbers allow mapping without identifying every speaker. Q1 is unnumbered; Q5 puts “Question five” after the question. Both still map. Q6 ends at “for the team to deliver.” The following passage about recording a fake interview is Brad's test explanation, not another business answer. No words from that explanation are included in the mapped answers.

## Source and output

- SOURCE_TRANSCRIPT.txt: original supplied transcript and test explanation, unchanged.
- MAPPED_RECORD.json: six answers with exact source quotes. Route is “example” because this is a fictional fixture, not an automated audio run. Source speaker stays Unknown; individual start/end times are null. The lone 0:01 label is not assigned to every answer.
- Client review: 02_Discovery/Client-facing/Interview_Test/FICTIONAL_TRANSCRIPT_REVIEW_2026-10-09-29.html. Produced using the existing shared renderReview function, with the existing brand mark, six separate correction fields, original answers and clarification flags. Fictional label visible. No raw transcript/source evidence in this customer-style copy. Reviewer/name/acknowledgement blank. No new app capture route or source-code change.

## Do this next

1. Read the six answers. Check the three flagged answer areas, including the tool names and protected-price wording.
2. Write each correction beside the answer. Leave the original wording in place.
3. Select Save and return, then reopen the downloaded file.
4. Check that the original answers and added notes are both present. Tell Clarity Engine what happened or provide the returned file through the agreed local process.

Expected result: one review file with all six original answers and the corrections beside them. If saving or reopening fails, record the device/browser and the point where it failed before expanding the test. This review does not give permission to change accounts or tools.

## Proposed lesson, not adopted standard

Brad reports that he transcribed the fictional recording himself and expects this to be quicker and easier, allowing him to review answers with a client in the meeting. A transcript-first trial is reasonable: source words can be checked before mapping, and no separate audio step in this prototype is needed for the supplied text. Tradeoff: transcription can still mishear names; losing speaker turns or timestamps makes disputes harder to resolve. Retain the original transcript, use question numbers, and mark who is speaking when more than one person answers. Do not require elaborate speaker labelling when one respondent and clear questions are sufficient.

No measured time/correction effort, independent predetermined answer sheet, original audio or client trial was supplied. No automatic transcription/semantic-accuracy score can be reported. This manual mapping result does not validate the optional API pipeline or establish a provider/security decision.

## Checks and limits

Saved source and JSON read back. All six exact answer quotes occur in the source. Record validation passed. Rendered embedded answers match the saved record; six note fields present; three answer areas flagged; reviewer and acknowledgement blank; source narration absent from review. Governance originals saved with hashes. These are content/file checks, not an actual browser download, print, mobile, accessibility or return-file test. Prior ten automated checks were not rerun because no implementation changed.

No source audio processed, paid call, real client data, external message, setting change, installation, connection, hosting, subagent, commit or push. Git status failed due sandbox access to temporary files and .gitconfig; current backup remains unverified. Existing master assessment and app source preserved.
