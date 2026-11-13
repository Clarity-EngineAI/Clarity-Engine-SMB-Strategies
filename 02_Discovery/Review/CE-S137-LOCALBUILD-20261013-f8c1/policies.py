"""Clarity Engine discovery policies, versioned with the agreed handling details."""
import hashlib, json
VERSION = 'CE-DISCOVERY-POLICIES-139-v1.1'
PRIVACY = [
 ('Why we ask', 'Clarity Engine uses this assessment to understand your business, how work gets done and where help may be useful. Your answers support a written record, findings and workflow diagrams for you to check. Any further work needs a separate agreement.'),
 ('What to include', 'Describe the business and its work in general terms. Use roles instead of names where possible. Leave out passwords, sign-in codes, customer records, private staff matters and financial account details. We will agree a suitable way to handle any sensitive information needed later.'),
 ('Who may use it', 'Clarity Engine uses the information for the purpose agreed below. Staff and outside helpers receive only the parts you separately agree to share. Recording a conversation or sending information to an AI service needs separate permission; this form does neither.'),
 ('How long we keep it', 'For client setup work, Clarity Engine keeps working files during setup and for 30 calendar days after both completion and your sign-off. A different period must be agreed in writing, or limited to specific records that must be kept by law. Cancelled or unfinished work is reviewed after 30 days without activity and a return or deletion date is agreed. The handling details on this page state the period for this record. Deletion is a managed process, not an automatic feature of this form.'),
 ('Your choices and questions', 'You can pause, leave optional questions unanswered, ask to see or correct personal information, or ask to change a permission. Contact Brad Friis at brad@clarityengine.co.nz. If you do not accept these terms, the questions stay closed. You can discuss another way to take part. Changing a choice cannot recall copies someone has already saved.')
]
SECURITY = [
 ('Agree the handling first', 'Before collecting answers, Clarity Engine sets out what is needed, who may read it, where it will be kept and for how long. Those details are shown on this page. Any unresolved handling arrangements must be settled before sensitive information is supplied.'),
 ('How this form stores answers', 'This form saves answers and earlier versions on the computer running it. It does not send them to Google Drive, an AI service or another online service. The form itself does not encrypt saved files. Device encryption, access protection and recovery must be checked separately before confidential client information is entered.'),
 ('Limit access', 'Keep access links private. Anyone holding a valid link may be able to open its permitted view; a link does not prove who they are. Assigned views limit the questions and context available to each person. Clarity Engine can revoke a link, but cannot recall earlier downloads or screenshots.'),
 ('Keep changes under your control', 'This assessment does not connect accounts, change business systems, send messages, spend money or carry out recommendations. You review the findings and agree any next work separately. People remain responsible for important business decisions.'),
 ('Keep and recover files carefully', 'Earlier saved versions help recover changes within this local record. They are not a separate backup. Clarity Engine must confirm backup, recovery, storage access and deletion arrangements for real client work. Downloaded files need the same care as the form.'),
 ('Report a concern', 'If information may have reached the wrong person, stop sharing the link or files and contact Brad Friis at brad@clarityengine.co.nz. Clarity Engine will review the concern and agree the next action with you.')
]
def bundle():
 return dict(version=VERSION, privacy=PRIVACY, security=SECURITY)
def fingerprint(terms):
 payload=dict(policies=bundle(), terms=terms)
 return hashlib.sha256(json.dumps(payload,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()
