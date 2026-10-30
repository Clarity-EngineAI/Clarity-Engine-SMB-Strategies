"""Explicit editorial treatments. Proposals only; no form, answers or permissions changed."""
FULL = r'''
CE-Q01-01|What does your business do?|Understand the main work.|We repair garden equipment.
CE-Q01-02|What kinds of customers do you serve?|Understand customer groups without collecting customer identities.|Households and local gardening businesses.
CE-Q01-03|Where is the business based? Which areas does it serve?|Understand location and service coverage, rather than repeat the business name. Confirm this interpretation before replacing the ambiguous original.|We are based in Lower Hutt and serve the Wellington region.|Meaning clarification needs acceptance. Use separate short answers and ask service area only if relevant to the review. Do not collect a home or street address. Ask about actual work locations separately only if relevant.
CE-Q01-04|How many people work in the business, including you?|Understand the size of the business.|Three, including me. A contractor helps occasionally.|Record helpers separately where their involvement matters.
CE-Q01-05|What work does each person do?|Identify responsibilities.|I prepare quotes. An administrator handles bookings.|Roles are usually enough; reuse the people list.
CE-Q01-06|Have you personally used AI before?|Separate this person's experience from anyone else's business use.|NONE|Explain AI once: a computer tool, such as ChatGPT, that can help write or work with information and can make mistakes. Keep choices neutral and unselected.
CE-Q01-07|Which AI tools have you tried?|Identify familiar tools.|I have tried ChatGPT. I do not know the plan name.
CE-Q01-08|What did you try using AI for?|Understand personal experience.|I tried writing a reply to an enquiry.|Ask separately whether this was business or personal use.
CE-Q01-09|What worked well when you tried AI?|Find useful experience.|It helped me get a first version of an email written.
CE-Q01-10|What was difficult when you tried AI?|Find support needs.|It added details I had not given it.
CE-Q01-11|What would you like explained about AI?|Allow beginner questions.|What can it help with, and what should I keep private?
CE-Q02-01|Who might use AI for this work?|Identify possible users, without granting access.|Me and the office administrator.
CE-Q02-02|Who keeps your business information up to date?|Find the source owner.|The administrator updates the contact list. I update prices.
CE-Q02-03|Who manages access to your business tools?|Find sign-in support.|Our computer support company manages account access.|No passwords, recovery codes or sign-in links.
CE-Q02-04|Who checks this work before it is used or sent?|Find the fact checker.|I check quotes against our current price list.
CE-Q02-05|Who can agree what this review covers for the business?|Identify scope authority.|NONE|Explain the decision in the agreement summary; do not suggest an approving person. The answer identifies authority and does not grant it.
CE-Q02-06|Who can approve changes to your business tools?|Identify change authority.|NONE|Identify the person and their limits. Their role does not approve a specific change.
CE-Q02-07|Who could help if you could not sign in?|Find a recovery contact.|Our computer support provider.
CE-Q02-08|Who should you contact if private business information is shared by mistake?|Find the incident contact.|The owner, then our computer support provider.|Ask for a role or existing contact reference, not the private information involved.
CE-Q02-09|Who is the backup contact for sign-in problems?|Find cover when the main helper is unavailable.|The provider's support team.
CE-Q02-10|Who is the backup contact for a privacy problem?|Find incident cover.|The other director.|Reuse the named main contact and show what this backup is for.
CE-Q03-01|Which tools do you use for this work?|Create the relevant tool list.|Email, a spreadsheet and a paper diary.
CE-Q03-02|What do you use this tool for?|Link a tool to its actual use.|We use the spreadsheet to track quotes.
CE-Q03-03|Who controls this account: you personally or the business?|Distinguish account control from the number of users.|NONE|Explain that a business-controlled account may have one user. Keep an unsure choice; check control separately.
CE-Q03-04|Who looks after this tool or account?|Identify its manager.|Our administrator manages who can use it.
CE-Q03-05|Who can use this tool or account?|Identify actual users.|Me and the administrator.|Separate viewing from changing where relevant; do not infer access from a role.
CE-Q03-06|What plan or subscription is this account on?|Identify the actual plan.|I know we pay for it, but I need to check the plan name.|Use the name shown in the account. A product list is not current feature evidence.
CE-Q04-01|What types of information need to stay private?|Identify information categories before details.|Customer contact details and staff pay.|Types only; no actual records or private examples.
CE-Q04-02|Who is allowed to see each type of information?|Record reader restrictions.|Staff pay is for the owner and payroll person only.|A reported rule is not a new permission decision.
CE-Q04-03|Where may each type of information be kept?|Record storage restrictions.|Staff pay stays in the restricted payroll folder.|Confirm actual agreed storage and retention before handling it.
CE-Q04-04|What information must stay out of AI?|Identify known exclusions.|Staff pay and private customer records.|Use types only; uncertainty needs an owner check.
CE-Q04-05|What types of business information have been put into AI?|Understand past exposure.|Public website wording and some quote descriptions.|Ask for categories only, not copies of what was shared.
CE-Q04-06|Are you worried about anything already shared with AI?|Identify a concern without collecting the contents.|NONE|If concerned, describe the type only and use the agreed privacy contact. No reassurance from a No answer.
CE-SETUP-01|Does each person use their own sign-in for this account?|Identify a reported access protection.|NONE|Show the account label. A Yes answer records what is reported; a capable checker confirms the setting separately.
CE-SETUP-02|Does this account need a phone code or approval as well as a password?|Explain a second sign-in check in ordinary words.|NONE|Never ask for the code. Keep unsure available and check the named account separately.
CE-SETUP-03|Can you stop other people using this device?|Identify reported device access controls.|The laptop locks and needs a password to reopen.|Identify the device and who can confirm the protection; this answer is not verification.
CE-SETUP-04|Are updates kept current on this device?|Identify reported update practice.|NONE|Name the device. Ask a capable checker to confirm; do not ask the beginner to certify security.
CE-SETUP-05|Who can help recover access to this account?|Find recovery support.|Our computer support provider.|Reword a vague Yes/No into a useful contact, preserving the original answer separately.
CE-SETUP-06|Who may read the answers and notes from this review?|Agree readers for current handling.|NONE|Show the exact proposed readers for an explicit decision. Do not preload an answer or assume the owner can read staff input.
CE-SETUP-07|Where may copies of these answers be shared?|Agree destinations for copies.|NONE|Name the proposed recipients and return method. No permission default.
CE-SETUP-08|How long may these answers and notes be kept?|Agree retention.|NONE|Clarity Engine should explain the proposed period and what happens afterwards. Do not ask the beginner to invent a policy or preload a period.
CE-SETUP-09|Where will additional copies of these answers be kept?|Locate extra copies.|An exported copy would be in the agreed client folder.|Agree each destination first. Do not assume a copy exists or is allowed.
CE-SETUP-10|Has someone checked how this AI account handles information added to it?|Identify an actual check needed for the proposed use.|NONE|Client may say I don't know yet. Checker records settings, account, date and limits separately.
CE-SETUP-11|Has someone checked what this AI account may keep for later chats?|Identify memory-related handling checks.|NONE|Explain using everyday wording. A saved preference is context, not an authoritative business record.
CE-SETUP-12|Has someone checked whether this AI service may use your information to improve its AI?|Identify a data-use check.|NONE|Account-specific observation and current official information are separate. No feature assumption from plan name.
CE-SETUP-13|Are the original business records still available outside AI?|Confirm originals remain accessible.|The quote records are still in our job system.|Record reported availability first; demonstrate access if a later use relies on it.
CE-SETUP-14|How would this work continue if AI was unavailable?|Find a practical fallback.|We would use the existing quote template.|Do not turn a plausible fallback into tested recovery.
CE-Q05-01|What products or services do you offer?|Understand the relevant offer.|Equipment repairs and annual servicing.
CE-Q05-02|Who is this product or service for?|Link the offer to its customer group.|Homeowners with garden equipment.
CE-Q05-03|What do customers value about it?|Understand reported customer needs.|They tell us clear prices and reliable dates matter.|Distinguish reported feedback from an assumption.
CE-Q05-04|What do you promise customers?|Find commitments wording.|We agree the price before starting repairs.|Describe existing promises; no new promise is made here.
CE-Q05-05|What is not included in this product or service?|Clarify the offer's limits.|Parts are charged separately.
CE-Q05-06|What work do you refer to someone else?|Identify the work boundary.|We refer electrical repairs to a specialist.
CE-Q05-07|What might customers ask you to show evidence of?|Explain what proof means.|A warranty, qualification or product specification.|Ask only about relevant claims; no file request yet.
CE-Q05-08|What are the main steps from enquiry to finished work?|Understand the overall job.|Receive enquiry, check the job, quote, do the work, check it, invoice.|Use the shared workflow; do not ask for a second step list.
CE-Q05-09|Where do customers and the business misunderstand each other?|Identify communication gaps.|Customers sometimes think parts are included in the quote.
CE-Q05-10|Who checks information before it goes to a customer?|Identify the reviewer.|The owner checks prices and delivery dates.
CE-Q05-11|Where does that person check the facts?|Find authoritative sources.|The current price list and supplier availability record.
CE-Q06-01|Who will read this writing?|Identify the audience.|New customers asking about a repair.
CE-Q06-02|How would you like the writing to sound?|Define tone in ordinary language.|Friendly, clear and brief.
CE-Q06-03|Are there words or phrases you want to avoid?|Identify wording limits.|Avoid technical words customers would not know.
CE-Q06-04|Is there an existing piece of writing that shows the style you want?|Identify a possible style reference.|Our service information page.|Reference only; agree handling before obtaining a private copy.
CE-Q06-05|Who approves customer-facing wording?|Identify wording authority.|NONE|Name the person and limits. A reference does not approve future wording or sending.
CE-Q07-01|What do you use to prepare quotes or proposals?|Identify creation tools.|A quote template in our job system.
CE-Q07-02|What do you use to send quotes or proposals?|Separate creation from sending.|Our business email account.
CE-Q07-03|What do you use to prepare invoices?|Identify invoice creation.|Our accounting software.
CE-Q07-04|What do you use to send invoices?|Identify invoice delivery.|The accounting software emails them after I check them.
CE-Q07-05|Do you use an invoice template?|Identify a template's existence.|NONE|A template is a starting document reused each time. Availability does not request a copy.
CE-Q08-01|Which documents do you use for this work?|Limit the document list to relevant work.|Quote template, job checklist and invoice.
CE-Q08-02|What do you call this document?|Identify one document.|Repair quote template.|Reuse an existing material record when confirmed.
CE-Q08-03|What is this document used for?|Clarify its purpose.|To set out the work and price before the customer agrees.
CE-Q08-04|Who reads this document?|Identify actual readers.|The customer and the workshop team.
CE-Q08-05|Do you start with a blank template, a previous example or a new document?|Explain the starting point.|We start with a blank quote template.|A blank template can still contain private business information.
CE-Q08-06|Who made or supplied that starting document?|Find the provider and possible rights.|Our software provider supplied it.|Creator, owner and person allowed to share may differ.
CE-Q08-07|Which tool is used to create this document?|Link creation to a tool.|Our job system.
CE-Q08-08|Which tool is used to send it?|Link delivery to a tool.|Business email.
CE-Q08-09|Who fills it in?|Identify the preparer.|The office administrator.
CE-Q08-10|Who checks its facts?|Separate checking from approval.|The workshop supervisor checks the work and parts.
CE-Q08-11|Who approves it before it is used?|Identify document approval authority.|NONE|Keep this separate from checking and sending; no suggested approval.
CE-Q08-12|Who sends it?|Identify the sender.|The administrator sends it after approval.
CE-Q08-13|Where does the information in it come from?|Find source records.|Customer enquiry, job notes and current price list.
CE-Q08-14|What must be filled in each time?|Explain required fields.|Job description, quantity, price and the agreed date.
CE-Q08-15|Where is the current version kept?|Locate the authoritative copy.|The Templates folder in our shared drive.|Folder description only; no private access link.
CE-Q08-16|Who keeps this document up to date?|Identify maintenance responsibility.|The owner updates the template.
CE-Q08-17|Are there old copies or copies that disagree?|Identify version risk.|There is an older template on the workshop computer.
CE-Q08-18|Which copy might be available to review, if needed?|Find possible evidence without requesting it.|A blank quote template may be available.|Do not supply it yet. Ask why each copy is necessary and agree handling first.
CE-Q09-01|Where do people check the current business facts?|Find the source of truth.|Current prices are in the job system, not old emailed lists.
CE-Q09-02|What information is missing or out of date?|Identify known gaps.|Some supplier contact details are out of date.
CE-Q09-03|How do people know which copy is current?|Understand version control.|We use the file marked Current in the shared folder.|A label alone does not prove it is current.
CE-Q09-04|What types of business material are already saved in AI?|Identify existing AI-held content.|Public service descriptions and writing instructions.|Categories only; no request to retrieve contents.
CE-Q09-05|Who keeps that saved material up to date?|Identify maintenance responsibility.|I update it when our services change.
CE-Q09-06|Which information must be kept separate, and from what?|Clarify the boundary.|Staff pay must be separate from general business notes.
CE-Q10-01|What work feels slow, repeated or frustrating?|Find useful business problems.|Retyping the same quote details into two places.
CE-Q10-02|Which of those tasks would you like to look at first?|Choose one task without needing AI knowledge.|Preparing and sending a quote.|No choice remains valid; no automatic priority ranking.
CE-Q10-03|Who is responsible for getting this task done?|Find the workflow owner.|The office administrator.
CE-Q10-04|What are the main steps you follow now?|Understand current practice.|Read enquiry, gather details, prepare quote, check, send.|Describe current practice, not a desired future process.
CE-Q10-05|What starts this step?|Identify the trigger.|A customer sends an enquiry by email.|Show the selected task and step above the question.
CE-Q10-06|What information do you need for this step?|Find inputs.|The customer's requirements and the current price list.
CE-Q10-07|Who does this step?|Find the worker.|The administrator.|Reuse people; roles can be enough.
CE-Q10-08|Which tool do you use for this step?|Find tools.|The quote screen in our job system.
CE-Q10-09|What is ready when this step is finished?|Explain an output.|A quote ready for the owner to check.
CE-Q10-10|Who receives the result of this step?|Understand the handover.|The owner receives the quote for checking.
CE-Q10-11|Where is the result saved or recorded?|Find the output location.|In the quote record in the job system.
CE-Q10-12|What is checked before this step is finished?|Understand the check.|The quantities and prices are compared with the request and price list.
CE-Q10-13|What do you do if information is missing?|Find an exception route.|We ask the customer before finishing the quote.
CE-Q10-14|What changes for an unusual job?|Find relevant variation.|Urgent jobs need a separate availability check.
CE-Q10-15|Are there other situations we have not covered?|Find coverage gaps.|Cancelled jobs and jobs with several delivery addresses.|Ask after reviewing the actual examples, not an unseen list.
CE-Q11-01|What would you like to be easier or better?|Define the desired outcome.|Enter quote details once and keep the final price check.|Desired outcome is not a predicted saving.
CE-Q11-02|What works well that you want to keep?|Protect useful existing practice.|The owner checks every price before sending.
CE-Q11-03|Could any steps be removed or made simpler?|Consider a process improvement.|Use one quote checklist instead of two.
CE-Q11-04|Could a tool you already use help with this?|Consider existing tools.|Our job system may already have a quote template.|Unknown capability needs a separate check.
CE-Q11-05|Would you like to explore AI preparing a first version for someone to check?|Explore a bounded option.|NONE|Explain that suitability and handling need checking. Keep No and I don't know yet valid. Interest grants no access or implementation.
CE-Q11-06|What would each option still need a person or another tool to do?|Explain option limits.|A template still needs someone to check prices.|Clarity Engine explains feasible options first; do not ask a beginner to evaluate unknown technology.
CE-Q11-07|Who could check a first version against the original facts?|Identify a capable reviewer.|The owner can compare it with the current price list.
CE-Q11-08|Which decisions must stay with a person?|Identify human decisions.|Prices, payments and promises to customers.|Mandatory controls remain even if omitted by the respondent.
CE-Q11-09|How would you do this task if AI was unavailable?|Find the fallback.|Use the existing template and prepare it manually.
CE-Q11-10|How often does this task happen?|Measure frequency.|About 10 quotes a week, estimated.
CE-Q11-11|How much time do you spend working on one task?|Measure active time.|About 20 minutes per quote, estimated. Waiting is separate.|Ask waiting time separately; avoid double counting steps and totals.
CE-Q11-12|How much time could you set aside to investigate an improvement?|Agree assessment capacity.|About one hour a week for now.|A tentative capacity answer is not a booking or commitment.
CE-Q11-13|How much time could you allow for checking the result?|Agree checking capacity.|About five minutes per quote, to be discussed.
CE-Q11-14|How much time could you allow to keep it working and up to date?|Explain upkeep.|About 30 minutes a month, to be discussed.
CE-Q11-15|What budget could you consider for setup and ongoing costs?|Clarify one-off and recurring costs.|Not decided yet. I need to see both costs first.|If numbers are given, record NZD, period and whether GST is included. No spend approval.
CE-Q11-16|How would you tell whether the change helps?|Define a useful measure.|Compare time spent on similar quotes and count corrections.
CE-Q11-17|Who could record that measure?|Find the measurement owner.|The administrator could note the time and corrections.
CE-Q11-18|What would make you stop and review the change?|Define stop criteria.|Stop if prices are wrong or customer details are exposed.|The answer adds conditions; it does not remove required stops.
CE-Q12-01|Would help describing your business be useful?|Explore a possible need.|NONE|Offer a brief explanation: a clear description of what you do and who you help. Interest only.
CE-Q12-02|Would help writing in your usual style be useful?|Explore writing support.|NONE|Explain with a possible checked email reply; no access or setup permission.
CE-Q12-03|Would short steps for using AI be useful?|Explore beginner support.|NONE|Explain that steps would cover one selected task. Keep unsure and No valid.
CE-Q12-04|Would a daily summary be useful? What would you need to see?|Explain the ambiguous morning report.|Quotes awaiting replies and jobs due today.|Explore after current work; no promise of live or complete reporting.
CE-Q12-05|What help, if any, would you like with email?|Explore a business need before connections.|Help prepare replies that I check and send myself.|Do not imply mailbox connection is required or available.
CE-Q12-06|What help, if any, would you like with your calendar?|Explore scheduling needs.|Help prepare for tomorrow's appointments.|No calendar access or changes granted.
CE-Q12-07|Would reusable documents for your business be useful?|Explain personalised templates.|A quote template with our standard headings.|A template still needs checked facts and approval.
CE-Q12-08|What help, if any, would you like with accounting information?|Explore a bounded information need.|Understand which figures to ask my bookkeeper about.|No financial conclusion or accounting-record change from this answer.
CE-Q12-09|Is there another business tool you would like help with?|Find another relevant need.|Our booking diary.|Unknown tool capabilities stay open.
CE-Q12-10|Would help turning rough notes into something you can check be useful?|Explain preparation for review.|Turn my own short notes into a checklist.|No recording or AI-processing permission implied.
CE-Q13-01|What have you personally tried with AI?|Get each learner's own experience.|I tried drafting an email once.|Ask the person directly where possible. Owner reports about someone else stay attributed as reports.
CE-Q13-02|What would you like help with for this task?|Find task-specific support.|Checking that a reply has not invented details.
CE-Q13-03|How would you prefer to learn?|Find preferences.|Watch a short example, then try it with written steps.
CE-Q13-04|What would make it easier to get started?|Find practical support needs.|Short steps and someone I can ask for help.|No health details needed; individual completion is valid.
CE-Q14-01|What needs changing in the plan you have been shown?|Invite corrections to an exact plan.|Leave email connections out of the first stage.|Show the plan/version first. A correction is not acceptance or change permission.
CE-Q14-02|What would you include in the first stage?|Define proposed scope.|Start with the quote template and checking steps.
CE-Q14-03|What would you leave until later?|Record deferrals.|Calendar help can wait.
CE-Q14-04|What should be left out?|Record exclusions.|No automatic customer messages.
CE-Q14-05|Who would keep the business facts up to date?|Assign proposed upkeep.|I would update prices and services.|Confirm willingness and authority separately.
CE-Q14-06|Who would keep the instructions up to date?|Assign instruction upkeep.|The administrator could update the steps after review.
CE-Q14-07|Who would provide ongoing help?|Find support.|Our existing computer support provider, if agreed.|Do not commit another person or provider from this answer.
CE-Q14-08|Who could cover if that helper was unavailable?|Find cover.|Another member of the provider's support team.
CE-Q14-09|When would you like to review the plan?|Find a review point.|After trying the agreed task for a month.|A preferred date is not an agreed meeting.
CE-Q15-01|Which next step would you prefer?|Record a route choice.|NONE|Explain comparable options first: simpler process, existing tool, investigate AI, leave for later, or no change. Leave all choices unselected.
CE-Q15-02|Why does that next step suit the business?|Understand the reason.|It uses our existing tool and needs less upkeep.
CE-Q15-03|Who can approve that specific next step?|Find the relevant decision maker.|NONE|Identify the exact next step and authority limits. This identity answer does not approve the step.
'''

