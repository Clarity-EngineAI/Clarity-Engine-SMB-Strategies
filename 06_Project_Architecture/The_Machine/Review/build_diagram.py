"""Build the linked Clarity Engine explainer. Requires reportlab and Pillow."""
from pathlib import Path
from math import atan2, cos, sin, pi
import json
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, Color
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase.pdfmetrics import stringWidth

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'Clarity_Engine_The_Machine.pdf'
W, H = landscape(A4)
INK, BODY, BLUE, WASH, LINE = map(HexColor, ['#1A1E23','#515154','#1A3340','#EDF5FA','#DEDEE3'])
c = canvas.Canvas(str(OUT), pagesize=(W,H), pageCompression=1)
c.setTitle('Clarity Engine - The Machine')
c.setAuthor('Clarity Engine')
c.setSubject('How the business AI setup, people, information and checks work together')
M = 51
page_titles = ['The whole solution','Understand the business','Prepare the AI setup','Do useful work','Check, learn and keep current','The three-part handover','The reusable library','What is available today']
links = []

def text(x,y,s,size=11,colour=INK,font='Helvetica'):
    c.setFillColor(colour); c.setFont(font,size); c.drawString(x,H-y-size,s)

def wrap(s,width,size=11,font='Helvetica'):
    lines=[]; line=''
    for word in s.split():
        candidate=(line+' '+word).strip()
        if stringWidth(candidate,font,size)>width and line:
            lines.append(line); line=word
        else: line=candidate
    return lines+[line]

def para(x,y,s,width,size=11,colour=BODY,leading=None):
    leading=leading or size*1.45
    for line in wrap(s,width,size):
        text(x,y,line,size,colour); y+=leading
    return y

def line(x1,y1,x2,y2,colour=LINE,width=1):
    c.setStrokeColor(colour); c.setLineWidth(width); c.line(x1,H-y1,x2,H-y2)

def arrow(x1,y1,x2,y2,label=None,lx=None,ly=None):
    line(x1,y1,x2,y2,BLUE,1.15)
    a=atan2(y2-y1,x2-x1)
    for sign in [-1,1]:
        line(x2,y2,x2-6*cos(a+sign*pi/7),y2-6*sin(a+sign*pi/7),BLUE,1.15)
    if label: text(lx if lx is not None else x1,ly if ly is not None else y1-19,label,11,BLUE)

def link(x,y,label,dest,size=11):
    text(x,y,label,size,BLUE)
    width=stringWidth(label,'Helvetica',size)
    line(x,y+size+2,x+width,y+size+2,BLUE,.6)
    c.linkRect(label,f'p{dest}',(x,H-y-size-5,x+width,H-y+3),relative=0,thickness=0)
    links.append({'from':current,'to':dest,'label':label})

def node(x,y,w,h,title,body='',dest=None,fill=False):
    c.setFillColor(WASH if fill else HexColor('#FFFFFF'))
    c.setStrokeColor(BLUE); c.setLineWidth(.85)
    c.roundRect(x,H-y-h,w,h,3,stroke=1,fill=1)
    ty=y+15
    for t in wrap(title,w-26,13,'Helvetica-Bold'):
        text(x+13,ty,t,13,INK,'Helvetica-Bold'); ty+=17
    if body:
        last = para(x+13,ty+8,body,w-26,11)
        assert last-11*1.45+11 < y+h-2, f'Text crosses node boundary: {title}'
    if dest:
        c.linkRect(title,f'p{dest}',(x,H-y-h,x+w,H-y),relative=0,thickness=0)
        links.append({'from':current,'to':dest,'label':title})
    return (x,y,w,h)

def start(n,title,subtitle):
    global current
    current=n
    c.bookmarkPage(f'p{n}')
    c.addOutlineEntry(title,f'p{n}',level=0,closed=False)
    logo=ROOT/'Review'/'clarity-engine-mark.png'
    if logo.exists(): c.drawImage(ImageReader(str(logo)),M,H-49,25,25,mask='auto',preserveAspectRatio=True,anchor='c')
    text(M+35,27,'Clarity Engine',15,INK,'Helvetica-Bold')
    text(625,30,'THE MACHINE',11,BLUE)
    line(M,64,W-M,64)
    text(M,83,title,27)
    para(M,126,subtitle,W-2*M,12)

def finish(n):
    line(M,535,W-M,535)
    if n!=1: link(M,550,'Back to overview',1)
    else: text(M,550,'Select a box or underlined link to explore.',11,BODY)
    if n>1: link(434,550,'Previous page',n-1)
    if n<8: link(550,550,'Next page',n+1)
    text(703,550,f'{n} / 8',11,BODY)
    c.showPage()

