"""CE-S049 synthetic case only. No client records or provider calls."""
from pathlib import Path
import json, re, html, hashlib

ROOT = Path(__file__).resolve().parents[5]
OUT = Path(__file__).resolve().parent
SCHEMA = ROOT / '02_Discovery/Internal/Full_Discovery/QUESTIONS.json'
FORM = ROOT / '02_Discovery/Client-facing/Full_Discovery/START_HERE.html'
schema = json.loads(SCHEMA.read_text())
answers = {}

def group(code, values, start=1, number=None):
    for i, value in enumerate(values, start):
        key = f'{code}-{i:02d}' + (f'--{number}' if number else '')
        assert key not in answers, key
        answers[key] = value

group('CE-Q01', [
    'Fictional case: Harbour Garden Care. I provide routine garden care and one-off garden tidy-ups. All people, records and figures in this case are invented.',
    'Households with small suburban gardens. I do not work for commercial property managers.',
    'Central and west Auckland, within roughly 15 km of my home base. Exact coverage is agreed per job.',
    'Just me. One owner, no staff or shared AI users.',
    'Alex Morgan, fictional sole trader: enquiries, site visits, quotes, garden work, invoicing and checking all customer writing. An external accountant checks tax matters.',
    'Yes, a little.',
    'ChatGPT only. I have not used Claude, Gemini or Copilot.',
    'Rewriting a public service description and making a packing checklist from made-up details.',
    'It shortened my wording and gave me a useful starting checklist.',
    'It sounded too salesy and once added a service I do not offer. I am unsure what information I can paste in.',
    'What information to leave out, how to give clear instructions and how to check a draft before I use it.'
])
group('CE-Q02', [
    'Alex only.', 'Alex updates services, job notes and templates; the accountant checks accounting records.',
    'Alex controls each account. No shared passwords.', 'Alex checks all customer work; accountant checks tax questions.',
    'In this fictional story, Alex is the sole owner. This answer is a scenario statement, not actual authority evidence.',
    'Alex in the fictional story. No real changes are authorised by this example.',
    'Alex uses the provider recovery process; an independent computer-support provider can guide me. No support arrangement has been verified.',
    'Alex stops the affected sharing and seeks help from the affected provider and a suitable privacy adviser. No real incident contact has been established.',
    'No authorised substitute is arranged. Hold access-dependent work and use paper planning until Alex is available.',
    'No authorised substitute or incident-support agreement is arranged. Hold affected private-data use and arrange suitable help before real use.'
])
group('CE-Q03', [
    'ChatGPT; Google Workspace for Gmail, Calendar, Drive, Docs and Sheets; Xero for accounting. These are fictional reported accounts, not inspected accounts.',
    'ChatGPT: occasional drafting from public or invented information.',
    'Personal ChatGPT account also used for business. No shared workspace is claimed.',
    'Alex.', 'Alex only.', 'Reported free plan. Current features, limits and settings have not been verified.'
])
group('CE-Q04', [
    'Customer names, addresses, contact details, gate codes, garden photographs showing homes, individual prices, invoices and bank details.',
    'Alex. Accountant gets only records needed for accounting. Customer receives their own documents. Actual access has not been checked.',
    'Intended places: business Google Drive and Xero. No permission to put private records into AI. Storage and retention arrangements need checking.',
    'Passwords, recovery codes, gate codes, banking details and identifiable customer records. Use invented practice details until handling is agreed.',
    'Only a public service description and an invented checklist, according to the fictional owner.',
    'No known incident reported in this scenario. Previous sharing has not been independently reviewed.'
])
group('CE-SETUP', [
    'Reported: Alex has an individual sign-in for each tool; no one else uses them. Not observed.',
    'Reported: phone checks for Google and Xero; unsure for ChatGPT. Not observed. Check applicable account protection before real use.',
    'Reported: laptop and phone have locks and are used only by Alex. Not observed.',
    'Reported: automatic updates enabled. Not observed.',
    'Recovery email is reported available; recovery has not been tested. No substitute owner arranged.',
    'Intended readers are Alex and the accountant for selected accounting records. Actual sharing permissions unverified.',
    'No agreed sharing method beyond the fictional local test. Do not send private copies.',
    'I do not know yet. Agree retention and disposal for each record type with suitable help; do not assume one rule covers all records.',
    'Reported: Drive sync and laptop copies. Separate backup and restore unverified; syncing is not evidence of recoverability.',
    'No. Check the actual plan and relevant data handling before any real business material enters it.',
    'No. Memory behaviour and settings unverified. Do not assume a Project keeps information isolated.',
    'No. Provider use of inputs and actual settings unverified. No real-private-data test.',
    'Reported: originals remain in business Drive and Xero. No restore or access test.',
    'Yes in the proposed method: use the enquiry checklist, draft manually in Docs and send from Gmail after checking. Not demonstrated.'
])
group('CE-Q05', [
    'Routine garden care and one-off garden tidy-ups. Work through routine care below; tidy-ups are recorded as service 2.',
    'Routine garden care: households wanting lawns, light hedges and garden beds maintained.',
    'Clear scope, reliable communication and leaving the agreed area tidy.',
    'Only the tasks and timing Alex explicitly confirms in the written quote. No guaranteed outcome or permanent booking until agreed.',
    'Tree climbing, large tree removal, structural landscaping, electrical work and chemical spraying.',
    'Qualified specialists for tree, building or electrical work. No specific referral partner agreed.',
    'Any insurance, qualification, environmental or savings claim would need current supporting evidence. No such claim is supplied in this case.',
    'Enquiry -> clarify scope -> visit if needed -> Alex prepares and checks quote -> customer accepts -> schedule -> complete agreed work -> Alex invoices in Xero.',
    'Whether green-waste removal is included, what a tidy-up covers and whether a requested date is actually available.',
    'Alex.', 'Current service sheet for scope; Alex-approved quote for price and terms; Calendar for availability. No live contents have been supplied.'
])
group('CE-Q06', [
    'Prospective and existing household customers.', 'Friendly, practical and brief. Clear about what I need and what happens next.',
    'Avoid best-in-class, guaranteed, cheap, eco-friendly, discounts and promises I have not approved. No emojis or em dashes.',
    'Made-up style example: Thanks for getting in touch. Could you tell me which areas need work and whether green-waste removal is needed? I can then confirm the next step.',
    'Alex.'
])
group('CE-Q07', [
    'Google Docs quote template; Alex decides prices using current job scope and pricing records.', 'Alex manually sends the checked quote from Gmail.',
    'Xero. AI does not calculate or alter invoices in the first trial.', 'Alex sends from Xero after checking.',
    'A reported Xero layout. No original has been received or inspected.'
])
group('CE-Q08', [
    'Quote template; Xero invoice layout; job checklist; service sheet; enquiry reply notes. Invoice and job checklist have separate repeat entries.',
    'Garden quote template.', 'Describe the agreed work, exclusions and owner-approved price.', 'Customer and Alex.',
    'A blank Google Docs template; old completed quotes are sometimes reused.', 'Alex created it.',
    'Google Docs.', 'Gmail, manually.', 'Alex.', 'Alex against scope, current pricing record and availability.',
    'Alex.', 'Alex after approval.', 'Site notes, current service sheet, current owner-maintained pricing record and confirmed terms. No example price is supplied.',
    'Work scope, exclusions, approved amount and applicable tax wording, timing conditions, acceptance method and quote validity, all confirmed by Alex.',
    'Reported business Drive folder: Templates/Current. Access and current-copy identity unverified.',
    'Alex.', 'Yes, older quote copies include inconsistent green-waste wording.',
    'For this demo: a fully invented blank/sample only. No real template promised, received or approved for upload.'
])
group('CE-Q09', [
    'Services: service sheet; prices: owner pricing record and accepted quote; job status: job list in Sheets; dates: Calendar. These are reported source locations only.',
    'Green-waste wording conflicts between older quotes; current-template naming is inconsistent. Reported in the fictional case.',
    'I look in Templates/Current but sometimes copy an old job. I need one clearly marked starting template.',
    'Only the public service description in earlier ChatGPT chats, reported by Alex. No dedicated Project or business-source upload exists in this story.',
    'Alex, but no review routine is set.',
    'Customer records from one another; bank/gate-code details from drafting materials; accounting records from general writing. A folder title is not an access control.'
])
group('CE-Q10', [
    'Drafting enquiry replies: roughly 8 per week at 18 minutes each. Quotes: roughly 3 per week at 35 minutes each. Preparing tomorrow’s job notes: roughly 5 times per week at 10 minutes each. All estimates, not measurements.',
    'Prepare a first reply to a new enquiry, asking for missing details. No pricing, booking or sending.',
    'Alex.',
    'Read enquiry in Gmail -> identify missing details against service sheet -> write reply in Docs -> check facts and avoid commitments -> paste into Gmail and send myself.',
    'Step 1: a new garden-care enquiry arrives.',
    'Service requested, broad area, work scope and any requested date. Real names, exact addresses and contact details stay in Gmail. Practice uses invented details.',
    'Alex.', 'Gmail and the service sheet; no connection to AI.',
    'A short list of what is known and what needs asking.', 'Alex only.',
    'Working notes in business Docs for real work, subject to agreed handling; invented trial notes in this local test folder.',
    'Compare every detail against the enquiry and current service sheet; leave unavailable facts unconfirmed.',
    'Ask the customer a short question. Do not invent a size, price or date.',
    'Alex handles complaints, urgent hazards, payment disputes, tree work or unclear scope manually and gets specialist help where needed.',
    'No multilingual enquiry or formal complaint example supplied. First candidate is narrowed to ordinary garden-care enquiries; other cases wait for review.'
])
group('CE-Q11', [
    'A clear checked reply prepared in 12 minutes or less overall, compared with the estimated 18 minutes now. This is a proposed target.',
    'Alex knows the customers and checks every commitment before sending.',
    'Use one enquiry checklist and a consistent green-waste question. Fix the current service/template wording first.',
    'Yes. Saved reply wording in existing Docs or Gmail may cover common enquiries with less upkeep than AI.',
    'Possibly. Try one draft from invented details and an owner-reviewed service sheet. Selection remains provisional.',
    'Checklist: still manual. Saved wording: awkward for unusual requests. AI: can invent facts and still needs checking, setup and upkeep.',
    'Alex against the enquiry and current service sheet. Ability has not been observed.',
    'Price, discounts, scope changes, refunds, job acceptance, booking, sending and any security or financial decision.',
    'Use the enquiry checklist and write in Docs; check and send manually from Gmail.',
    'Estimated 8 ordinary enquiries per week; actual count not measured.',
    'Estimated per enquiry: 10 minutes drafting, 5 checking/correcting, 3 administration. Total 18 minutes. At 8 per week: 144 minutes. No measured baseline.',
    'Fictional willingness: 60 minutes of Alex’s time plus up to 60 minutes of facilitator time for an initial investigation. No work purchased or scheduled.',
    'About 5 minutes per reply, within a proposed 12-minute total. Will measure actual checking effort.',
    'About 15 minutes per month for source/instruction review, plus review whenever services change. Estimate only.',
    'Undecided. Show setup and monthly costs separately in NZ dollars and state GST before asking me to agree. No price or budget approval supplied.',
    'Time drafting, checking/correcting and administration separately; record missing/incorrect facts and whether the final reply asks useful questions. Compare with the checklist-only approach.',
    'Alex, using a simple trial log. No real trial carried out.',
    'Stop if it invents price/date/scope, asks for unnecessary private information, misses a material fact or takes longer overall than the simpler method. Revisit any changed service or permission.'
])
group('CE-Q12', [
    'Interested: a short factual service description.', 'Interested: less salesy enquiry replies.',
    'Interested: one-page steps for drafting and checking.', 'Later: a manual daily plan from owner-checked notes; no calendar connection yet.',
    'Interested: reply drafting only. Reading or sending through a connection is excluded.',
    'Later. Keep bookings in Calendar and under Alex’s control.',
    'Interested: one current quote starting template and enquiry checklist; pricing remains with Alex.',
    'No current need. Accountant and Xero remain responsible sources; financial summaries are outside this trial.',
    'No current need. Prefer improving existing tools first.',
    'Later. Any note would be a draft for Alex to check and save manually; no automatic saving agreed.'
])
group('CE-Q13', [
    'Alex has tried short ChatGPT rewrites and an invented checklist. Reported experience only; competence not observed.',
    'What to leave out, how to ask for a useful reply and how to spot invented promises.',
    'A short demonstration, then practice together, with a printed one-page guide.',
    'Someone reviews the first made-up drafts with me; a clear help route before real use. No training has occurred.'
])
group('CE-Q14', [
    'Scenario response to proposed plan: start with the checklist and wording fix, then compare one AI drafting option. Do not turn this into an email connection.',
    'Proposed: service-sheet wording review, enquiry checklist, draft AI instructions, one-page guide and invented practice examples.',
    'Morning planning, calendar/email connections and automated note saving.',
    'Customer uploads, gate codes, automatic sending, booking, prices/discounts, invoice changes and paid subscriptions without a separate decision.',
    'Alex.', 'Alex with any later agreed facilitator help; no support contract exists.',
    'Not agreed. Clarity Engine support is a proposal, not a purchased service or response-time commitment.',
    'No substitute agreed. Use the manual method and hold affected AI work.',
    'After reviewing this fictional pack and before any real practice. No actual appointment is booked.'
])
group('CE-Q15', [
    'Preference in the fictional scenario: investigate a simpler process, then compare the first AI drafting candidate with invented details.',
    'It tackles repeated enquiries, keeps Alex checking and avoids changing existing accounts or customer records.',
    'Alex would approve business action in the story. Brad reviews this demo; no client action or master adoption is granted by fictional answers.'
])