# Owner and staff sources can share editorial guidance, not answers or authority.
OWNER_LINKS = {
'CE-OWNER-01':'CE-Q01-01','CE-OWNER-02':'CE-Q01-02','CE-OWNER-03':'ROLE','CE-OWNER-04':'OTHER-WORKERS','CE-OWNER-40':'CE-Q01-05',
'CE-OWNER-06':'CE-Q01-09','CE-OWNER-07':'CE-Q01-10','CE-OWNER-08':'CE-Q03-01','CE-OWNER-09':'STORAGE','CE-OWNER-44':'STORAGE-OTHER',
'CE-OWNER-10':'CE-Q09-02','CE-RECORD-DETAIL':'RECORD-PROBLEM','CE-OWNER-11':'CE-Q04-01','CE-PRIVATE-OTHER':'PRIVATE-TYPE','CE-PRIVATE-CHECK':'PRIVATE-CHECK','CE-PRIVATE-OWNER':'INFORMATION-AUTHORITY',
'CE-OWNER-12':'CE-Q04-05','CE-OWNER-13':'CE-Q04-06','CE-OWNER-46':'CONCERN','CE-OWNER-15':'CE-Q02-06','CE-AUTH-OTHER':'CE-Q02-06',
'CE-OWNER-16':'CE-Q10-01','CE-OWNER-17':'CE-Q10-02','CE-OWNER-49':'OTHER-TASK','CE-OWNER-18':'CE-Q10-04','CE-OWNER-19':'CE-Q08-13','CE-OWNER-20':'CE-Q10-14',
'CE-OWNER-21':'CE-Q11-10','CE-OWNER-22':'CE-Q11-11','CE-OWNER-23':'CE-Q11-01','CE-OWNER-24':'CE-Q11-03','CE-OWNER-25':'WORK-PEOPLE',
'CE-OWNER-26':'CE-Q11-08','CE-OWNER-27':'CE-Q11-09','CE-OWNER-28':'CE-Q13-02','CE-LEARN-OTHER':'CE-Q13-02','CE-OWNER-29':'CE-Q13-03','CE-OWNER-50':'CE-Q13-03',
'CE-LEARN-FIRST':'LEARN-FIRST','CE-OWNER-30':'CAPACITY','CE-OWNER-31':'CE-Q14-04','CE-OWNER-32':'CE-Q15-01',
'CE-PERM-PERSON':'IDENTITY','CE-PERM-SCOPE':'SCOPE','CE-PERM-SCOPE-OTHER':'SCOPE-OTHER','CE-PERM-NOTES':'NOTES','CE-PERM-RECORD':'RECORDING',
'CE-AI-01':'AI-TOOL','CE-AI-02':'CE-Q03-03','CE-AI-03':'FREE-PAID','CE-AI-07':'CE-Q03-06','CE-AI-04':'AI-WORK','CE-AI-05':'ACCOUNT-MANAGER','CE-AI-08':'CE-Q03-04','CE-AI-06':'SHARED-ACCOUNT','CE-AI-09':'CE-Q03-05','CE-AI-10':'SIGNINS',
'CE-OWNER-05':'BUSINESS-AI','CE-OWNER-41':'OTHERS-AI','CE-OWNER-42':'STAFF-GUIDANCE','CE-OWNER-43':'STAFF-KNOWLEDGE',
'CE-OWNER-45':'BACKUP','CE-BACKUP-OTHER':'BACKUP-OTHER','CE-BACKUP-RECOVERY':'RESTORE','CE-BACKUP-CHECK':'CE-Q02-07',
'CE-OWNER-14':'SUPPORT-AI','CE-SUPPORT-AI':'CE-Q03-04','CE-SUPPORT-PC':'SUPPORT-PC','CE-SUPPORT-PC-NAME':'SUPPORT-PC-NAME',
'CE-OWNER-47':'ADVICE','CE-OWNER-48':'ADVISER','CE-AUTH-ANYONE':'ANYONE','CE-AUTH-CONFIRM':'AUTH-LIMITS',
'CE-WORK-OTHER':'CE-Q11-01','CE-WORK-PROBLEMS':'CE-Q10-01','CE-MATERIALS':'MATERIAL-LIST'
}
STAFF_LINKS={
'CE-STAFF-01':'ROLE','CE-STAFF-02':'STAFF-WORK','CE-STAFF-03':'CE-Q01-06','CE-AI-01':'AI-TOOL','CE-AI-02':'CE-Q03-03','CE-AI-03':'CE-Q03-06','CE-AI-04':'AI-WORK',
'CE-STAFF-04':'CE-Q01-09','CE-STAFF-05':'CE-Q01-10','CE-STAFF-06':'CE-Q03-01','CE-STAFF-07':'CE-Q04-04','CE-STAFF-08':'STAFF-HELP',
'CE-STAFF-09':'CE-Q10-01','CE-STAFF-10':'CE-Q10-02','CE-STAFF-11':'CE-Q10-04','CE-STAFF-12':'CE-Q10-12','CE-STAFF-13':'CE-Q13-02','CE-STAFF-14':'CE-Q13-03'}

