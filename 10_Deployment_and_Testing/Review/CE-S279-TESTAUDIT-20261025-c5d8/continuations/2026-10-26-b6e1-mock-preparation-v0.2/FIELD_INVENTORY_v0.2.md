# Clarity Engine | Every question and applicability

Source: current model.py and full-questions.json. 201 definitions. Candidate answers have passed schema validation only. No runtime or form completeness claim.

| Question | Current wording | Applicability | Answer file |
| --- | --- | --- | --- |
| consent.terms | Accept the privacy and security terms | active main form | FORM_RESPONSE_CANDIDATE_v0.2.json |
| consent.terms_version | Accepted handling version | active main form | FORM_RESPONSE_CANDIDATE_v0.2.json |
| consent.notes | Notes and saved answers | active main form | FORM_RESPONSE_CANDIDATE_v0.2.json |
| consent.recording | Recording | active main form | FORM_RESPONSE_CANDIDATE_v0.2.json |
| consent.ai | AI processing | active main form | FORM_RESPONSE_CANDIDATE_v0.2.json |
| consent.sharing | Sharing | active main form | FORM_RESPONSE_CANDIDATE_v0.2.json |
| consent.restrictions | Are there any limits on these uses? | active main form | FORM_RESPONSE_CANDIDATE_v0.2.json |
| business.name | What is the business called? | active main form | FORM_RESPONSE_CANDIDATE_v0.2.json |
| business.work | What does the business do? | active main form | FORM_RESPONSE_CANDIDATE_v0.2.json |
| business.areas | Which parts of the business should we understand? | active main form | FORM_RESPONSE_CANDIDATE_v0.2.json |
| business.other_area | Which other part? | conditionally inactive | Trigger choice not selected. |
| business.arrangements | How is work arranged? | active main form | FORM_RESPONSE_CANDIDATE_v0.2.json |
| business.locations | Where does the work happen? | active main form | FORM_RESPONSE_CANDIDATE_v0.2.json |
| business.location_other | Where else? | conditionally inactive | Trigger choice not selected. |
| business.location_relevant | Earlier location choice | excluded legacy | Hidden old location question; preserve history, not a new answer. |
| business.base | Where is the business based? | active main form | FORM_RESPONSE_CANDIDATE_v0.2.json |
| business.service_areas | Which towns, regions or countries do you serve? | active main form | FORM_RESPONSE_CANDIDATE_v0.2.json |
| ai.personal | Have you used AI before? | active main form | FORM_RESPONSE_CANDIDATE_v0.2.json |
| ai.tried | What have you tried? | active main form | FORM_RESPONSE_CANDIDATE_v0.2.json |
| ai.business | Does anyone use AI for this business? | active main form | FORM_RESPONSE_CANDIDATE_v0.2.json |
| ai.business.detail | What do staff or outside helpers use it for? | active main form | FORM_RESPONSE_CANDIDATE_v0.2.json |
| ai.help | What would you like help understanding? | active main form | FORM_RESPONSE_CANDIDATE_v0.2.json |
| people.roles | Who does the work? | active main form | FORM_RESPONSE_CANDIDATE_v0.2.json |
| people.outside | Who helps from outside the business? | active main form | FORM_RESPONSE_CANDIDATE_v0.2.json |
| tools.overview | Which accounts and tools do you already use? | active main form | FORM_RESPONSE_CANDIDATE_v0.2.json |
| protection.information | What information needs protecting? | active main form | FORM_RESPONSE_CANDIDATE_v0.2.json |
| protection.backup_help | Who checks your backups or can help confirm how files would be recovered? | active main form | FORM_RESPONSE_CANDIDATE_v0.2.json |
| protection.signin_help | Who can help with signing in? | active main form | FORM_RESPONSE_CANDIDATE_v0.2.json |
| protection.setup | What setup checks are still needed? | active main form | FORM_RESPONSE_CANDIDATE_v0.2.json |
| work.ordinary | Follow one ordinary piece of work. What happens? | active main form | FORM_RESPONSE_CANDIDATE_v0.2.json |
| work.sales | How do you record and follow up a new enquiry? | active main form | FORM_RESPONSE_CANDIDATE_v0.2.json |
| work.sales_gaps | Where do enquiries or follow-ups get missed, delayed or repeated? | active main form | FORM_RESPONSE_CANDIDATE_v0.2.json |
| work.marketing | What do you do now to promote the business? | active main form | FORM_RESPONSE_CANDIDATE_v0.2.json |
| work.marketing_checks | How is that work planned, checked and approved? | active main form | FORM_RESPONSE_CANDIDATE_v0.2.json |
| work.marketing_results | How do you tell whether it helped? | active main form | FORM_RESPONSE_CANDIDATE_v0.2.json |
| work.people | Which work involving people should we understand? | active main form | FORM_RESPONSE_CANDIDATE_v0.2.json |
| work.people_privacy | Which parts need to stay private, and who may use them? | active main form | FORM_RESPONSE_CANDIDATE_v0.2.json |
| exceptions.case | What changes when the usual steps do not work? | active main form | FORM_RESPONSE_CANDIDATE_v0.2.json |
| frustrations.work | What work feels slow, repeated or frustrating? | active main form | FORM_RESPONSE_CANDIDATE_v0.2.json |
| frustrations.frequency | How often does it happen, and how long does it take? | active main form | FORM_RESPONSE_CANDIDATE_v0.2.json |
| summary.review | Does this show how the work happens? What is missing or wrong? | active main form | FORM_RESPONSE_CANDIDATE_v0.2.json |
| summary.limits | What was not checked or could not be seen? | active main form | FORM_RESPONSE_CANDIDATE_v0.2.json |
| summary.next | What is the next step, and who will follow it up? | active main form | FORM_RESPONSE_CANDIDATE_v0.2.json |
| staff.role | What is your role? | separate optional staff form | STAFF_RESPONSE_CANDIDATE.json |
| staff.work | What work do you usually do? | separate optional staff form | STAFF_RESPONSE_CANDIDATE.json |
| staff.tools | Which tools or AI do you use for this work? | separate optional staff form | STAFF_RESPONSE_CANDIDATE.json |
| staff.frustrations | What feels slow, repeated or frustrating? | separate optional staff form | STAFF_RESPONSE_CANDIDATE.json |
| staff.checks | How do you check the result? | separate optional staff form | STAFF_RESPONSE_CANDIDATE.json |
| staff.handovers | Who do you pass work to, what do they receive and what do they do next? | separate optional staff form | STAFF_RESPONSE_CANDIDATE.json |
| staff.support | What support or training would help? | separate optional staff form | STAFF_RESPONSE_CANDIDATE.json |
| CE-Q01-01 | What does your business do? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q01-02 | Who are your customers? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q01-03 | Do the work arrangement and location answers need more detail? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q01-04 | How many people work in the business? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q01-05 | What does each person do? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q01-06 | Have you used AI before? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q01-07 | Which AI tools have you tried? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q01-08 | What did you use AI for? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q01-09 | What worked well? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q01-10 | What was difficult? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q01-11 | What would you like us to explain about AI? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q02-01 | Who might use AI in the business? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q02-02 | Who keeps your business information up to date? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q02-03 | Who looks after sign-ins for your business tools? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q02-04 | Who checks work before it is used? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q02-05 | Who can agree to this discovery conversation on behalf of the business? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q02-06 | Who can approve changes to your business tools? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q02-07 | Who could help if you could not sign in? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q02-08 | Who would you contact if private business information was shared by mistake? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q02-09 | Who else could help if your sign-in contact was unavailable? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q02-10 | Who else could help if your private-information contact was unavailable? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q03-01 | Which tools do you use? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q03-02 | What do you use this tool for? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q03-03 | Is this a personal account or a business account? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q03-04 | Who manages this tool? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q03-05 | Who uses this tool? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q03-06 | Which plan or subscription do you have? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q04-01 | What information needs to stay private? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q04-02 | Who is allowed to see it? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q04-03 | Where is it allowed to be stored? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q04-04 | What information do you already know must stay out of AI? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q04-05 | What business information has already been put into AI? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q04-06 | Are you concerned about anything already shared? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-SETUP-01 | Does each person have their own sign-in? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-SETUP-02 | Is a second sign-in check in place, such as a phone code? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-SETUP-03 | Can you control who gets into the device? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-SETUP-04 | Is the device kept updated? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-SETUP-05 | Is account recovery help available? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-SETUP-06 | Do you know who may read the records? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-SETUP-07 | Do you know where copies may be shared? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-SETUP-08 | Do you know how long records may be kept? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-SETUP-09 | Do you know where additional copies are kept? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-SETUP-10 | Have you checked what the AI tool does with information you put into it? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-SETUP-11 | Have you checked what the AI tool may remember for later chats? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-SETUP-12 | Have you checked whether the provider may use your information to improve its AI? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-SETUP-13 | Are the original business records still available? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-SETUP-14 | Could the work continue without AI? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q05-01 | What products or services do you offer? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q05-02 | Who is this product or service for? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q05-03 | What do customers value about it? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q05-04 | What do you promise customers? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q05-05 | What is excluded? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q05-06 | What work do you refer elsewhere? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q05-07 | What would a customer need proof of? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q05-08 | How does a job move from enquiry to completion? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q05-09 | Where do misunderstandings happen? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q05-10 | Who checks the information you give customers? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q05-11 | Where do they check that information? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q06-01 | Who reads your writing? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q06-02 | How should it sound? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q06-03 | What wording should we avoid? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q06-04 | Which existing piece of writing shows this well? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q06-05 | Who approves the wording? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q07-01 | What do you use to create proposals or quotes? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q07-02 | Where do you send proposals or quotes from? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q07-03 | What do you use to create invoices? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q07-04 | Where do you send invoices from? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q07-05 | Do you have an invoice template? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q08-01 | Which documents do you use? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q08-02 | What is this document called? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q08-03 | What is it used for? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q08-04 | Who reads it? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q08-05 | What do you start with? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q08-06 | Who made or supplied the starting document? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q08-07 | Which tool creates it? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q08-08 | Which tool sends it? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q08-09 | Who fills it in? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q08-10 | Who checks it? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q08-11 | Who approves it? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q08-12 | Who sends it? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q08-13 | Where does the information used in it come from? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q08-14 | Which fields must be completed? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q08-15 | Where is the current version kept? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q08-16 | Who updates it? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q08-17 | Are there any old or conflicting versions? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q08-18 | Which copies could be provided for this review? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q09-01 | Where do people check the current business facts? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q09-02 | What information is missing or out of date? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q09-03 | How do people find the current copy? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q09-04 | What business material is already saved in AI? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q09-05 | Who keeps that material up to date? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q09-06 | What information needs to be kept separate? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q10-01 | What work feels slow, repeated or frustrating? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q10-02 | Which problem would you like to look at first? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q10-03 | Who is responsible for getting this work done? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q10-04 | How is it done now? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q10-05 | What starts this step? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q10-06 | What information is needed for this step? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q10-07 | Who does this step? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q10-08 | Which tool is used for this step? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q10-09 | What does this step produce? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q10-10 | Who receives that result? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q10-11 | Where is the result kept? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q10-12 | How is the result checked? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q10-13 | What happens when information is missing? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q10-14 | What happens in an unusual case? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q10-15 | What situations are missing from the examples we have discussed? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q11-01 | What would a useful improvement look like? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q11-02 | What works well in the current method? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q11-03 | What could be made simpler in the process? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q11-04 | Could a tool you already have help? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q11-05 | Could AI help prepare a first draft? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q11-06 | What are the limits of each option? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q11-07 | Who could check a draft against the original facts? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q11-08 | Which decisions must stay with people? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q11-09 | How would you do the work if AI was unavailable? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q11-10 | How often does this task happen? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q11-11 | How much time does it take now? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q11-12 | How much time could you allow to investigate this change? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q11-13 | How much time could you allow for checking the work? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q11-14 | How much time could you allow for ongoing upkeep? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q11-15 | What cost would be acceptable? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q11-16 | How would you measure whether the change helps? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q11-17 | Who would record that measure? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q11-18 | When would you stop and reconsider? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q12-01 | Would help with your business description be useful? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q12-02 | Would help writing in your business voice be useful? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q12-03 | Would step-by-step guides for using AI be useful? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q12-04 | Would a morning report be useful? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q12-05 | Would help with email be useful? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q12-06 | Would help with your calendar be useful? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q12-07 | Would personalised document templates be useful? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q12-08 | Would help with accounting information be useful? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q12-09 | Would help with another business tool be useful? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q12-10 | Would a way to prepare notes for review be useful? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q13-01 | What has this person tried with AI? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q13-02 | What would they like help with for this task? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q13-03 | How would they prefer to learn? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q13-04 | What support would make them comfortable getting started? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q14-01 | What needs correcting in the proposed plan? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q14-02 | What would you want in the initial setup? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q14-03 | What would you leave for later? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q14-04 | What should be left out? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q14-05 | Who would keep the business information up to date? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q14-06 | Who would keep the instructions up to date? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q14-07 | Who would provide ongoing help? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q14-08 | Who would cover if that person was unavailable? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q14-09 | When should the plan be reviewed? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q15-01 | Which next step would you prefer? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q15-02 | Why does that step suit you? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
| CE-Q15-03 | Who can approve that next step? | optional retained follow-up, answered for broad coverage | FORM_RESPONSE_CANDIDATE_v0.2.json |