repeats = []
def repeat(code, number, values, start):
    repeats.append({'code': code, 'number': number})
    group(code, values, start, number)

repeat('CE-Q03', 2, [
    'Google Workspace: Gmail for email, Calendar for bookings, Drive for records, Docs for quotes/replies and Sheets for job status.',
    'Reported business-controlled account.', 'Alex.', 'Alex only; selected accounting records are shared with accountant, but permissions are unverified.',
    'Reported paid business plan; exact plan name and configuration unknown.'
], 2)
repeat('CE-Q03', 3, [
    'Xero: invoices and accounting records. No AI connection or financial analysis in this test.',
    'Reported business account.', 'Alex with accountant’s authorised accounting access, unverified.',
    'Alex and external accountant, each reported to have own sign-in.', 'Reported paid plan; name unknown.'
], 2)
repeat('CE-Q05', 2, [
    'One-off garden tidy-up: householders with an overgrown garden within the agreed area.',
    'Clear scope and knowing whether waste removal is included.',
    'Only what Alex confirms after checking the site and written quote. No restoration guarantee.',
    'Large-tree work, spraying, building and electrical work; waste removal only if explicitly included.',
    'Relevant qualified specialists; no partner confirmed.', 'Any guarantee or environmental claim needs evidence; none supplied.',
    'Enquiry -> site review -> checked scope/quote -> customer acceptance -> schedule -> work -> invoice.',
    'Waste volume, access and expectations of what a tidy-up can achieve.', 'Alex.',
    'Current service sheet and owner-approved quote; live files not supplied.'
], 2)
repeat('CE-Q08', 2, [
    'Xero invoice layout.', 'Record charges for accepted completed work.', 'Customer, Alex and accountant as permitted.',
    'System-generated Xero document.', 'Xero layout with reported owner settings; not inspected.',
    'Xero.', 'Xero after Alex checks.', 'Alex.', 'Alex; accountant for unresolved tax matters.',
    'Alex.', 'Alex.', 'Accepted quote, completed-work record and accountant-confirmed tax/payment records. No values supplied to AI.',
    'Owner-verified invoice fields, accepted amount, applicable GST and payment details; no financial values invented.',
    'Xero, reported.', 'Alex; accountant advises on relevant accounting matters.',
    'No known conflict reported; not independently checked.', 'No real sample received. Invented layout description only; excluded from AI trial.'
], 2)
repeat('CE-Q08', 3, [
    'Job checklist.', 'Prepare equipment and record agreed tasks.', 'Alex only.', 'Blank checklist.',
    'Alex.', 'Google Docs.', 'No sending; Alex uses it personally.', 'Alex.', 'Alex against accepted scope.',
    'Alex.', 'Not applicable: not sent.', 'Accepted scope and owner-checked job notes; exact addresses/codes excluded from AI.',
    'Agreed tasks, equipment, waste arrangement and owner-confirmed timing.', 'Reported Drive: Templates/Current.',
    'Alex.', 'Older checklists sometimes omit waste arrangement.', 'Invented example only; no client job sheet received.'
], 2)
repeat('CE-Q10', 2, [
    'Step 2: Alex has a checked list of the enquiry facts and missing details.',
    'Current service scope and permitted invented enquiry facts; no price, personal details or confirmed date.',
    'Alex.', 'Google Docs manually; proposed AI alternative uses only invented text with no connections.',
    'A draft reply asking for the missing information.', 'Alex for review, not the customer yet.',
    'Local fictional practice file; actual handling remains undecided.',
    'Match every statement to supplied facts, remove promises and check tone.',
    'List what is missing and ask a short question.', 'Pause and use manual handling for complaints or non-standard work.'
], 5)
repeat('CE-Q10', 3, [
    'Step 3: draft reply is ready for Alex’s final check.',
    'Original enquiry, current service sheet and the draft.', 'Alex.', 'Docs and Gmail manually.',
    'Owner-checked reply, then a manually sent email outside this demo.', 'Customer only after Alex’s check and separate authorised real use.',
    'Gmail sent folder for actual work; no email is sent in this test.',
    'Alex verifies facts, scope, missing questions and lack of price/date commitments.',
    'Return to clarification; do not send an unchecked reply.', 'Alex handles consequential decisions separately; AI never approves them.'
], 5)