COMMON = r'''
ROLE|What is your role in the business?|Identify the respondent's relationship to the work.|Owner. I handle quotes and customer enquiries.
OTHER-WORKERS|Does anyone else work in the business?|Understand other workers.|NONE|Ask about outside help separately, even when Just me is selected.
STORAGE|Where do you keep the information used for this work?|Identify relevant record locations.|Quotes are in our job system. Job notes are on paper.
STORAGE-OTHER|What other place do you use to keep this information?|Clarify the selected Other answer.|A paper folder in the office.|Ask only when Other is selected on the same record.
RECORD-PROBLEM|Would you like to add anything about those record problems?|Allow useful detail without private contents.|Two quote templates have different prices.|Optional; a blank stays blank.
PRIVATE-TYPE|What other type of information needs care?|Clarify an information category.|Unpublished product designs.|Types only.
PRIVATE-CHECK|What restrictions do you know about for these types of information?|Record known restrictions without expecting privacy expertise.|We may need the customer's permission. I need help checking.|Clarity Engine and the information owner resolve the required checks before use.
CONCERN|What type of information or sharing are you worried about?|Clarify a concern safely.|A customer email may have been added to AI.|Do not paste the email or identify the customer. Follow the agreed incident route.
OTHER-TASK|What other task would you like to understand?|Clarify an Other task.|Changing a booking.|Ask only the missing task; reuse the existing list.
WORK-PEOPLE|Who does each step? Who checks the finished work?|Separate workers and reviewers.|I prepare the quote. The owner checks it before sending.|Split into two short questions linked to the same task.
LEARN-FIRST|Which of your selected ways of learning would you try first?|Record an optional first preference.|A short demonstration.|Keep other preferences; no automatic ranking.
CAPACITY|How much time could you allow? What budget could you consider?|Understand capacity before agreeing work.|Time: about one hour a week. Budget: not decided.|Split time, setup budget and ongoing budget. Currency and GST basis needed for figures; no commitment.
IDENTITY|Your name and role|Identify the actual respondent.|NONE|A familiar field needs no invented identity. Leave blank until supplied; no automatic unknown identity.
SCOPE|What would you like this review to cover?|Agree topics before detail.|NONE|Show the proposed scope, exclusions and handling arrangements. The person makes an explicit decision; do not suggest consent.
SCOPE-OTHER|What else would you like this review to cover?|Clarify a requested topic.|How we handle booking changes.|A requested topic still needs agreed handling before detail.
NOTES|May Clarity Engine keep written notes and saved answers for the agreed review?|Obtain a separate notes decision.|NONE|Show exact purpose, readers, storage, retention, exclusions and stop/help route first. No preselected answer. If No or unresolved, no dependent saving, printing or sharing.
RECORDING|May Clarity Engine record this conversation using the agreed method?|Obtain a separate recording decision.|NONE|Show method, purpose, readers, storage and retention before the choice. No default. AI transcription, upload and sharing require their own matching decisions. Offer discussion without recording.
AI-TOOL|Which AI tool is this?|Identify one tool.|ChatGPT, but I need to check the plan name.|A name is an example, not a recommendation or feature promise.
FREE-PAID|Is this account free or paid?|Identify the reported plan basis.|NONE|Keep unsure and all choices unselected. Ask paid-plan detail only for that account when relevant.
AI-WORK|What do you use this AI account for? Is that business or personal use?|Separate account purpose and actual business use.|I use it for first versions of business emails.|Separate the two questions if needed. Do not silently treat personal use as business use.
ACCOUNT-MANAGER|Does someone look after this account's settings and access?|Find management responsibility.|NONE|Explain what looking after means. Follow up with who only if someone else is selected.
SHARED-ACCOUNT|Can anyone else use this AI account or its shared workspace?|Identify relevant shared use.|NONE|Include outside helpers. Separate access from ownership; do not assume one shared password.
SIGNINS|How do the people using this account sign in?|Understand reported sign-in arrangements.|NONE|Explain own sign-ins versus the same sign-in. Never request passwords or codes. A client report is not a verified control.
BUSINESS-AI|Does anyone use AI for this business, including you or outside helpers?|Establish business-wide use independently of personal experience.|NONE|For the historical Do you use AI variant retain the respondent-only meaning, and ask this as a separate missing business-wide check. Do not transfer the original No.
OTHERS-AI|Do other workers or outside helpers use AI for this business?|Find use the respondent may not perform.|NONE|Ask even if the respondent has never tried AI. Unknown keeps the confirmation question open.
STAFF-GUIDANCE|What guidance have people been given about putting business information into AI?|Understand rules already communicated.|We have said not to add private customer information.|Guidance does not prove compliance. Keep personal staff accounts outside unagreed collection.
STAFF-KNOWLEDGE|What do you know about business information other people put into AI?|Establish reported visibility.|I know about public website text, but we have not checked other use.|No answer example that pressures surveillance or blames staff; limitations stay explicit.
BACKUP|What do you know about backup copies for this work?|Find reported coverage before checks.|Our provider says the job files are backed up each night. Recovery is not checked.|A backup is a separate recoverable copy. Syncing or storage alone is not proof. Ask coverage, location and frequency separately.
BACKUP-OTHER|What other backup arrangement do you know about?|Clarify Other backup.|An external drive kept off site.|Do not infer recovery or completeness.
RESTORE|Has recovery from a backup actually been checked for this record or system?|Separate belief from observed recovery.|NONE|Distinguish checked, thought possible, failed and unknown. Later evidence records what was restored, by whom, when and limits; no preset success.
SUPPORT-AI|Who helps with AI account problems?|Find the AI helper.|I manage the account. No outside help is arranged.|Ask computer support separately; avoid repeating the contact list.
SUPPORT-PC|Who helps with computer problems?|Find device support.|Our computer support company.|This can be different from the AI helper.
SUPPORT-PC-NAME|Which person or provider helps with computer problems?|Identify the selected helper.|Our existing computer support provider.|Reuse a contact already listed; no sign-in details.
ADVICE|Does anyone advise you about changes to your AI setup?|Identify advice relationships.|NONE|Advice is not authority to make changes. Ask who only if relevant.
ADVISER|Who gives that advice?|Identify the adviser.|Our computer support provider.|Reuse contact; do not assume capability or authority.
ANYONE|Which specific people do you mean by Anyone?|Resolve dangerously broad authority wording.|NONE|Preserve the original choice as a report. Require limits and authority evidence before exact actions; do not convert to permission for everyone.
AUTH-LIMITS|Who can confirm what each person may approve?|Find an authority check.|NONE|Discuss the exact plan, spend, access or change separately. No example approval or universal role assignment.
MATERIAL-LIST|Which existing materials might help answer the agreed questions?|Identify potentially useful material.|A blank quote template may help explain its required fields.|Clarity Engine gives the reason first. Reference only; no default request for every category.
STAFF-WORK|What work do you personally do most often?|Understand the staff member's own scope.|I book jobs and answer customer enquiries.
STAFF-HELP|Who can you ask about using AI for work?|Find a staff support route.|My manager, or no one arranged yet.|Own choice and reader restrictions must be established first.
'''

NOTES_FIELDS={
'CE-NOTES-01':'REVIEW-AUTH','CE-NOTES-02':'SCOPE','CE-NOTES-03':'NOTES','CE-NOTES-04':'READERS','CE-NOTES-05':'KEEP-WHERE','CE-NOTES-06':'KEEP-HOW-LONG'}
EXTRA = r'''
REVIEW-AUTH|Who has agreed the business review scope, and who is completing it?|Keep business authority and individual participation separate.|NONE|Two separate records. Business agreement cannot decide a staff member's collection, readers or attribution choices.
READERS|Who may read these answers and any summary made from them?|Agree exact readers before collection.|NONE|No default readers or suggested approval. Explain attribution and possible identification from roles, sites or combined facts.
KEEP-WHERE|Where may these answers and notes be kept?|Agree a specific storage destination.|NONE|Explain the proposed client-only location and method before the choice; keep reusable Clarity Engine material separate.
KEEP-HOW-LONG|How long may these answers and notes be kept?|Agree retention and later handling.|NONE|Clarity Engine proposes a reasoned period for discussion. Leave it undecided until explicitly agreed.
MAT-AVAILABLE|Is this material available if it is needed?|Identify availability only.|NONE|No example Yes. Do not supply it yet; availability, willingness and permitted use stay separate.
MAT-OWNER|Who owns this material or can confirm its sharing rules?|Identify the information or rights owner.|Our business owns the template; the supplier supplied the images.|Creator, provider and owner may differ.
MAT-USE|May Clarity Engine use the named copy for this exact agreed purpose and method?|Obtain a bounded material-use decision.|NONE|Replace vague agreed setup with the displayed copy/version, purpose, method/account, readers, storage/retention, actions and conditions. No inherited Yes or AI-upload permission.
MAT-REF|What is its file name or reference? Are there known restrictions?|Locate possible evidence safely.|Quote template in the Templates folder. Sharing rules need checking.|Split reference and restrictions; no private contents, access links or credentials.
INFORMATION-AUTHORITY|Who can decide whether this information may be used, and under what conditions?|Find the relevant information authority.|NONE|Record the role and limits without granting permission. Ask that person for a scoped decision before use.
'''