# 1. The overview deliberately gives the reader one left-to-right route.
start(1,'The whole solution','Clarity Engine helps a business set up artificial intelligence (AI) around its people, trusted information and everyday work.')
text(M,175,'START WITH THE BUSINESS',11,BLUE,'Helvetica-Bold')
xs=[51,204,357,510,663]
labels=[('Understand','People, tools, needs and limits.',2),('Prepare','Checked sources, clear rules and a suitable workspace.',3),('Do useful work','A small, agreed task with the right inputs.',4),('Check','A person checks the result before relying on it.',5),('Keep useful','Practise, hand over and review changes.',5)]
for i,(title,body,dest) in enumerate(labels):
    node(xs[i],203,128,130,title,body,dest,fill=i==1)
    if i<4: arrow(xs[i]+130,266,xs[i+1]-4,266)
text(57,346,'needs',11,BODY); text(211,346,'setup',11,BODY); text(364,346,'result',11,BODY); text(517,346,'checked use',11,BODY)
line(727,370,727,390,BLUE); line(727,390,268,390,BLUE); arrow(268,390,268,370)
text(316,397,'When something changes, review the affected setup and check again.',11,BLUE)
link(M,449,'Where the reusable parts come from',7)
link(446,449,'What the business takes away',6)
para(M,480,'People stay in control. Connections are optional. The business keeps its official records in its existing systems.',W-2*M,12,INK)
finish(1)

start(2,'Understand the business','Begin with the people and the business. Choose a useful task only after the basics are clear.')
node(51,191,213,112,'Owner and staff','Business, AI experience, existing accounts, tools and work that causes frustration.')
node(314,191,213,112,'One shared record','Reuse answers. Record sources, unknowns, responsibilities and information to protect.')
node(578,191,213,112,'Choose the next step','Compare AI with a simpler process or an existing tool. Agree the scope and success checks.')
arrow(266,247,310,247,'answers',270,222)
arrow(529,247,574,247,'evidence',527,222)
line(684,305,684,338,BLUE); arrow(684,338,684,365)
node(578,365,213,86,'If AI helps','Start with one bounded task. Prepare only what it needs.',3,True)
line(580,330,157,330,BLUE); arrow(157,330,157,365)
node(51,365,213,86,'If AI does not help','Improve the process or use the existing tool. Stop this AI route.')
text(303,372,'CHECK BEFORE COLLECTING',11,BLUE,'Helvetica-Bold')
para(303,399,'Agree who may see the information and what may be recorded. Interview permission does not permit AI uploads.',229,11)
link(M,493,'Next: prepare the AI setup',3)
finish(2)

start(3,'Prepare the AI setup','Give AI a small amount of permitted information and clear instructions for the work it is allowed to do.')
node(51,195,163,99,'Business originals','The current official records stay in the business systems.')
node(265,195,163,99,'Checked copies','Only the sources needed for this task, with origin and date.')
node(479,195,163,99,'AI workspace','An AI account. A Project is a work area; add one if needed.',fill=True)
node(693,195,98,99,'Task result','A proposed answer or output.',4)
arrow(216,244,261,244,'select',222,219)
arrow(430,244,475,244,'provide',430,219)
arrow(644,244,689,244,'draft',649,219)
node(479,348,163,89,'Clear instructions','Purpose, source rules, limits and output style.')
arrow(560,346,560,298,'guide',568,313)
node(51,348,163,89,'Optional connection','Only if justified, permitted and checked.',4)
line(133,346,133,322,BLUE); line(133,322,470,322,BLUE); arrow(470,322,470,270)
text(228,326,'permitted access to selected records',11,BLUE)
para(265,368,'Saved memory can help with context. Important facts and approvals stay in checked records.',163,11)
para(681,361,'A proposed setup, an installed setup and a tested setup are different things.',110,11)
para(M,478,'Copying is deliberate. This local Clarity Engine library does not automatically synchronise with an AI account.',W-2*M,12,INK)
finish(3)

start(4,'Do useful work','The person brings a task. The prepared setup helps AI produce something the person can check.')
node(51,193,209,108,'Person chooses a task','For example: prepare a reply, summarise an agreed reference or organise notes.')
node(316,193,209,108,'AI uses the setup','Task + permitted sources + instructions + any relevant template.',fill=True)
node(582,193,209,108,'Person checks the result','Compare with the sources. Correct errors and confirm missing facts.',5)
arrow(262,245,312,245,'request',265,218)
arrow(527,245,578,245,'output',535,218)
text(M,316,'ADD ONLY WHAT THE TASK NEEDS',11,BLUE,'Helvetica-Bold')
line(165,349,677,349,BLUE)
for x in [165,420,677]: line(x,368,x,349,BLUE)
arrow(420,349,420,305)
text(446,330,'relevant rules, inputs and checks',11,BLUE)
for x,title,body in [(51,'Brand and templates','Keep the business voice, layout and required fields consistent.'),(307,'Connected tools','Access only agreed records. Check the account, permissions and recovery route.'),(563,'Specialist work','Finance or sensitive work needs the right sources, checks and responsible reviewer.')]:
    node(x,370,228,101,title,body)
para(M,492,'Sending, spending, commitments, deletion and changes to client records need explicit human authority.',W-2*M,12,INK)
finish(4)

