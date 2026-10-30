from pathlib import Path
import re,json
master=Path('02_Discovery/Client-facing/Owner_Discovery/START_HERE.html').read_text()
client=Path('/Users/admin/Developer/__BOOST/Discovery_Preparation_2026-10-09')
# Recipient branding only. No client facts or source documents enter master data.
copy=master.replace('<title>Clarity Engine | Owner discovery</title>','<title>Clarity Engine | Boost Promotional Products owner discovery</title>',1).replace('<h1>Your business and AI</h1>','<h1>Boost Promotional Products</h1><p class="small">Prepared for BOOST by Clarity Engine. Owner discovery.</p>',1)
(client/'Forms/Owner_Discovery.html').write_text(copy)
r=json.loads((client/'ASSET_REGISTER.json').read_text());r['owner_form']={'id':'BOOST-OWNER-001','version':'0.3','status':'Review','location':str(client/'Forms/Owner_Discovery.html'),'master':'02_Discovery/Client-facing/Owner_Discovery/START_HERE.html','authority':'Brad local owner-form revision request, 10 October 2026; D75 / CE-S068','approval_evidence':None,'answers':'Existing master and client copies were blank; saved originals preserved. Older draft imports archive original wording and permissions.','handling':'Draft terms only; no real client collection or recording authorised.'};r['next_task']='Brad reviews the owner form and confirms handling decisions before any real discovery use.';r['client_form_changes']='CE-S068: owner copy v0.3 uses the reusable master controls and draft terms, with BOOST recipient heading only. Staff/full copies unchanged. Other preparation documents retain their earlier form-version references; use OWNER_FORM_REVIEW.md for current owner-form guidance.';(client/'ASSET_REGISTER.json').write_text(json.dumps(r,indent=2,ensure_ascii=False)+'\n')
print('Saved BOOST owner copy and register')