BASIC = r'''
business|Business name|Link the form to the correct business.|NONE|Reuse the confirmed business name. No made-up company is needed in a familiar field.
owner|Your name and role|Identify the respondent.|NONE|Use the respondent's own name; no example identity or unknown shortcut.
businessWork|What does the business sell? Who buys it?|Understand the offer and customer groups.|We repair garden equipment for households and local gardening businesses.|Use two short answer areas; reuse existing business and customer answers.
outsideHelp|What outside help does the business use?|Find relevant helpers and handovers.|A bookkeeper handles accounts. A website contractor updates products.|Remove pilot-specific Upwork and CSM statements from reusable copy. Follow up on work, handovers and actual access separately.
goals|What would make your working week easier?|Find a business outcome.|Less retyping and fewer missed quote follow-ups.|Reuse this when choosing a task later; no promised saving.
aiExperience|Have you personally tried AI, such as ChatGPT?|Identify personal experience.|NONE|Define AI once; keep unsure valid. No personal experience does not mean no business use.
aiUse|What have you tried using AI for? What worked or was difficult?|Understand experience.|I tried drafting emails. It helped with wording but added details.|Split use, success and difficulty into short prompts; distinguish personal and business use.
aiAccounts|Which AI tools do you use?|Identify the relevant account list.|ChatGPT. I need to check the plan name.|Move plan, ownership, manager and access into separate linked fields; do not repeat them here.
devices|Which devices do you use for this work?|Identify relevant devices.|A laptop in the office and a phone used at job sites.|Only ask devices relevant to the handling method; no serial numbers or private identifiers.
emailApp|Which app do you open to read business email?|Distinguish email app from provider.|I read email in Apple Mail.
emailHost|Which service holds your business email?|Find the mailbox provider.|I read it in Apple Mail, but Microsoft 365 provides the mailbox.|An app and a provider can be different. I don't know yet is valid; support can confirm.
emailLocal|Is any important business email kept only on a computer?|Identify local-only records.|Old mail is in an archive on the office computer. I need to check whether it exists elsewhere.|Ask location and coverage separately if unclear; no mailbox access requested.
emailVolume|About how many mailboxes are used? About how many years of email are kept?|Scope email coverage.|Two mailboxes, with about five years of email.|Two small answers; estimates are enough. No message count or contents needed.
emailHabits|How do you find a conversation? How do you know it needs a reply?|Understand retrieval and follow-up.|I search by customer and flag messages needing a reply.|Separate finding from next-action tracking.
websiteEntry|How does a website enquiry or order reach you?|Understand the current entry route.|The website sends an email. I enter the job in our system.|Check the tool and next record only where relevant.
recordTruth|If records disagree, where do you check the current facts?|Identify authority for each information type.|Prices come from the current price list; job status comes from the job system.|Do not assume one system is authoritative for everything.
protect|What types of information need protection or permission before sharing?|Identify restrictions early.|Customer details, staff pay and supplier prices.|Types only. No actual private examples.
access|Who can see or change this information now?|Understand actual access.|The administrator can see quotes. Only the owner can change prices.|Ask for the named system or information type. Current access is separate from authority to approve access.
setupChecks|What sign-in and device protections do you know are in place?|Record reported protections.|We use separate sign-ins. I need help checking the other settings.|Split into named account/device checks; no beginner certification or prefilled pass.
backup|What information is backed up? Where and how often?|Identify reported backup coverage.|The job files are backed up nightly by our provider. Email coverage needs checking.|Three short prompts; storage and syncing do not establish recoverability.
recovery|Has anyone checked that a backup of this system can be restored?|Identify observed recovery.|NONE|Use unselected choices. Ask what, who, when and limits separately; no suggested successful result.
recoveryDetails|What was restored? Who checked it, and when? What was not checked?|Record the recovery observation.|NONE|Use labelled blank fields. A sample successful restore would risk becoming evidence. Keep failed and partial outcomes visible.
aiProjectsUse|Do you keep related AI chats or files together in a named space?|Explain grouped AI work.|NONE|A named space keeps related chats or files together where the tool offers it. Keep Not sure what this means valid; no feature promise.
aiProjectsDetails|What is each AI space for? Who can use it?|Understand purpose and audience.|One space holds public service descriptions. Only I use it.|Separate name, account, contents by type, readers and editors; no private contents.
aiSavedGuidance|Have you saved instructions or an assistant to use again?|Understand repeated guidance.|I saved an instruction to use NZ spelling.|Ask purpose, location and manager separately; no need to paste instructions.
aiSecurityApplied|Have any privacy or security measures been put in place for AI use?|Record reported practice.|NONE|Explain with separate sign-ins and rules about private information. This is a report, not proof.
aiSecurityDetails|Which measures are in place for each AI account?|Scope reported protections.|We use separate sign-ins and a rule against adding staff pay.|Ask current practice only; link actual check records separately.
aiSecurityCheck|What has been checked for this account, by whom and when?|Record evidence of a check.|NONE|Checker-only observation fields. Unknown and not checked stay separate from failed; no sample pass.
aiWritingInterest|Would help matching your usual writing style be useful?|Explore a preference.|NONE|Interest only. A checked email reply can explain the purpose; no setup or information-use permission.
aiWritingStyle|How should the writing sound? What should it avoid?|Describe tone.|Friendly and brief. Avoid sales language.|Split desired style and exclusions; agree handling before requesting a private writing sample.
aiLinksCurrent|Is AI already connected to any business tools?|Identify current connections.|NONE|Explain a connection as letting one tool use information or actions in another. If Yes, ask each tool and account separately.
aiLinksAccess|What can each connection read or change? Who agreed this?|Separate capability and authority.|NONE|Show one connection at a time. Split read/change scope, decision, manager and removal contact. Reported capability is not verified access or permission.
aiEmailInterest|Would you like to discuss possible help with email?|Explore a need before a connection.|NONE|Show unselected Yes, Maybe, No and unsure. Explain that any access or changes need separate agreement.
aiCalendarInterest|Would you like to discuss possible help with your calendar?|Explore scheduling needs.|NONE|Possible help must be checked; interest grants no calendar access or changes.
aiDriveInterest|Would you like to discuss possible help using selected business files?|Explore file-related needs.|NONE|No upload, access or connection approval. Keep No and unsure valid.
aiMcp|Does AI use any connected tools or services for this work?|Use an observable question before a technical label.|I am not sure. Our support provider can check.|Move MCP, meaning Model Context Protocol, to an optional support question. Do not make the client identify a protocol.
aiHooks|Does anything run automatically when you use an AI tool?|Understand event-driven behaviour.|A check runs before an action. I do not know how it was set up.|Move hooks to optional technical follow-up. Do not assume this feature exists in the client's tool.
aiCommands|Do you use a saved shortcut to start a repeated AI task?|Explain commands by their purpose.|I use a saved shortcut to prepare a weekly summary.|No command syntax required; technical details only if useful.
aiAutomations|Does any AI work run at a set time or after something happens?|Identify current scheduled or triggered work.|A summary is scheduled each Monday.|Ask what starts it, what it can do and who manages it separately. Example is not permission to schedule anything.
aiApi|Do any apps send information to AI automatically or ask it to do work?|Explain an API connection by observable behaviour.|Our provider set something up, but I do not know the details.|Move API, meaning application programming interface, to support follow-up. No access keys or tokens.
aiOtherSetup|Are there other AI tools or shortcuts already used? Are there ideas for later?|Separate current state from interest.|Used now: a saved writing instruction. Later: help with quote replies.|Two distinct answers; an idea cannot populate a current configuration.
aiConnectionChecks|What checks happen before a connected tool acts? What would you want checked in future?|Separate current practice from desired controls.|Now: I check draft messages. Later: I want prices checked against the current list.|Separate now and later. Mandatory sending, spending, record-change and deletion authority remains regardless of the answer.
workflowList|Which repeated tasks take time or cause frustration?|Find business work worth understanding.|Preparing quotes, changing bookings and finding job notes.|Use neutral examples from more than one business type; no Xebra default.
workflowGaps|Which tasks still need to be described?|Keep unfinished scope visible.|Booking cancellations still need a walkthrough.|Clarity Engine maintains this from recorded gaps; client should not rebuild an audit list.
xebraUse|What do you use {{business.systems}} for today?|Understand a confirmed tool's use.|Customer records and quotes.|Replace the pilot tool only with a confirmed relevant system. Ask version and where it runs separately.
quoteStart|Where do you start preparing a quote?|Find the first source or tool.|I start with the customer email and our quote template.
quoteContents|What must each quote include?|Understand required contents.|Work description, quantity, price, GST basis and terms.|Ask calculations and sources separately only where needed; no actual prices required yet.
xebraTrigger|When do you enter the quote in {{business.systems}}?|Find the entry trigger.|After the owner has checked it, before it is sent.|Confirm the tool; do not presume the pilot process.
xebraMatch|How do you find the right customer and job record?|Understand record matching.|I search by customer reference, then check the job number.|Ask creating a new record and duplicates as relevant follow-ups.
xebraRepeats|What changes when a quote has several products or a new version?|Find relevant variations.|Each product gets a line. A changed quote gets a new version.|Split products and revisions; retain old approved versions under permitted retention.
xebraBurden|How often do you enter quotes? How much working time does each take?|Understand copying effort.|About 10 quotes a week, roughly 15 minutes each, estimated.|Separate working, waiting and corrections; link shared time records.
xebraErrors|What mistakes happen when details are copied? How are they found?|Understand errors and checking.|A quantity can be missed. I compare each line with the original quote.|Split error, check and interruption/recovery where relevant.
xebraOptions|Have you seen or had support confirm a way to move information into or out of this tool?|Find known capabilities.|Support mentioned importing a spreadsheet. It has not been checked.|Do not infer compatibility, availability or authority to connect.
xebraSupport|Who can confirm this tool's options and costs?|Find capable support.|Our software provider.|Reuse the contact and record unresolved questions.
quoteFollowup|Where do you track quotes awaiting a reply? When do you follow up?|Understand next actions.|We mark sent quotes in the job system and review them weekly.|Ask total value separately only when needed, with period, currency, GST, authoritative scope and financial review.
brandGoal|What will the finished image be used for?|Distinguish preview from production.|A customer preview, not the file used for printing.|Show only when the selected task uses artwork.
brandInputs|What files or information do you start with?|Identify necessary inputs.|A product photo, logo and placement notes.|References and types only; origin and permission need their own checks.
brandRights|Who can agree how these images may be used and shared?|Find rights authority.|NONE|A logo or photo being available does not permit AI use. Ask exact item, rights, method and audience separately.
brandTool|Which tool do you use for this image task?|Find the actual tool.|An image editor. I need to check its name and plan.|Reuse tool/account records; no ChatGPT default or feature promise.
brandKyleExample|Which image example helps explain this task? What worked?|Find relevant evidence.|A product preview where the logo placement was right.|Use a neutral person reference; no Kyle in reusable copy. Agree handling before obtaining files.
brandKylePrompt|What instructions did you give the tool for that example?|Understand the method only when needed.|I asked it to place the logo on the front and keep the lettering unchanged.|A description is enough first. Request exact text only for a named evidence gap and permitted handling; no private prompt by default.
brandKeep|What must stay unchanged? What may change?|Clarify exactness.|Keep the lettering and colours. The background may change.|Two answer areas; no inferred image-editing permission.
brandChecks|What do you check in the image? Who must agree before it is used?|Separate accuracy checking and approval.|I compare the lettering with the original. The customer approves the preview.|Reported practice only; exact sharing/production authority remains separate.
brandFailures|What goes wrong or needs repeated attempts?|Find difficulties.|The lettering changes, so I retry or edit it manually.
brandCostMeaning|What cost or limit are you seeing?|Distinguish money, usage limits and time.|A usage warning appears after several attempts.|Do not presume tokens are money. No billing or payment details.
brandUsage|How many attempts and how much time does one usable result take?|Measure relevant effort.|About four attempts and 20 minutes, estimated.|Ask actual charges separately only if needed, with period, currency and GST. Reuse time to avoid counting twice.
brandReuse|What stays the same between jobs? What changes?|Identify reusable instructions.|The layout stays the same. The logo and product change.|Keep human checks distinct from reusable content.
brandDemo|How would you prefer to explain this task later?|Choose a possible demonstration method.|NONE|A preference is not recording, screen-sharing, collection or AI permission. Discuss another way and unsure remain valid.
customerHistory|How do enquiries reach you? Where do you find returning customers' history?|Separate arrival and history.|New enquiries arrive by email. Past jobs are in the job system.|Split enquiry source, arrival, history and next action. Reuse their existing records.
supplierKnowledge|Where do you check product details and current supplier prices?|Locate authoritative supplier information.|The supplier's current catalogue and price list.|Ask supplier reliability and previous lessons separately if relevant.
orderStart|What happens after a quote is accepted?|Understand order creation.|I confirm quantities, place the supplier order and record it against the job.|Link the actual steps and approval records; no permission to order.
orderTracking|Where do you track approvals, work progress and delivery dates?|Understand status tracking.|The job system holds approval and delivery status.|Split approval, production and delivery as relevant; current record access does not prove complete coverage.
financeFlow|How do invoices, payments and supplier bills link to a job?|Understand financial record flow.|Invoices are in accounting software and carry the job reference.|Describe one relevant flow at a time. No private transactions, calculations or reconciliation conclusions by default.
taxRecords|Where are accounting and tax records kept? Who checks them?|Find records and a capable reviewer.|The accounting system holds them. Our bookkeeper checks them.|Two short prompts; no tax advice or correctness certification.
reorders|How do you follow up after delivery or recognise repeat work?|Understand repeat work.|I note a possible follow-up date in the customer record.|No marketing or customer-contact permission.
ownerMemory|What important work information do you rely on remembering?|Find unrecorded dependencies.|A promised follow-up date that is not in the diary.|Describe the type without customer details.
continuity|If you were away, what would someone struggle to find or finish?|Find continuity gaps.|They might not know which quotes need a reply.
visibility|What would you like to see in a short daily overview?|Find useful information needs.|Quotes awaiting replies and jobs due today.|Desired view only; no live reporting or completeness promise.
caseGaps|Which kinds of jobs have we not yet understood?|Find useful variation.|A cancelled booking and an urgent job.|No arbitrary sample count; narrow claims to actual coverage.
practicePrompt|What would you ask AI to do with the practice enquiry shown here?|Observe the learner's starting point.|NONE|Provide the same neutral practice scenario first. Do not preload a model answer; it would mask support needs. Give teaching feedback afterwards.
practiceCheck|How would you check a price or delivery promise suggested by AI?|Observe the learner's checking approach.|NONE|I don't know yet is useful. No model answer before the response; learning preference is not demonstrated competence.
practicePrivacy|What would you remove or ask about before adding this practice email or logo to AI?|Observe privacy judgement.|NONE|Use non-private practice material. Keep the answer empty; explain and teach after their attempt.
trainingFirst|What would you most like help learning first?|Choose relevant support.|Writing a clear request and checking the reply.|Ask only a few relevant topics; do not require all twelve confidence ratings.
learningStyle|How would you prefer to learn?|Find a practical preference.|Watch a short example, then try with written steps.
learningTime|What time and practical help could you allow for learning?|Understand capacity and access needs.|Half an hour a week with short written steps.|No commitment or health disclosure; individual completion must work.
priority|Which task should we investigate first? Why?|Choose a task from the list.|Quote preparation, because we enter the same details twice.|Split the task link and reason; no ranking or implementation authority.
success|What would a useful improvement look like?|Define a desired outcome.|Less retyping, while keeping the final price check.|Avoid anchoring a specific percentage or time saving before measurement.
constraints|What must any change fit around?|Find practical limits.|Keep the current job system and avoid extra monthly costs.|Prompt with time, budget, tools and rules as categories; numbers need units and no spend approval.
humanChecks|Which decisions or actions need a person's approval?|Identify extra human checks.|Prices, customer promises and messages before sending.|Mandatory controls remain even if not listed; the owner may not control every approval.
authority|Who may approve the plan, costs, access and specific changes?|Separate decision authority by type.|NONE|Use separate rows per decision with limits and evidence. No suggested universal owner approval.
evidenceNext|What needs checking next?|Identify the smallest useful evidence check.|Whether our quote template can reuse existing details.|Clarity Engine proposes a gap-based check and reason; client need not invent the evidence plan.
nextSession|What should we return to next time?|Record one useful continuation.|Finish describing booking changes.|Clarity Engine summarises unfinished work for confirmation; no automatic session booking.
returnMethod|Who may receive the saved answers? How may the copy be returned?|Agree readers and delivery.|NONE|Split readers, destination and method. Reuse current agreement; any new use needs matching permission. No automatic send.
people|Who does this work or helps with it?|Identify people in the task.|I prepare quotes. A contractor checks artwork.|Ask actual work first, proposed future access separately. Reuse contacts.
helpers|Who can help confirm software, account or backup details?|Find support for unknown facts.|Our existing computer support provider.|No need to invent a helper; No help arranged is valid.
aiPrimary|Which AI tool does the business use most, if any?|Identify primary current use.|We mainly use ChatGPT.|Not personal preference or proposed future use; no plan-feature assumption.
aiPrimaryPlan|What plan is that AI account on?|Identify its actual plan.|I know it is paid, but need to check the name.|Separate ownership and management; reuse account fields.
brandSteps|Which task and step describe this image work?|Link artwork detail to the shared workflow.|The Prepare preview step in the artwork task.|Ask only missing detail; no duplicate step list.
brandKyleWorkflow|What steps did the person take to create this image?|Understand relevant actual method.|Choose the starting files, give instructions, check the preview, save the result.|Remove Kyle from reusable wording. Use the existing step record; exact files/prompts need handling scope.
person|Who does this step?|Identify a worker.|The administrator.|Use in step context only; permission decision uses a separate treatment.
hasHelp|Do outside consultants or contractors help the business?|Identify relevant outside work.|NONE|If Yes, ask what work and reuse contacts. No gives no conclusion about customers, suppliers or shared access.
aiTools|Which AI tools do you personally use?|Identify respondent tool use.|NONE|Keep I do not use AI tools and unsure available; ask business-wide use separately.
emailManage|Which listed tool do you use to read business email?|Reuse the email app record.|Choose the email app already listed.|Select a confirmed tool; do not duplicate it or treat app as provider.
emailProvider|Which service provides your business mailbox?|Find the provider.|NONE|Explain app/provider difference with Apple Mail and Microsoft 365 as one possible pairing. Keep unsure; no default provider.
recoveryPersonal|Have you personally tried restoring a file or record from a backup?|Identify this person's experience.|NONE|Personal experience differs from business recovery testing by a helper. Follow up independently where relevant.
recoveredResult|What happened when you tried to restore it?|Record the actual experience.|NONE|Leave results empty until supplied. Ask what was restored and what failed or remained unchecked.
projectsUse|Do you keep related AI chats or files together in a named space?|Understand grouped work.|NONE|Explain the purpose in one line and retain unsure. Tool-specific features need later verification.
savedUse|Have you saved instructions or an assistant for repeated work?|Understand reusable guidance.|NONE|A saved request to use NZ spelling is an explanatory example, not a selected answer or required feature.
artStep|Which listed artwork step do these details describe?|Link details to one step.|Choose the artwork step already entered.|Show step titles and parent task; no invented reference.
artExact|What must stay unchanged in this artwork?|Record exactness requirements.|NONE|Explain lettering, colours and proportions; leave selections empty. Ask only for the selected artwork step.
artCost|What kind of cost or limit are you seeing?|Distinguish limits, time and charges.|NONE|Explain a usage warning, time spent or an actual charge. Do not treat a limit as money.
artAttempts|If cost is being investigated, how many attempts or charges make one usable result?|Scope a relevant cost question.|About four attempts per usable image, estimated. Charge not known.|Optional unless the claim needs it; reuse time, record currency/period if actual charges matter.
priorityWorkflow|Which listed task would you like to look at first?|Choose one task.|Choose one of the tasks you listed.|No default selection; unsure or no choice creates a question summary.
priorityReason|Why would you like to look at this task first?|Record the reason.|It involves repeated typing and frequent corrections.
usefulResult|What would you like to be easier or better?|Record the desired result.|Enter the details once, with a final check.|Not measured or forecast benefit.
prioritySteps|Which listed steps are slow, awkward or often need correcting?|Locate relevant difficulty.|Choose the steps already described.|Blank can mean no selected step; do not silently turn it into no difficulties.
writingInterest|Would you like to discuss help matching your writing style?|Separate interest from setup authority.|NONE|The original asks set up. Treat the rewrite as a new discussion-only question; never transfer the old answer into implementation permission.
writingStyle|How would you like the writing to sound?|Describe tone.|NONE|Explain style with friendly, brief or direct as categories. Keep selections empty and allow own words.
writingComment|Anything you want the writing to include or avoid?|Find specific wording needs.|Use plain words and avoid sales language.|Optional blank remains blank.
linksCurrent|Is AI already connected to any business tools?|Identify reported current connections.|NONE|If Yes, ask each account, tool and read/change scope separately. Unsure requires a short follow-up.
automaticWork|Does anything run automatically or move information between your tools?|Use observable behaviour instead of technical labels.|A website enquiry creates a job record.|Separate current behaviour from future ideas. Support supplies technical detail only where necessary.
learningTopics|What would you like help learning first?|Choose useful support.|NONE|Short explanations can describe writing requests, checking answers and using files. No selected default; allow other and unsure.
learningWays|How would you prefer to learn?|Choose practical support.|NONE|Keep choices unselected; add unsure or help me choose. A preference is not competence.
permissionPerson|Who is making these permission decisions, and in what role?|Identify the actual decision maker.|NONE|No example identity. Confirm authority for each decision, not merely a name.
permissionScope|What have we agreed this review will cover?|Confirm the exact review scope.|NONE|Display the proposed scope and exclusions first. No preloaded agreement or broad AI setup assumption.
permissionDate|When were these permissions actually agreed?|Date the real decision.|NONE|No automatic date implying agreement. Record date only after an explicit scoped decision.
notesPermission|May Clarity Engine keep written notes and saved answers for this agreed review?|Obtain a notes decision.|NONE|Display purpose, method, readers, storage, retention and stop/help first. No preselected Yes. If No or unresolved, do not save, print or share dependent answers.
recordPermission|May Clarity Engine record this conversation using the agreed method?|Obtain a separate recording decision.|NONE|Explain the method and handling first. Recording consent cannot authorise AI transcription, upload or sharing; offer a no-recording route.
'''