expected = {q['id'] for s in schema['sections'] for q in s['questions']}
for item in repeats:
    g = next(g for g in schema['repeatGroups'] if g['code'] == item['code'])
    expected.update(f"{g['code']}-{i:02d}--{item['number']}" for i in range(g['from'], g['to'] + 1))
assert set(answers) == expected, (expected - set(answers), set(answers) - expected)
assert all(a.strip() for a in answers.values())
assert len(expected) == 225, len(expected)
record = dict(kind='ce-full-discovery', version=1, sourceVersion='0.7',
              business='Harbour Garden Care [FICTIONAL TEST]', date='2026-10-09',
              section=0, skipExperience=False, repeats=repeats, answers=answers)
OUT.joinpath('COMPLETED_RECORD.json').write_text(json.dumps(record, indent=2) + '\n')
original = FORM.read_text()
data = json.dumps(record).replace('<', '\\u003c').replace('>', '\\u003e').replace('&', '\\u0026')
filled, n = re.subn(r'(<script id="ce-data" type="application/json">).*?(</script>)',
                    lambda m: m[1] + data + m[2], original, count=1, flags=re.S)
assert n == 1
filled = filled.replace('<h1>Your business and AI</h1>', '<h1>Your business and AI</h1><p class="small"><strong>Fictional test only.</strong> Every answer is invented. No actual client permission or account check.</p>')
OUT.joinpath('COMPLETED_FULL_FORM.html').write_text(filled)
print(f'Saved {len(answers)} answers: 137 form questions, 14 setup checks, {len(answers)-151} repeat answers.')