start(5,'Check, learn and keep current','Testing and practice happen during setup. A successful first output is not enough to hand the whole system over.')
node(51,197,213,114,'Compare and test','Set expected results first. Check normal work, important failures and the manual fallback.')
node(314,197,213,114,'Practise and hand over','The user does the task and checks it. Match the guide to the installed and tested setup.',6,True)
node(578,197,213,114,'Review changes','A changed source, rule, tool, access setting or task triggers a review of affected parts.')
arrow(266,252,310,252,'passes',270,227)
arrow(529,252,574,252,'in use',539,227)
line(685,313,685,350,BLUE); line(685,350,157,350,BLUE); arrow(157,350,157,383)
node(51,383,213,84,'Fix the affected part','Review sources or setup, get the required permission and test again.',3)
para(314,389,'If a check fails, hold the affected use. Use the manual route or ask the responsible person for help.',213,11)
para(578,389,'Ongoing support and review dates must be agreed. The diagram does not promise a fixed schedule.',213,11)
para(M,493,'People approve consequential decisions. The release covers only the work that has actually been authorised and checked.',W-2*M,12,INK)
finish(5)

start(6,'The three-part handover','Three linked documents explain the decisions, hold the setup and help the person do the work again.')
node(51,198,213,163,'Setup Workbook','Why this setup?\nBusiness needs, scope, sources, permissions, decisions, gaps and check results.',fill=True)
node(314,198,213,163,'AI Configuration Pack','What is the setup?\nInstructions, reference list, selected workspace, prompts, templates and change records.')
node(578,198,213,163,'Quick Guide','How do I use it?\nShort steps, examples, checks, recovery and where to get help.')
arrow(266,276,310,276,'defines',266,251)
arrow(529,276,574,276,'supplies',528,251)
line(684,363,684,400,BLUE); line(684,400,157,400,BLUE); arrow(157,400,157,363)
text(290,410,'Practice and later changes update the relevant records.',11,BLUE)
para(M,459,'Use one source for each fact or decision, then link to it. Keep instructions, installed settings and the guide in step.',W-2*M,12,INK)
link(M,500,'See where reusable material comes from',7)
finish(6)

start(7,'The reusable library','Clarity Engine keeps reusable methods separate from each business\'s private information and actual setup.')
text(51,180,'CLARITY ENGINE LIBRARY',11,BLUE,'Helvetica-Bold')
text(455,180,'TAILORED FOR ONE BUSINESS',11,BLUE,'Helvetica-Bold')
groups=[('Direction and safeguards','00 Governance: decisions and approvals\n01 Brand system: identity and writing\n03 Security: information and access checks'),('Understand and prepare','02 Discovery: business and work\n04 Memory and knowledge: sources and placement\n05 Instruction generators: reusable rules\n06 Project architecture: workspace choices'),('Work, prove and teach','07 Integrations: permitted connections\n08 Workflows and prompts: repeatable tasks\n09 Document templates: consistent outputs\n10 Deployment and testing: setup and checks\n11 Training and adoption: practice and guides')]
y=206
for title,body in groups:
    text(51,y,title,13,INK,'Helvetica-Bold'); y+=23
    for s in body.split('\n'): text(51,y,s,11,BODY); y+=16
    y+=15
node(455,218,336,102,'Select and adapt','Use the relevant reusable parts with checked business answers and permitted sources.',2,True)
arrow(396,263,451,263,'reuses',398,239)
node(455,372,336,102,'One business setup and handover','The checked setup, its three-part pack and agreed help. Private records stay outside the reusable library.',6)
arrow(623,322,623,368,'checks and permission',633,338)
para(455,488,'Lessons return to the library only after review. Do not copy private client material into reusable assets.',336,11)
finish(7)

start(8,'What is available today','This map explains the intended whole solution. The local records checked on 10 October 2026 show a build still in progress.')
text(51,190,'PREPARED SO FAR',11,BLUE,'Helvetica-Bold')
text(439,190,'STILL NEEDS COMPLETION OR VERIFICATION',11,BLUE,'Helvetica-Bold')
items_left=[('The foundation','Governance, the overall architecture and the discovery/security assessment specification are recorded.'),('Discovery material','Owner, staff and follow-up forms, supporting guides and locally prepared setup packs exist.'),('A local pack tool','Imports selected owner-form answers, holds corrections for review, and previews and downloads document layouts.')]
items_right=[('The reusable delivery system','Source rules, instruction generators, workspace selection, connected workflows, final templates and release procedures remain at different build stages.'),('Automatic AI generation','The local pack tool\'s live generation route is blocked. A layout preview is not a generated tailored setup.'),('Real-world proof','Actual account controls, permissions, installed settings, recovery and independent use need evidence for the selected business and scope.')]
for x,items in [(51,items_left),(439,items_right)]:
    y=223
    for title,body in items:
        text(x,y,title,14,INK,'Helvetica-Bold'); y=para(x,y+25,body,352,11)+24
line(420,190,420,485)
link(51,502,'Return to the whole solution',1)
finish(8)
c.save()
(ROOT/'Review'/'navigation.json').write_text(json.dumps({'pages':page_titles,'links':links},indent=2)+'\n')
print(f'Created {OUT.name}: 8 pages, {len(links)} internal links')