REPEATS = r'''
repeat.systems/name|Tool or record name|Identify a relevant tool once.|Business email, job system or paper diary.|Use confirmed {{business.systems}}; pilot names are not defaults.
repeat.systems/purpose|What do you use this tool for?|Link the tool to work.|Preparing quotes and keeping job records.
repeat.systems/where|Where do you use it? Where is its information kept?|Separate the app location and storage.|I use it in a browser. I do not know where the provider keeps the information.|Two answers; ask support for needed facts rather than expect cloud knowledge.
repeat.systems/records|What types of business records are kept here?|Understand record scope.|Customer contacts, quotes and job notes.|Types only; no contents.
repeat.systems/entry|How does information get into this tool? How does it leave?|Understand transfers.|I type enquiries in and email quotes out.|Split directions and link relevant source/destination; actual capability still needs checking.
repeat.systems/source|Which facts do you check in this tool when records disagree?|Identify authority by information type.|This is where we check current job status; prices are checked elsewhere.|A trusted record report is not proof of complete or current coverage.
repeat.systems/owner|Who controls this account? Who manages it? Who can see or change it?|Separate ownership, administration and actual access.|The business controls it. Our provider manages access. The administrator enters jobs.|Three linked answers; reuse contacts. No inferred change authority.
repeat.systems/plan|What version or plan is it? Who provides support? What does it cost, if relevant?|Unbundle technical and commercial details.|Plan: need to check. Support: our provider. Cost: not known.|Split into separate fields; do not demand an invoice or payment details.
repeat.systems/volume|About how much information is here, and how far back does it go?|Scope relevant record coverage.|About five years of quotes. We have not counted them.|Estimates accepted; no arbitrary full inventory.
repeat.systems/find|How do you find the right record or file?|Understand retrieval.|Search by job number, then check the customer reference.
repeat.systems/limits|What is difficult, missing or entered more than once?|Identify tool friction.|The same address is typed into both the quote and invoice.
repeat.systems/backup|What is backed up for this tool? Has recovery been checked?|Separate coverage from recovery evidence.|Our provider backs up job files nightly. Recovery needs checking.|Separate the backup description and actual-check record; no assumed pass.
repeat.systems/links|What ways of moving information have you seen or had confirmed?|Identify reported import/export or connection options.|Support mentioned spreadsheet import. We have not checked it.|Unknown is valid. No compatibility or access guarantee.
repeat.systems/version|What version or plan name can you see, if relevant?|Identify the actual environment.|I can see a plan name, but need help finding the version.|No current product list or feature promise needed; preserve names as supplied.
repeat.systems/support|Who provides support for this tool?|Find help.|The software provider's support team.|Reuse a contact or public support-page reference. No private access link.
repeat.systems/cost|What does this tool cost, if relevant?|Understand a scoped cost.|NZD 50 a month, excluding GST, estimated.|Show currency, period, GST and measured/estimated basis. No payment details or spending approval.
repeat.systems/capability|What options has support actually confirmed for moving information?|Distinguish confirmed capability reports from guesses.|NONE|Support/checker field: record source, date, product/version and limits. A sample confirmation must not become proof.
repeat.workflows/name|What do you call this task from start to finish?|Name one reusable workflow.|Prepare and send a quote.|Explain workflow once as the steps followed to get a job done. Chosen title needs a real value.
repeat.workflows/owner|Who is responsible for this task?|Identify responsibility.|The administrator.|Different from each step's worker; reuse contacts.
repeat.workflows/otherInvolvement|Does anyone else take part in this task?|Find handovers and decisions.|The customer confirms the details and the owner checks the quote.|Include suppliers or helpers only if relevant; no need to repeat contacts.
repeat.workflows/frequency|How often does it happen? How much time is spent working and waiting?|Unbundle frequency and duration.|About 10 a week; 20 minutes working each; usually a day waiting, all estimated.|Separate value/period/basis, working/waiting and corrections. No double counting totals and steps.
repeat.workflows/trigger|What starts this task?|Identify the start point.|A customer asks for a quote.
repeat.workflows/finished|How do you know this task is finished?|Define the end point.|The checked quote has been sent and the follow-up recorded.|Describe current practice, not an automatic action.
repeat.workflows/stages|Which parts of a job does this task cover?|Clarify the boundary.|From receiving an enquiry to sending the quote.|Use existing step links, not a second long description.
repeat.workflows/example|Which example helps explain this task? How was it checked?|Link scoped evidence.|Example A, described from memory. No record checked yet.|Reference only; split memory, shown and checked. No real customer identifier required.
repeat.workflows/pain|Which steps lose time or lead to mistakes?|Locate difficulty.|Retyping the quantities into the invoice.
repeat.workflows/exceptions|What changes for an urgent, repeat, unusual or cancelled job?|Identify relevant variations.|Urgent work needs an availability check before a date is promised.|Ask only relevant variations and record gaps.
repeat.workflows/frequencyValue|How many times does this task happen in the period below?|Record frequency as a usable count.|About 10, estimated.|Put period and measured/estimated/not tracked alongside. Do not parse vague text into exact numbers silently.
repeat.workflows/frequencyPeriod|What period does that count cover?|Explain the frequency unit.|NONE|Show Day, Week, Month, Year or As needed as unselected choices. As needed needs a bounded estimate before a calculation.
repeat.workflows/frequencyBasis|Did you count it, estimate it, or is it not tracked?|Explain basis without jargon.|NONE|Keep choices unselected. A client estimate is not measured data.
repeat.workflows/working|How many minutes do you spend actively working on one task?|Separate active work from elapsed time.|About 20 minutes per quote, estimated.|Waiting goes in the next field. Use a range if needed; no 0 default.
repeat.workflows/waiting|How long do you wait for replies or other work on one task?|Measure elapsed waiting separately.|About one working day waiting for a reply, estimated.|Accept familiar units and retain raw wording; convert only with an explicit basis. Waiting is not labour saving.
repeat.workflows/timeBasis|Were these times measured, estimated or not tracked?|Record the basis for each time.|NONE|One basis may not cover working and waiting; allow separate bases. No automatic estimate or zero.
repeat.workflows/coverage|Have we described this task, or should we return to it?|Track description progress.|NONE|Facilitator summary for confirmation. Described is not verified, complete or approved.
repeat.workflows/resultMethod|What would you look at to tell whether this work helps?|Choose an outcome measure.|NONE|Explain quotes accepted, replies or feedback as categories. Allow Not tracked; no promised impact.
repeat.workflows/resultPlace|Where would you check that result? What period would it cover?|Scope measurement.|The quote list for one month.|Separate source and time window. Confirm access and authoritative scope before conclusions.
repeat.workflows/resultValue|What have you actually seen or measured?|Record an observation and basis.|We think replies are quicker, but have not measured them.|Numbers need units, period and basis; a qualitative observation is valid. No sample numeric success.
repeat.workflows/variation|What was different on another job or promotion?|Find relevant variation.|One job needed customer changes after approval.|Avoid duplicate exception answers; link if same meaning and scope.
repeat.workflows/roughList|Optional: list the main steps, one per line.|Provide a quick start without requiring detailed modelling.|Read enquiry; prepare quote; check quote; send quote; record follow-up.|Display as a separate example, never populate real step records automatically. Any add-example control must clearly create suggestions needing confirmation.
repeat.workflows/sequenceBasis|How was this step list put together?|Distinguish supplied and suggested sequences.|NONE|Explain entered by you, suggested and needs checking, or confirmed with the owner. No preset confirmation.
repeat.steps/name|What do you do at this step?|Name one action.|Check the quote quantities.|Show the parent task and step number; chosen title needs an actual value.
repeat.steps/person|Who does this step?|Identify the worker.|The office administrator.|Role or linked contact; no new authority inferred.
repeat.steps/tool|Which tool or record do you use at this step?|Identify relevant tools.|The quote screen in our job system.|Reuse a listed tool. If more than one, explain each use briefly.
repeat.steps/software|Which listed tool or record do you use at this step?|Reuse tools.|Choose the job system already listed.|Show readable labels, not internal codes; allow none or unknown where truthful.
repeat.steps/input|What information do you need here? Where does it come from?|Understand inputs.|Quantities from the customer enquiry and prices from our current list.|Two short fields or a brief paired answer; reference only.
repeat.steps/action|What do you do at this step?|Describe actual work.|Read the enquiry, check the quantity, then enter it in the quote.|Ask clicks and technical detail only for the relevant copying or automation investigation; no full click diary by default.
repeat.steps/output|What is ready afterwards? Where is it saved or recorded?|Understand the result and destination.|A checked quote in the job system, linked by job number.|Split result and location if needed.
repeat.steps/transfer|What do you copy or type again, and from where to where?|Find repeated entry.|Product code and quantity, from the quote into the order.|Detailed field mapping only if needed; no actual private values.
repeat.steps/time|How long do you work on this step? Is there waiting as well?|Scope step effort.|About five minutes working, estimated. No waiting at this step.|Separate working/waiting/basis and units. Avoid adding whole-task totals again.
repeat.steps/check|What do you check before finishing? Does anyone need to approve the next action?|Separate accuracy checks and approval.|I compare quantities with the enquiry. The owner approves the price before sending.|Mandatory authority remains; reported checks are not verified performance.
repeat.steps/deadline|Where do you record what needs to happen next, and when?|Find next-action tracking.|In the job record, with a follow-up date.|No dates or reminders created from this answer.
repeat.steps/failure|What can go wrong at this step? What do you do then?|Understand recovery and exceptions.|If the quantity is missing, I ask the customer before proceeding.|Two short prompts; use a role or existing help contact if needed.
repeat.steps/unknown|What still needs checking about this step?|Record a targeted gap.|Whether the software can reuse the quantities.|Clarity Engine summarises known gaps; no burden to invent technical questions.
repeat.steps/materials|Which listed material do you use at this step?|Reuse a material reference.|Choose the quote template already listed.|Reference does not upload, fetch or authorise use.
repeat.steps/kind|Which description best matches this step?|Select relevant detail.|NONE|Explain using the named action. Permit Other and unsure. A classification must not erase or silently reactivate hidden detail.
repeat.steps/approval|Who needs to check or approve this step before it goes ahead?|Identify reported approval responsibility.|NONE|Separate checking from authority. No approval needed is only a reported answer and cannot remove mandatory controls.
repeat.steps/arrival|How does this enquiry reach you?|Separate arrival from marketing origin.|NONE|Show only Receive enquiry; phone, email or website form are delivery channels. Ask how the person heard of the business separately.
repeat.steps/origin|How did the customer hear about the business, if known?|Explain enquiry origin.|They said another customer recommended us.|Keep unknown. This differs from email or phone arrival; no inference from channel.
repeat.steps/fit|How do you decide whether the business can help with this enquiry?|Understand suitability.|Check the type of work, location and availability.|Show for Decide fit only.
repeat.steps/notFit|What do you do if the work is not suitable?|Understand decline/referral route.|Explain that we cannot take it on, or suggest a relevant specialist.|No recommendation about an actual customer or authority to send.
repeat.steps/followup|How do you decide when to follow up?|Understand current contact timing.|Review unanswered quotes each week.|Applies to the relevant reply, relationship or repeat-work step; no automatic contact permission.
repeat.steps/noReply|What do you do if the customer still does not reply?|Find a stopping route.|We close the quote after the agreed follow-up period.|Only Await reply; record actual practice, no invented deadline.
repeat.steps/relationship|What do you do to help a new customer or keep in touch?|Understand relationship work.|We explain what happens next. We contact existing customers only when needed.|Nothing separate is valid. No marketing permission.
repeat.steps/repeat|Do you currently do anything to encourage repeat work or referrals?|Separate current activity from interest.|NONE|Show for the relevant step; preserve No. Ask future interest separately if useful.
repeat.steps/repeatAction|What do you do to encourage repeat work, and when?|Describe a selected repeat action.|We note a service reminder for later review.|Ask only when repeat is Yes on this same step. No automatic message or calendar entry.
repeat.steps/customerRecord|Where do you keep customer history and preferences?|Find a customer record.|In the job system. Next actions are in the diary.|Next action is separate. Allow not recorded or I rely on remembering explicitly, rather than a misleading blank.
repeat.steps/offer|What product or service do you choose to promote?|Understand a current promotion.|Seasonal servicing.|Only the selected promotion step; current and future work stay separate.
repeat.steps/audience|Who is this promotion for?|Define the target group.|Existing customers who use garden equipment.|Groups only; no customer contact list required.
repeat.steps/timing|When do you promote it, and why then?|Find the timing rule.|Before the busy spring period.|No scheduled action or implied campaign authority.
repeat.steps/approvedNext|What happens after approval? What happens if changes are needed?|Understand two different paths.|After approval we prepare the order. Changes go back for checking.|Split the two paths; approval still needs exact scope and evidence.
repeat.steps/nextWorkflow|Does this step lead to another task already listed?|Link tasks without duplicate description.|Choose the order-preparation task if it follows.|A link is not permission to progress.
repeat.steps/products|How do you add several products to one quote?|Understand multi-item handling.|Each product has its own line with quantity and price.|Relevant quote step only; no product facts needed.
repeat.steps/quoteChange|How do you update a changed quote and identify the current version?|Understand version handling.|Save a new version and keep the earlier agreed copy separately.|Describe current practice; no deletion or automatic migration.
repeat.steps/difficulty|Is anything difficult here or often corrected?|Find local friction.|Sizes are sometimes missed when details are copied.
repeat.steps/workMinutes|How many minutes do you actively work on this step?|Measure active step time.|About five minutes per quote, estimated.|One step and basis; no zero default or double counting with whole task.
repeat.steps/waitMinutes|How long do you wait at this step?|Measure waiting.|About one day waiting for approval, estimated.|Accept familiar units, preserve wording and convert only with a clear basis; waiting is not active work.
repeat.steps/estimateBasis|Were these times measured, estimated or not tracked?|Explain time basis.|NONE|Separate bases if working and waiting differ; keep all choices unselected.
repeat.mappings/name|What piece of information is copied?|Name one repeated field.|Product code or quantity.|Only relevant copying investigation; no actual customer values.
repeat.mappings/source|Which tool and field does it come from?|Locate the source.|Quantity column in the quote spreadsheet.|Show the selected copied information above this question.
repeat.mappings/destination|Which tool and field does it go into?|Locate the destination.|Quantity field on the order line in {{business.systems}}.|Use the confirmed tool, not Xebra as a reusable default.
repeat.mappings/method|How do you move or change it?|Explain the transfer.|Copy and paste the code; type the quantity.|Ask format, units and transformations separately only when needed.
repeat.mappings/repeat|When is this copied again?|Scope repeated work.|Once for each product, and again if the quote changes.
repeat.mappings/validation|How do you check the copied information? What mistakes happen?|Separate checks and errors.|Compare each quantity with the quote. Sometimes a line is missed.|Two short prompts; no verification inferred.
repeat.mappings/example|Optional: give a made-up value that shows the format.|Illustrate a format without private data.|Product code ABC123; quantity 10.|Use artificial values only. Do not save the displayed example as an answer.
repeat.mappings/workflowRef|Which listed task contains this copying?|Link mapping to the task.|Choose the task already described.|Real reference only; no code entry required.
repeat.mappings/stepRef|Which step in that task contains this copying?|Link mapping to the step.|Choose the step already described.|Filter to the same parent task; never link by list position alone.
repeat.cases/name|What label should we use for this example job?|Identify a case safely.|Example A.|Use an anonymous label. A real job number may still identify a customer; permitted handling applies.
repeat.cases/type|What kind of job does this example show?|Describe coverage.|NONE|Explain completed, current, difficult, repeat or lost enquiry. Choices are not proof of representative coverage.
repeat.cases/workflow|Which listed task does this example help explain?|Link a case to a workflow.|Choose the relevant task already described.|No duplicate walkthrough needed.
repeat.cases/trace|Where can the relevant records for this example be found?|Locate evidence.|The quote and job record, linked by the example reference.|References only; ask only records needed for the named question.
repeat.cases/difference|What was different from the usual way of doing this task?|Find useful exceptions.|The customer changed the quantity after agreeing the quote.
repeat.cases/knowledge|What did you need to know that was not written down?|Find tacit knowledge.|A supplier needed an earlier order date than the usual one.|Describe the rule without private details.
repeat.cases/evidence|What was actually shown or checked? Which permission covered it?|Separate observation from recollection and authority.|NONE|Checker fields split observed, remembered and assumed. Use actual evidence and decision references, not a sample result.
repeat.cases/followup|What still needs checking for this example?|Record the next gap.|Whether the revised quote was used for the order.
repeat.cases/workflowRef|Which listed task does this example help explain?|Reuse a workflow link.|Choose the relevant task already described.
repeat.cases/stepRef|Which step does this example help explain?|Reuse a step link.|Choose the relevant step in that task.|Keep the parent task fixed; no cross-link by matching title alone.
repeat.cases/materialRefs|Which permitted material copies support this example?|Link exact evidence versions.|Choose the relevant copy already recorded.|No fetch, upload or use permission from selection; show item and version.
linked.contacts/name|Name or role of the helper|Reuse a relevant contact.|Computer support provider.|A role is usually enough; contact details only when necessary and allowed.
linked.contacts/services|What do they help with?|Clarify support scope.|Account access and backups.|This is not permission for the helper to access anything new.
linked.devices/name|What device is this?|Identify the relevant device.|Office laptop.|Make/model only if needed for support; no serial number.
linked.devices/os|What type of software runs the device, if you know?|Explain operating system.|Windows, macOS, Android or iOS. I need help finding the version.|Optional support detail; don't require technical knowledge or imply current support from these names.
linked.devices/use|Is the device shared? Is it used away from the office?|Identify two handling risks.|Shared in the office; not used away.|Two separate choices; no assumed protections.
linked.accounts/name|A short label for this AI account|Identify the account without credentials.|Main business AI account.|No email address, password or access key; use a real chosen label.
linked.accounts/provider|Which AI tool is this account for?|Identify the tool.|NONE|Use the name seen in the account, allow Other and unsure. Product examples are not recommendations.
linked.accounts/plan|What plan name is shown in this account?|Record the actual plan.|I need help checking the plan name.|Recommend text plus unsure rather than a cross-provider catalogue that may become stale. Do not infer features from a plan name.
linked.accounts/owner|Who controls this account? Who looks after its settings?|Separate owner and manager.|The business controls it. Our administrator manages settings.|Two fields; access and action authority remain separate.
linked.accounts/access|Which listed people can use this account?|Record actual access.|Choose confirmed people already listed.|No default users. Verify access separately if required.
linked.accounts/planDetail|What other plan name or detail can you see?|Clarify Other plan.|Use the exact name shown in the account.|Conditional only; leave blank if unknown, no feature conclusion.
linked.accounts/primary|Is this the AI tool the business uses most?|Identify primary use.|NONE|Keep personal use separate. No default Yes, and no forced primary where unknown.
linked.spaces/name|A short name for this AI space|Identify one actual space.|Service information.|Do not put private client names into reusable guidance.
linked.spaces/account|Which listed AI account contains this space?|Link the space correctly.|Choose the account already listed.|No inherited access or sharing permission.
linked.spaces/purpose|What is this space used for?|Understand the purpose.|Keeping public service information together.|Information types only; no contents requested.
linked.spaces/sharing|Who can use this space?|Record reported audience.|NONE|Keep unsure valid; no assumed Only me. Actual access needs its own check.
linked.spaces/people|Which named people can use this space?|Clarify selected shared use.|Choose confirmed people already listed.|Ask only when named sharing is selected; roles/access need current confirmation.
linked.instructions/name|What do you call these saved instructions?|Identify one instruction set.|Customer reply style.|Describe only; private instructions are not requested.
linked.instructions/account|Which listed AI account holds these instructions?|Link guidance to its environment.|Choose the account already listed.
linked.instructions/purpose|What do these instructions help with?|Understand use.|Keeping replies brief and in our usual wording.
linked.instructions/manager|Who can change these shared instructions?|Identify edit access.|The administrator can edit them.|Access is separate from authority to approve a change.
linked.checks/name|Which account or device is this check about?|Scope the check.|Choose the named account or office laptop.|Label/ref only; no private identifiers.
linked.checks/account|Which AI account does this check concern, if any?|Link relevant account.|Choose the account already listed.|Not applicable requires a reason; no forced AI link for a device check.
linked.checks/individual|Does each person use their own sign-in for this account?|Record reported access practice.|NONE|Do not prefill Yes, verified or not applicable. A capable checker confirms actual controls separately.
linked.checks/code|Does this account need a phone code or approval as well as a password?|Explain a second sign-in check.|NONE|Never request a code. Keep unsure; scoped observation required for verification.
linked.checks/updates|Are updates kept current on this device?|Record reported update practice.|NONE|Client may not know. Name a capable checker; no auto-pass.
linked.checks/setting|Which protection or setting was checked?|Scope an actual check.|NONE|Checker-only: actual account/device, expectation, method and observation. No sample checked setting as evidence.
linked.checks/when|Who checked it, and on what date?|Record observation provenance.|NONE|Separate person and actual date. Do not populate today automatically or use an approximate date as verified currency.
linked.checks/help|Who can help confirm this check?|Find support.|Choose the support contact already listed.|No new access or instructions to change settings.
linked.connections/name|What service is connected to AI?|Identify one connection.|Business email connection.|Actual reported connection only; planned connections are separate.
linked.connections/account|Which AI account uses this connection?|Link its environment.|Choose the actual account already listed.
linked.connections/actions|What can this connection read or change?|Understand access scope.|It may read selected files. Whether it can change them needs checking.|Separate read and write scope. Reported capability is not permission or verified access.
linked.connections/permission|Which recorded decision permits this connection's exact use?|Link actual authority.|NONE|Choose only a current matching decision. Leave unresolved; no example permission ID or inherited Yes.
linked.channels/name|How do customers hear about the business?|Identify enquiry origin.|NONE|Explain referral, website or networking as categories. Do not confuse with how an enquiry arrives.
linked.channels/detail|Anything else about this source of enquiries?|Clarify Other or add useful context.|Customers sometimes mention a local event.|Optional; no private identities.
linked.channels/basis|How do you know where those enquiries came from?|Record the evidence basis.|NONE|Customer told you, enquiry record, rough impression and not tracked are different. No default evidence.
linked.activities/name|Which business activity is this?|Identify relevant current work.|NONE|Use plain activity names; add booking, stock, service delivery or recurring work when relevant instead of forcing a sales-only list.
linked.activities/coverage|Is this work done now? Have we described it?|Separate current activity and assessment progress.|NONE|Split into current done/not done/unsure and described/return later. Future interest is a third separate question; no default.
linked.activities/workflows|Which listed tasks describe this activity?|Reuse workflow links.|Choose a task already described.|One task may support several activities; no duplicate questionnaire.
linked.materials/name|What do you call this material?|Identify a necessary material.|Blank quote template.|Name/reference only; no upload.
linked.materials/type|What type of material is it?|Classify a relevant item.|NONE|Explain template, example, image or record in ordinary words; classification grants no handling permission.
linked.materials/useBasis|What do you start with when doing this work?|Distinguish template, reused example and new work.|NONE|A blank template can contain private business details. No automatic safe classification.
linked.materials/willingness|Would you be willing to discuss providing a small example if needed?|Record willingness only.|NONE|No selected Yes. Separate unavailable, decline, discuss first and unknown. Do not supply a copy yet.
linked.materials/requestedForm|Which kind of copy would answer the specific question?|Explain why a copy is requested.|NONE|Clarity Engine proposes blank, completed or both with a reason for each. Blank is not guaranteed free of private data. Choice grants no upload permission.
linked.materials/purpose|What question would this material help answer?|Explain necessity.|The quote template would show which fields must be completed.|Clarity Engine supplies the gap-based reason for confirmation; do not ask the client to justify an unexplained request.
linked.materials/provider|Who could provide the material or confirm its rules?|Find a provider.|Choose the relevant helper already listed.|Provider need not be the rights owner or authorised decision maker.
linked.materials/reference|Where could the material be found?|Locate without collecting.|The Quotes folder in our job system.|No private contents or access link; nothing fetched from this answer.
linked.materials/links|Which listed task or step uses this material?|Reuse material-to-work links.|Choose the task or step already described.|Keep exact copies and permitted uses separate.
linked.materials/priority|How necessary is it for this assessment?|Explain internal evidence priority.|NONE|Clarity Engine records needed now, useful or later with the reason. Remove P1/P2/P3 from client copy; no collection authority.
linked.materials/status|What has actually happened with this material request?|Track handling progress.|NONE|Facilitator records actual requested/received/reviewed state. No preset Received or Reviewed, and no permission inferred.
linked.materials/handling|What restrictions need checking before a copy is shared?|Find handling limits.|NONE|Allow private details removed, permission needed, discuss first and unknown. No restriction identified does not grant permission; masking alone may not prevent identification.
linked.materials/permission|Which decision permits this exact item and handling method?|Link current bounded use authority.|NONE|No prefilled permission reference. Check copy/version, purpose, method/account, readers, storage/retention and conditions.
linked.materials/note|Why is it unavailable, or what alternative could help?|Record a gap or alternative.|A completed example is unavailable. We could describe the steps instead.|Permission evidence belongs in the decision record, not a vague free-text note.
linked.materials/statusBy|Who recorded this request status?|Attribute tracking.|NONE|Facilitator/system entry after the actual event; no example person or implied reviewer.
linked.materials/statusDate|When was this status recorded?|Date tracking.|NONE|Actual date only; no automatic request/receipt/review claim.
linked.materials/statusReason|Why did this material's status change?|Record a change reason.|The example is no longer needed because the walkthrough answered the question.|Retain permitted history; no automatic deletion.
linked.versions/name|How should we identify this exact copy?|Distinguish evidence versions.|Quote template, version dated 1 October.|Use the actual version/date supplied; sample must never populate the record.
linked.versions/material|Which listed material is this a copy of?|Link a copy to its material.|Choose the material already listed.
linked.versions/kind|Is this a blank template or a completed example?|Classify the exact copy.|NONE|Neither category proves safe handling or adequate evidence.
linked.versions/location|Where has this copy been agreed to be kept?|Record the allowed destination.|NONE|Use the actual storage decision. A proposed location stays proposed until agreed.
linked.versions/received|When was this copy actually received?|Record receipt.|NONE|Facilitator entry only after receipt; no example date or automatic today.
linked.versions/reviewer|Who checked this exact copy?|Identify the actual reviewer.|NONE|Leave blank until a permitted check happens; no example identity.
linked.versions/reviewDate|When was this copy checked?|Date the actual review.|NONE|Actual event only; receipt and review dates differ.
linked.versions/observations|What did you actually observe in this copy?|Record evidence.|NONE|Reviewer-only blank field; no successful example. Keep description, inference and limits separate.
linked.versions/limits|What was not checked or could not be seen?|Record review limits.|Only the template fields were reviewed; no completed job was checked.|Reviewer confirms actual limits; no claim of whole-business coverage.
linked.versions/permission|Which decision permitted this copy and review?|Link actual scope at review.|NONE|Exact copy/version, purpose, method, readers and handling; no invented decision reference.
linked.versions/reviewAuthority|What permission applied when this copy was reviewed?|Preserve the historical decision snapshot.|NONE|Internal record linked to the actual review. Later narrowing or withdrawal holds future use; it does not rewrite history or authorise retention.
linked.permissions/name|Reference for this permission decision|Identify a decision internally.|NONE|Clarity Engine assigns the reference. Do not ask a beginner to invent an approval code.
linked.permissions/person|Who is making this decision, and what may they authorise?|Identify the actual authority.|NONE|Check evidence and limits; a job title or willingness is not enough.
linked.permissions/date|When was this decision actually made?|Date authority.|NONE|No prefilled date or elapsed-time approval.
linked.permissions/scope|Which exact items and purpose does this decision cover?|Bound authority.|NONE|Display the specific proposal for review; no sample approved scope. Link copies and versions.
linked.permissions/people|Who may participate, read the information or receive the result?|Bound audiences.|NONE|Name exact permitted roles/people and derivative audience; no default readers. Staff restrictions apply before preparation.
linked.permissions/method|How may the information be collected, used and kept?|Bound handling.|NONE|Explain actual method, service/account, storage, retention and destinations separately. No generic agreed setup shortcut.
linked.permissions/actions|What exact actions are permitted? What is excluded?|Bound consequential activity.|NONE|Separate read/use from sending, spending, commitments, record changes and deletion. Review or interest cannot fill this decision.
linked.permissions/status|What is the decision on the exact proposal shown?|Record explicit authority.|NONE|All choices unselected. Retain literal historical choices and pending/discuss/no/withdrawn/narrowed/disputed states. No example Yes.
linked.permissions/conditions|What conditions or limits apply to this decision?|Record restrictions.|NONE|Discuss concrete conditions with the actual decision maker. Never preload an approved limit or infer unrestricted permission from blank.
linked.followups/name|What question needs answering or action needs review?|Identify a useful next check.|Ask support whether the quote template can reuse item details.|One clear action; no implied implementation or contact authority.
linked.followups/workflow|Which task does this follow-up concern?|Link the gap.|Choose the relevant task already described.
linked.followups/step|Which step does this follow-up concern?|Link the local gap.|Choose the relevant step in that task.|Keep task identity fixed.
linked.followups/material|Which material does this follow-up concern, if any?|Link the evidence gap.|Choose the relevant material already listed.
linked.followups/owner|Who will check this question?|Find responsibility.|The software support provider, if agreed.|Confirm ability, willingness and authority; no commitment on their behalf.
linked.followups/date|Has a date been agreed for this check? If so, when?|Separate preference from an actual agreement.|NONE|No automatic date, deadline or booking. Blank means no recorded agreement.
linked.followups/state|What is the current progress on this check?|Track an actual event.|NONE|Facilitator updates open/waiting/done/not needed with evidence or reason. Done does not approve a dependent action.
linked.followups/note|What was the result, or why is the check no longer needed?|Preserve the reason and limits.|Support has been asked; the answer is still pending.|Actual result only; no inferred successful test.
linked.backups/name|What information does this backup record cover?|Name scoped coverage.|Job files backup.|A coverage label is not proof of all records.
linked.backups/software|Which listed tool or record is covered?|Link the backup scope.|Choose the tool already listed.
linked.backups/coverage|What is backed up? Where is the copy kept, and how often is it made?|Unbundle coverage/location/frequency.|Job files; provider-managed backup; nightly. Email needs checking.|Three separate answers. A provider or synced folder does not establish full recovery.
linked.backups/tested|Has restoration from this backup actually been checked?|Record reported recovery checking.|NONE|Require the later observation record before relying on it. No prefilled Yes, success or entire-system coverage.
'''

