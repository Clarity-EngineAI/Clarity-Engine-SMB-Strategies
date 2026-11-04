# Word template fields

In plain words: each template has gaps written like {{this}}. Replace every gap with the words for that client before the file goes anywhere. Search the document for "{{" to make sure none are left.

Examples use the invented business Harbour and Hill Electrical.

## All three templates

| Field | What goes in | Example |
|---|---|---|
| {{clarity.email}} | Our public email | brad@clarityengine.co.nz |
| {{clarity.phone}} | Our public mobile | +64 22 854 9696 |
| {{clarity.website}} | Our website address | the address we publish |

## Letter

| Field | What goes in | Example |
|---|---|---|
| {{date}} | Today's date | 29 October 2026 |
| {{business.owner_name}} | Full name of the person you are writing to | Aroha Thompson |
| {{business.owner_first_name}} | Their first name, for the greeting | Aroha |
| {{business.name}} | The business | Harbour and Hill Electrical |
| {{business.address}} | Their postal address | 12 Example Street, Tauranga |
| {{letter.subject}} | One line saying what the letter is about | Thank you for meeting on Tuesday |
| {{letter.paragraph_1}} to {{letter.paragraph_3}} | The body, one short paragraph each | Two or three sentences each |
| {{sender.name}} | Who signs it | Brad Friis |

## Cheat sheet

| Field | What goes in | Example |
|---|---|---|
| {{tool.name}} | The AI tool the sheet is for | ChatGPT |
| {{prompt.text}} | The prompt to copy, ready to paste | Write a reply to a customer asking about a late job. Under 100 words. |

## Setup plan

| Field | What goes in | Example |
|---|---|---|
| {{plan.first_step}} | The first step, on the cover band, in one line | a 60 minute setup session with Aroha and the office team. |
| {{business.name}} | The business | Harbour and Hill Electrical |
| {{business.town}} | Their town | Tauranga |
| {{plan.summary}} | The "In short" box: what we found and what we will do, in two or three sentences | Your team already uses AI for quotes and emails, on personal accounts. We will move that work to one business account. |
| {{heard.heading}} | A heading that sums up what we heard | A busy office doing a lot of writing |
| {{n1}}, {{n2}}, {{n3}} | Three real figures from the discovery answers | 8, 3, 40 |
| {{n1.words}}, {{n2.words}}, {{n3.words}} | What each figure counts | people on the team, already try AI each week, quotes written a month |
| {{heard.summary}} | Two sentences on what takes the most time | Quotes, job follow-ups and supplier emails take most of the office's writing time. |
| {{tool1.name}} to {{tool4.name}} | Each tool they already use | Xero |
| {{tool1.job}} to {{tool4.job}} | What that tool does for them | Invoices and payments |
| {{tool1.change}} to {{tool4.change}} | What changes in this plan | None |
| {{heard.check_this}} | The one thing that needs their yes now | Customer names and addresses have gone into personal AI accounts. We suggest stopping this now. |
| {{setup.heading}} | A heading for what we set up first | One safe place for your AI |
| {{setup.summary}} | What we set up first, in two sentences | We start with one business account for the team. We check its privacy settings together. |
| {{first_job.title}} | The first everyday job we teach | Quotes, faster |
| {{first_job.detail}} | What the job is, in one sentence | A tested way to turn job notes into a first draft quote. |
| {{business.systems}} | Their own systems that we do not change | Xero or ServiceM8 |

Only use figures that came from the client's own answers. If a figure is not known, leave that box out rather than guess.

## The contents page

The contents page is a Word contents field. After the plan is filled in, right-click the contents list, choose Update Field, then Update entire table, so the page numbers match.