TRAINING = r'''
skill1|How much help would you need to choose a useful task for AI?|Find support needs for task choice.|NONE|Explain the activity: deciding whether AI, an existing tool or a person would help. No sample confidence answer.
skill2|How much help would you need to write a clear request to AI?|Find support needs for instructions.|NONE|Explain: say what you need and who it is for. Leave the support choice empty.
skill3|How much help would you need to choose information AI needs?|Find support needs for context.|NONE|Explain: give only the necessary, permitted background. Do not demonstrate with private material.
skill4|How much help would you need to ask for a particular layout?|Find support needs for output format.|NONE|Explain using an email, short list or table. This is an activity example, not a proficiency answer.
skill5|How much help would you need to improve an AI reply that misses the point?|Find support needs for revision.|NONE|Explain: say what to change and what to keep. No suggested confidence rating.
skill6|How much help would you need to check an AI reply against the original facts?|Find support needs for checking.|NONE|Explain: compare prices or dates with the proper business record. Self-report does not prove ability.
skill7|How much help would you need to decide what information must stay private?|Find support needs for privacy.|NONE|Explain with information types only. This is not permission or a security qualification.
skill8|How much help would you need to use files or artwork safely for the selected task?|Find relevant file support needs.|NONE|Ask only if files or artwork matter to this task; permission is separate.
skill9|How much help would you need to save useful instructions for next time?|Find support needs for reuse.|NONE|Explain using reusable wording guidance. A saved instruction is not an authoritative business record.
skill10|How much help would you need when a long AI chat becomes confusing?|Find support needs for managing context.|NONE|Explain: recognise missing detail and prepare a clear restart. Avoid requiring knowledge of context windows or tokens.
skill11|How much help would you need to understand a usage warning or cost?|Find support needs for limits.|NONE|Explain time, message limits and charges separately. Do not imply one plan's limits or prices.
skill12|How much help would you need to keep checked records and approval steps in place?|Find support needs for human control.|NONE|Explain: save the checked result in the business record and keep required human decisions. Self-rating is not operational acceptance.
'''

EXTENSIONS = r'''
booking/statusRecord|Where do you check the current booking?|Find the authoritative booking record.|The booking diary in our job system.
booking/bookingRules|What must be agreed before a booking is confirmed?|Understand booking rules.|The date, work needed and who will attend.|Reported practice; no booking made.
booking/changeRules|What happens when a booking changes?|Understand changes.|We update the diary and confirm the new time with the customer.
booking/cancellationRules|What happens when a booking is cancelled?|Understand cancellation handling.|We mark it cancelled and review any agreed charge.|No cancellation or financial conclusion authorised.
booking/noShowRules|What happens if someone does not arrive?|Understand missed appointments.|We try to contact them and record the outcome.
booking/exceptionPath|What changes for an unusual or urgent booking?|Find the exception route.|The owner checks availability before an urgent booking is promised.
booking/checkOwner|Who checks a booking or resolves uncertainty?|Identify the responsible role.|The office administrator.|Reuse contact; actual authority remains separate.
stock/statusRecord|Where do you check current stock or supplier availability?|Find the authoritative stock source.|Our stock system, with supplier availability checked separately.
stock/sourceVersion|How do you know that stock or supplier information is current?|Identify currency.|The supplier list has a date. Availability still needs confirming.|A date alone is not complete stock evidence.
stock/stockChecker|Who checks stock and supplier details?|Find the checker.|The purchasing person.
stock/shortage|What happens if the item is unavailable?|Understand shortages.|We check another supplier and ask before changing the order.
stock/substitution|Who agrees a replacement item, and how is it recorded?|Understand substitution authority.|The customer agrees the alternative and we record it against the order.|Described practice is not permission for a specific substitution.
stock/returnPath|What happens if stock or a supplied item must be returned?|Understand return handling.|We record the issue and follow the supplier's return process.
stock/reconciliation|How do you check the stock record against what is actually there?|Explain reconciliation in plain words.|Count the items and compare them with the stock list.|A described method does not prove it was done or that records are complete.
job/handover|Who takes over at the next stage, and what do they need?|Understand handover.|The workshop receives the checked job sheet and required parts.
job/changeApprover|Who may agree a change to this job?|Identify change authority.|NONE|Name the person and exact limits; do not preload an approval or assume the owner controls customer decisions.
job/acceptanceCheck|How is the finished work checked and accepted?|Understand completion evidence.|The supervisor checks the job sheet, then the customer confirms collection.|Separate fact checking from acceptance; actual evidence required before a completed claim.
job/locationVariation|Does this work change at different locations?|Find site variation.|Work at a customer's site needs a separate access arrangement.|Only relevant location types or broad areas; no private address by default.
job/jobVariation|What changes for different kinds of jobs?|Find task variation.|Urgent repairs need an availability check first.
job/statusRecord|Where do you check the current job status?|Find the authoritative status record.|The job record in our system.|Complete-status claims need identity, time and coverage checks.
recurring/dueTrigger|What makes this repeated work due?|Identify the trigger.|A service is due after the agreed interval.|Do not invent an interval.
recurring/nextActionRecord|Where is the next action and due date recorded?|Find the next-action record.|In the service diary.
recurring/owner|Who is responsible for this repeated work?|Identify the owner.|The service administrator.
recurring/pausePath|What happens if the work is put on hold?|Understand pauses.|We mark it on hold and record why and when to review it.
recurring/missedPath|What happens if the work is missed or overdue?|Understand missed work.|The administrator checks the reason and agrees the next step.
recurring/cancellationPath|What happens if the repeated work is cancelled?|Understand closure.|We record the cancellation and check any remaining obligations.|No cancellation or customer action authorised.
customer/origin|How did the customer hear about the business, if known?|Separate origin from delivery channel.|Another customer recommended us.
customer/arrival|How does the enquiry reach you?|Understand the arrival route.|By phone, then we record it in the job system.
customer/customerHistory|Where do you keep the customer's history and preferences?|Find current customer context.|In the customer record in our job system.|References only, no private contents.
customer/nextAction|Where do you record the next customer action and when it is due?|Find follow-up tracking.|In the job record with a follow-up date.
customer/quoteOrderClosure|How do you record that a quote or order is finished, cancelled or no longer active?|Understand closure states.|We mark the quote as declined or accepted and link any resulting order.|Different states remain separate; no complete-ledger conclusion.
customer/noReplyPath|What happens if the customer does not reply?|Understand the stopping rule.|We review the unanswered quote after our normal follow-up.|No invented deadline or authority to contact.
promotion/currentOffer|What do you promote now?|Identify current promotional work.|Seasonal servicing.|Separate current work and future interest.
promotion/audience|Who is that promotion for?|Identify the intended group.|Local households with garden equipment.|Groups only; no contact list requested.
promotion/timing|When do you promote it, and why then?|Find timing.|Before the busy spring period.|No campaign scheduled.
promotion/materials|Which materials do you use for this promotion?|Identify references.|A public service page and an email template.|No automatic collection; exact use needs permission.
promotion/reviewer|Who checks and approves the promotion before it is used?|Find reviewers and approval roles.|The owner checks the details before agreeing the wording.|Split checking and authority; no publication permission.
promotion/resultBasis|How do you tell whether the promotion helps?|Find a scoped measure.|We note enquiries where customers mention the promotion.|Impression differs from measured effect; no causal or financial claim without evidence.
promotion/relevantVariation|What changes for another promotion or customer group?|Understand relevant variation.|Existing customers need different information from new customers.
'''

SHARED = r'''
N-identity|Confirm the business, review and person answering.|Keep answers attached to the right assessment and respondent.|NONE|Reuse confirmed business name and own identity. Clarity Engine maintains IDs, versions and fingerprints in background; never ask the client to supply hashes or source versions.
N-purpose|What should this review cover, and how would you like to take part?|Agree purpose and proposed handling before details.|NONE|Use a plain summary with scope, participants and method. Authority reference is background. No prefilled agreement or assumed facilitator.
N-authority|Do you agree to this exact use of the named information?|Obtain bounded authority after a concrete proposal.|NONE|Show each purpose, item/copy/version, method/account, readers, storage, retention, action and exclusion plainly. Separate choices, maker, authority and actual date. References and prior-decision links are internal; no sample Yes.
N-attribution|Who may read your answers? May anything identify you in a summary?|Protect each contributor's choices.|NONE|Agree business scope and individual collection first. Explain names, quotes, roles, sites and combinations can identify someone. No default owner readership, anonymity promise or inferred consent.
N-states|Would you like to answer, leave this for later or decline?|Keep different missing-answer meanings distinct.|NONE|Offer I don't know yet for genuine gaps. Keep explicit No, blank, declined, deferred and conflict separate. Applicability, actual control results and permission are separate internal records.
N-current-use|Is this earlier answer still accurate for this task and intended use?|Confirm relevant reuse without repeating the question.|NONE|Show the permitted prior answer only to allowed readers. Clarity Engine checks meaning, person, record, version, date, retention and purpose/method/audience/action scope. Reconfirmation is not renewed permission; changed use needs a matching decision.
N-experience|Have you personally tried AI? What help would you like?|Understand the person's experience.|I tried drafting an email and would like help checking it.|Separate the neutral experience choice from open support detail. No assumption about other business users.
N-business-use|Does anyone use AI for this business, including outside helpers?|Find actual business use.|NONE|Separate you, other workers, helpers and unknown scope. Ask proposed future use separately; business-wide No requires a business-wide basis.
N-roles|Who does, checks or decides each relevant part of the work?|Find the right people for the task.|The administrator prepares quotes. The owner checks prices.|Different roles for outcome, information, systems, facts, actions and operation. Authority/ability and substitutes checked separately; no universal owner authority.
N-activity|Is this work done now? Would you like to explore it later?|Separate current work and future interest.|NONE|Separate choices and progress. Not done now can coexist with future interest. Clarity Engine links activity and workflow IDs and records contradictions without forcing a branch.
N-workflow-choice|Which listed task would you like to describe first, and why?|Choose one task.|Quote preparation, because details are entered twice.|Keep choice, reason and desired result separate. No choice is valid; IDs and no-choice tracking are background.
N-step-identity|What happens at this step, and where does it fit in the task?|Keep the sequence understandable.|Check the quote after preparing it and before sending it.|Ask for actions only. Stable task/step IDs, history, order and archive links are internal and survive renaming or reordering.
N-work-variation|What changes for another person, location, time or kind of job?|Scope the evidence.|Urgent jobs need an extra availability check.|Ask only relevant differences. Clarity Engine records coverage, inaccessible cases and limits; no burden to prove every case.
N-status-proof|Where is the current status recorded, and who can confirm it?|Identify the source for a status claim.|The job system shows current jobs. The administrator can explain the list.|Clarity Engine/checker records identities, time window, access scope, comparison, date and limits. Description alone cannot prove completeness.
N-material-request|What small example could answer this specific question, if needed?|Explain evidence necessity.|A blank quote template could show its required fields.|Clarity Engine gives the gap and reason for each copy first. Availability, willingness, provider, request state and alternative separate. No collection before exact handling agreement.
N-copy-review|Which exact copy was reviewed, and what did it show?|Record actual evidence after permitted review.|NONE|Reviewer records item/version/kind, location/receipt, permission at review, date/method/observation/limits and claim links. Client does not complete technical review metadata; no sample observation or success.
N-control|What protection needs checking for the named account or method?|Check a required protection before dependent use.|NONE|Client identifies known practice and helper. Capable checker fixes expectation, gets observation authority, records actual method/date/scope/result/limits. No prefilled verified result; unsure and failed differ.
N-trigger|Which of these proposed uses needs an extra check?|Apply all relevant risks without a score.|NONE|Clarity Engine explains relevant restricted information, shared access, changes/actions, financial/status claims, recovery or changed content. Client confirms known facts; adviser records all applicable triggers and held uses.
N-value-basis|How often does the task happen, and what time or cost does it take?|Compare like with like.|About 10 a week and 20 minutes working each, estimated. Waiting and costs are not measured.|Split value/unit/period/basis, working/waiting, corrections/checking/admin/upkeep, recurring costs, currency/GST. No 0 default, double counting or net-saving claim without compatible calculation and review.
N-option|Would a simpler process, a tool you already have or AI help with the same problem?|Compare understandable alternatives.|A shared checklist might help before we investigate anything else.|Clarity Engine explains plausible options, costs, limits and unknowns first. Defer, stop and no change valid; no technology knowledge required.
N-effort|What time and cost limits could you agree for investigation, checking and upkeep?|Agree proportionate limits before progression.|Time to investigate: about one hour a week, to discuss. Cost not decided.|Separate proposed capacity from agreed limits. Record measurement owner/period and stop point. No suggested financial consent, dates or commitment.
N-route|Which option do you choose to investigate, and what should it include or leave out?|Record a route choice with scope.|NONE|Show supported options, reason, evidence, effort, measures and human decisions. Route choice and progression decision separate from exact action. No preselected AI.
N-exact-action|Do you authorise the exact action described here, subject to these checks and limits?|Obtain specific change or consequential-action authority.|NONE|Display exact reads/writes/payload/system/account, minimum access, prerequisites, preservation/recovery and exclusions. Pending until actual authorised decision. Review acceptance cannot supply it; later-stage only.
N-continuity|How would work continue if the tool or main helper was unavailable?|Find practical fallback and help.|Use the original template and call our support provider.|Separate originals, retention/disposal, recovery/access-removal owner and stop/incident contacts. Basic route needed now; actual restore/revocation proof before reliance. No credentials or deletion implied.
N-change-impact|What has changed, and which work or information might it affect?|Identify changes safely.|The person managing the account has changed.|Clarity Engine links affected sources/permissions/claims/copies/activities and holds dependent use. Unbounded impact holds route; history retention and explicit re-entry decision remain separate.
N-ai-requirements|If AI is the chosen route, what must it do and what must it leave to people?|Describe future requirements in ordinary words.|Prepare a first version from permitted facts; a person checks and sends it.|Clarity Engine records exact product/surface/account expectations, actual observations, source boundaries, instruction requirements and tests. Proposed design is not operational setup; no AI pack for a non-AI route.
N-actual-test|What happened when the authorised test was run?|Record actual results only after an event.|NONE|Checker-only actual scope/input/source/asset versions, date/method/observation/result/limits/retest and review. Expected result stays separate; no preset success.
N-learning-proof|What would make this task easier to learn and use safely?|Find reader and support needs.|Short written steps and someone I can ask for help.|Ask language, access and learning preferences without health detail. Later participant demonstration and operational/handover decision separate from preference or editorial reading.
N-section-state|What can this part of the report safely say, and what must wait?|Keep output claims within evidence.|NONE|Clarity Engine records exact permitted inputs, purpose/method/readers/version, evidence/decision links, supported/partial/held, safe reason and next check. No burden on client to classify technical section states.
N-review-decision|Is this specific summary accurate? What needs changing?|Separate fact correction from permission.|The booking steps are right, but the support contact needs changing.|Show the exact snapshot/version first. Reviewer/date/authority and decision type recorded separately. Changed content needs a new acknowledgement; no action authority inherited.
N-save-return|Who may receive this copy, where may it be kept and how may it be returned?|Agree delivery for a particular version.|NONE|Reuse exact readers/storage/retention agreement if still current. Clarity Engine manages identity, versions/history and save/reopen proof. No consent from successful saving or permission from a receipt.
N-gap|What still needs checking, and who can help?|Keep one next action useful.|Ask the software provider whether quote fields can be reused.|Clarity Engine summarises the gap, affected claim/use, safe wording, owner and alternative. Dates only if agreed. Do not reveal restricted contributors through the gap.
'''
