"""Rebuild local Review PDFs and reading pages. Requires bundled ReportLab only."""
from pathlib import Path
import json, html, re, hashlib, base64
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor, Color
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
from reportlab.lib.enums import TA_LEFT

ROOT = Path(__file__).resolve().parents[3]
KIT = ROOT / '01_Brand_System/Brand_Kit_v3'
SITE = ROOT / '01_Brand_System/Website_Mockup_v3'
DATA = json.loads((KIT/'source/provider-sheets.json').read_text())
W,H = 595.276,841.89
M = 51.024  # 18 mm
CW = W-2*M
INK,PAPER,LIME,BLUE,CORAL,MUTED,LINE = [HexColor(v) for v in ['#17191b','#fafbf8','#dfff62','#3448ee','#ff947c','#646863','#d8dcd4']]
for name, file in [('Space','space-grotesk.ttf'),('DM','dm-sans.ttf')]:
    pdfmetrics.registerFont(TTFont(name,str(SITE/'assets'/file)))

def para(c,text,x,y,width=CW,size=11,colour=INK,font='DM',leading=None):
    style=ParagraphStyle('text',fontName=font,fontSize=size,leading=leading or size*1.30,textColor=colour,spaceAfter=0,alignment=TA_LEFT)
    p=Paragraph(text,style)
    _,height=p.wrap(width,H)
    assert y-height>=52, f'Overflow: {text[:70]} at {y-height}'
    p.drawOn(c,x,y-height)
    return y-height

def text(c,s,x,y,size=11,colour=INK,font='DM'):
    c.setFillColor(colour);c.setFont(font,size);c.drawString(x,y,s)

def line(c,y,x=M,width=CW,colour=LINE):
    c.setStrokeColor(colour);c.setLineWidth(.6);c.line(x,y,x+width,y)

def mark(c,x,y,size=32,bg=INK,fg=LIME):
    c.setFillColor(bg);c.circle(x+size/2,y+size/2,size/2,stroke=0,fill=1)
    text(c,'c',x+size*.16,y+size*.24,size*.66,fg,'Space')
    text(c,'e',x+size*.43,y+size*.20,size*.66,fg,'Space')

def header(c,title,page,total,dark=False,asset='CE-WEB-001'):
    c.setFillColor(INK if dark else PAPER);c.rect(0,0,W,H,fill=1,stroke=0)
    fg=PAPER if dark else INK
    mark(c,M,H-66,29,LIME if dark else INK,INK if dark else LIME)
    text(c,'clarity engine',M+39,H-53,15,fg,'Space')
    text(c,'BUSINESS, SWITCHED ON.',M+39,H-66,6.5,fg)
    text(c,'REVIEW / 10 OCTOBER 2026',W-M-153,H-53,7,fg)
    line(c,43,colour=MUTED)
    text(c,title,M,29,8,fg)
    c.setFont('DM',8);c.setFillColor(fg);c.drawRightString(W-M,29,f'{asset} / v0.1 / {page:02d} of {total:02d}')

def section(c,n,title,y):
    line(c,y);y-=23
    text(c,n,M,y,10,BLUE,'Space')
    text(c,title,M+27,y,17,INK,'Space')
    return y-11

def item(c,title,body,y):
    y=para(c,html.escape(title),M,y,size=11,font='Space')-3
    return para(c,html.escape(body),M,y)-12

def prompt(c,s,y,caption='TYPE THIS / REPLACE THE BRACKETS'):
    p=Paragraph(html.escape(s),ParagraphStyle('prompt',fontName='DM',fontSize=11,leading=15.2,textColor=PAPER))
    _,ph=p.wrap(CW-30,H)
    total=ph+51
    assert y-total>=53, 'Prompt overflow'
    c.setFillColor(INK);c.rect(M,y-total,CW,total,fill=1,stroke=0)
    text(c,caption,M+15,y-19,7,LIME,'Space')
    p.drawOn(c,M+15,y-32-ph)
    return y-total-15

HANDOVER='Write a handover: goal, checked facts, source names and dates, agreed decisions, suggestions, open questions and next action. Leave out private details we do not need.'
SETUP='Business: ______  My role / experience: ______\nAccount / plan: ______  Who can help: ______\nInformation I may use: ______  Where I save checked work: ______'
START='Check your business account and who can see the work. Use only information you have permission to share. If you do not know, write "I don\'t know yet" and ask the owner or administrator before uploading. Then choose one slow or repeated task, such as a reply, meeting summary or checklist.'
CHECK='Compare with the source. Check names, dates, figures, links and missing details. Save checked work in normal business storage. A person with authority decides whether to send, spend, publish or change records. Typed instructions are not access controls.'

def sheet(p):
    dest=SITE/'downloads'/f'clarity-engine-{p["slug"]}-cheat-sheet.pdf'
    c=canvas.Canvas(str(dest),pagesize=(W,H))
    c.setTitle(f'Clarity Engine | {p["name"]} cheat sheet | Review')
    c.setAuthor('Clarity Engine')
    header(c,f'{p["name"]} / Quick guide',1,2,asset=f'CE-QG-{p["number"]}')
    y=H-99
    text(c,f'FIELD GUIDE / {p["number"]}',M,y,8,BLUE,'Space');y-=44
    text(c,p['name'],M,y,38,INK,'Space');y-=28
    y=para(c,p['tagline'],M,y,size=15,font='Space')-9
    y=para(c,p['scope'],M,y,size=9,colour=MUTED)-18
    y=section(c,'01','Check your starting point',y)
    y=para(c,START,M,y)-10
    y=para(c,html.escape(SETUP).replace('\n','<br/>'),M,y,size=10)-17
    y=section(c,'02','Use the controls in your app',y)
    for a,b in p['controls']:y=item(c,a,b,y)
    y=para(c,'<b>If your screen differs:</b> use a permitted, short brief in an ordinary chat. Ask your administrator or use the official help below. Do not change settings or buy a plan just to follow this guide.',M,y,size=10)
    y=para(c,'In the examples, replace {{business.name}} with your business name and [brackets] with your details.',M,y-12,size=11)-10
    para(c,'<font name="Space">Prompting tip:</font> '+html.escape(p['tip']),M,y,size=11)
    c.showPage()
    header(c,f'{p["name"]} / Prompting and context',2,2,asset=f'CE-QG-{p["number"]}')
    y=H-94
    text(c,'WORDS THAT GET WORK MOVING.',M,y,21,INK,'Space');y-=23
    y=para(c,'Context means the information the assistant needs. Commands below are ordinary instructions you type, not built-in slash commands or access controls.',M,y,size=11)-14
    y=section(c,'03','Give it a clear task',y)
    y=prompt(c,p['example'],y,p['example_title'].upper())
    
    for label,cmd in p['commands']:
        y=para(c,f'<font name="Space">{html.escape(label)}:</font> {html.escape(cmd)}',M,y,size=11)-7
    y-=7
    y=section(c,'04','Keep the context useful',y)
    y=para(c,html.escape(p['context']),M,y,size=11)-9
    y=para(c,'<font name="Space">Before you stop, type:</font> '+html.escape(HANDOVER),M,y,size=11)-8
    y=para(c,'Correct the handover, then save it yourself. In a new chat, paste it with the permitted sources. Ask the assistant to restate the task and gaps. Expected result: a checked starting point.',M,y,size=11)-13
    y=section(c,'05','Check it before you use it',y)
    y=para(c,html.escape(CHECK),M,y,size=11)-8
    y=para(c,'<font name="Space">Official help / checked 10 October 2026</font>',M,y,size=8)-4
    for label,url in p['sources']:
        y=para(c,f'<link href="{html.escape(url,quote=True)}" color="#3448ee"><u>{html.escape(label)}</u></link>',M,y,size=8)-3
    y=para(c,'Independent guidance. No provider endorsement. Features vary by account. Review draft; confirm suitability before client use.',M,y-4,size=8,colour=MUTED)
    c.save()

def reading_page(p):
    esc=html.escape
    commands=''.join(f'<li><strong>{esc(a)}</strong><p>{esc(b)}</p></li>' for a,b in p['commands'])
    controls=''.join(f'<li><strong>{esc(a)}</strong><p>{esc(b)}</p></li>' for a,b in p['controls'])
    sources=''.join(f'<li><a href="{esc(u,quote=True)}">{esc(t)}</a></li>' for t,u in p['sources'])
    doc=f'''<!doctype html><html lang="en-NZ"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>{p['name']} cheat sheet | Clarity Engine</title><meta name="description" content="Practical {p['name']} controls, prompting and context habits. Clarity Engine Review guide."><link rel="stylesheet" href="../style.css"><link rel="stylesheet" href="resources.css"><link rel="icon" href="../assets/favicon.svg"></head><body><a class="skip" href="#main">Skip to content</a><header class="resource-header"><a class="brand" href="../index.html">clarity engine</a><a class="underlink" href="../setups/{p['slug']}.html">{p['name']} setup</a></header><main id="main" tabindex="-1" class="resource-body"><p class="eyebrow">FIELD GUIDE {p['number']} / REVIEW / 10 OCTOBER 2026</p><h1>{p['name']}<br>cheat sheet.</h1><p class="section-lead">{p['tagline']}</p><p>{esc(p['scope'])}</p><p class="actions"><a class="button dark" href="../downloads/clarity-engine-{p['slug']}-cheat-sheet.pdf" download>Download PDF (2 pages)</a></p><nav aria-label="Guide sections"><a href="#start">Starting point</a><a href="#controls">App controls</a><a href="#prompt">Prompting</a><a href="#context">Context</a><a href="#check">Check</a></nav><section id="start"><h2>01 / Check your starting point</h2><p>{esc(START)}</p><ul><li>Business and my role: ______</li><li>My AI experience and account / plan: ______</li><li>Who can help and who can see this work: ______</li><li>Information I may share and where I save checked work: ______</li></ul></section><section id="controls"><h2>02 / Use the controls in your app</h2><ol>{controls}</ol><p>If your screen differs, use a permitted short brief in an ordinary chat and ask your administrator or use the official help below. Do not change settings or buy a plan just to follow this guide.</p></section><section id="prompt"><h2>03 / Give it a clear task</h2><p>Replace {{{{business.name}}}} with your business name and [brackets] with your details.</p><p>Context means the information the assistant needs. Commands below are ordinary instructions you type, not built-in slash commands or access controls.</p><h3>{esc(p['example_title'])}</h3><blockquote>{esc(p['example'])}</blockquote><p>{esc(p['tip'])}</p><ul class="command-list">{commands}</ul></section><section id="context"><h2>04 / Keep the context useful</h2><p>Context means the information the assistant needs for this task.</p><p>{esc(p['context'])}</p><h3>Before you stop, type this</h3><blockquote>{esc(HANDOVER)}</blockquote><p>Read and correct that handover, then save it yourself. In a new chat, paste it and provide the relevant permitted sources. Ask the assistant to restate the task and gaps.</p><p><strong>Expected result:</strong> a checked starting point for the next session.</p></section><section id="check"><h2>05 / Check it before you use it</h2><p>{esc(CHECK)}</p><h3>Official help</h3><ul>{sources}</ul><p>Checked 10 October 2026. Features vary by account. Ask the account owner or administrator for help.</p></section></main><footer class="resource-footer">Clarity Engine / v0.1 Review. Independent guidance; no provider endorsement. Confirm suitability before client use.</footer></body></html>'''
    (SITE/'resources'/f'{p["slug"]}-cheat-sheet.html').write_text(doc)

def brand_start(c,page,title,sub):
    header(c,'Sales and advertising / Brand guide',page,8,asset='CE-BRAND-V3')
    y=H-105
    text(c,f'BRAND IN PRACTICE / {page:02d}',M,y,8,BLUE,'Space');y-=43
    text(c,title,M,y,30,INK,'Space');y-=25
    return para(c,sub,M,y,size=12)-30

def brand_pdf():
    c=canvas.Canvas(str(KIT/'clarity-engine-marketing-brand-guide.pdf'),pagesize=(W,H))
    c.setTitle('Clarity Engine | Sales and advertising brand guide | v0.1 Review');c.setAuthor('Clarity Engine')
    header(c,'Sales and advertising / Brand guide',1,8,True,'CE-BRAND-V3')
    text(c,'V3 DIRECTION / PROPOSED SYSTEM',M,H-123,9,LIME,'Space')
    y=H-156
    for s in ['Good business.','Better equipped.']:y=para(c,s,M,y,size=43,colour=PAPER,font='Space',leading=45)-5
    y=para(c,'A practical guide for sales pages, advertisements and useful downloads.',M,y-20,size=15,colour=PAPER)-35
    # Flat business board, derived from the website's equation graphic.
    c.setFillColor(LIME);c.rect(M,210,CW,230,fill=1,stroke=0)
    text(c,'BUSINESS, SWITCHED ON.',M+24,410,9,INK,'Space')
    text(c,'Your business',M+24,361,32,INK,'Space')
    text(c,'+ clear instructions',M+24,321,25,INK,'Space')
    line(c,294,M+24,CW-48,INK)
    text(c,'A better starting point.',M+24,252,26,INK,'Space')
    para(c,'Review draft. Based on website v3, preferred by Brad Friis. Final identity, tagline and marketing rules require his approval. Existing technical guides remain separate.',M,169,size=11,colour=PAPER)
    c.showPage()
    y=brand_start(c,2,'01 / Identity','Make the name easy to recognise. Keep the mark secondary to the message.')
    mark(c,M,y-65,64);text(c,'clarity engine',M+82,y-42,29,INK,'Space')
    text(c,'BUSINESS, SWITCHED ON.',M+82,y-64,8,INK)
    y-=110
    y=item(c,'Preferred marketing lockup','Use the lowercase Space Grotesk name with the typographic ce roundel. The full business name is Clarity Engine in prose. The tagline is optional.',y)
    y=item(c,'Space and size','Proposed minimum: 45 mm wide in print or 180 px on screen for the full lockup. Leave at least half a roundel of clear space. Roundel alone: at least 9 mm or 36 px. Verify it at the final size.',y)
    y=item(c,'Colour and placement','Use ink/lime on a light surface; lime/ink on a dark surface. Use the supplied black version for greyscale. Keep name and mark upright, undistorted and away from busy content.',y)
    y=item(c,'What the files contain','assets/ includes editable SVG lockups and roundels, plus PNG exports. The SVGs embed the local heading font. These are new Review artwork based on v3, not an approved replacement for the supplied technical logo.',y)
    y=item(c,'Client and provider identity','Keep client names as the recipient or subject. Confirm permission before using a client logo. Provider logos retain their owners\' rules and must not imply partnership or endorsement.',y)
    para(c,'Decision needed: approve the exact artwork and minimum sizes, or request changes. Trademark clearance and real print proof remain unverified.',M,y-10,size=11)
    c.showPage()
    y=brand_start(c,3,'02 / Colour','Paper and ink do most of the work. Use one accent to draw attention.')
    colours=[('Ink','#17191b','Headings and body text',INK,PAPER),('Paper','#fafbf8','Open space and reading',PAPER,INK),('Lime','#dfff62','Hero areas and key action',LIME,INK),('Blue','#3448ee','Links and selected emphasis',BLUE,PAPER),('Coral','#ff947c','Occasional supporting accent',CORAL,INK)]
    for name,hx,use,bg,fg in colours:
        c.setFillColor(bg);c.rect(M,y-61,118,61,fill=1,stroke=0)
        if name=='Paper':c.setStrokeColor(LINE);c.rect(M,y-61,118,61,fill=0,stroke=1)
        text(c,name,M+12,y-24,13,fg,'Space');text(c,hx,M+12,y-43,9,fg)
        para(c,use,M+139,y-12,CW-139,size=12)
        y-=76
    y-=12
    y=item(c,'Proposed colour pairs','Ink works on paper, lime and coral. White or paper works on blue and ink. Blue links on paper stay underlined. Do not use lime or coral as text on paper; blue body text on coral is also unsuitable.',y)
    para(c,'Colour values are sRGB for screen use. Do not treat converted CMYK values as a print standard. A printer should proof the lime and blue on the intended stock. Meaning must still be clear in greyscale.',M,y,size=11)
    c.showPage()
    y=brand_start(c,4,'03 / Typography','Strong headlines. Quiet body text. Enough space to read.')
    text(c,'Make useful work',M,y,34,INK,'Space');y-=39
    text(c,'easier to repeat.',M,y,34,INK,'Space');y-=32
    y=para(c,'Space Grotesk Bold / headlines and the marketing name',M,y,size=10,colour=MUTED)-30
    y=para(c,'DM Sans Regular gives supporting copy room to breathe. Write short sentences. Use paragraphs that answer one question at a time.',M,y,size=15)-12
    y=para(c,'DM Sans Regular / body copy',M,y,size=10,colour=MUTED)-27
    for a,b in [
        ('Print starting sizes','A4 title 32-44 pt; section title 18-24 pt; body 11-12 pt with roughly 1.4 line spacing; supporting metadata 9 pt. Add a page before shrinking useful text.'),
        ('Screen starting sizes','Body at least 16 px. Headlines may be large, but must wrap at 320 px. Keep reading lines near 60-70 characters. Test text at 200% zoom.'),
        ('Spacing and rhythm','Use an 8 px screen spacing step and 4 mm print step as starting points. Keep related items closer together; separate sections with space and a fine rule.'),
        ('Font files and fallback','Both local font files have SIL Open Font Licence notices in the website assets. Keep those notices with redistributed fonts. Use Arial if the fonts cannot load; recheck wrapping. Georgia italic is optional for one brief accent, never an essential label.')]:y=item(c,a,b,y)
    c.showPage()
    y=brand_start(c,5,'04 / Graphics and layout','Use a picture to explain an idea. Let the content shape the page.')
    c.setFillColor(LIME);c.rect(M,y-164,CW,164,fill=1,stroke=0)
    text(c,'A CLEAR STARTING POINT',M+20,y-27,8,INK,'Space')
    text(c,'Business facts',M+20,y-67,25,INK,'Space')
    text(c,'+ a useful task + a check',M+20,y-103,23,INK,'Space')
    line(c,y-119,M+20,CW-40,INK)
    text(c,'A draft you can review.',M+20,y-148,19,INK,'Space')
    y-=194
    for a,b in [
        ('Business board','Use a flat ink or lime board with a short heading, two or three labelled ingredients and a result. An equation is an illustration, not measured evidence or a guaranteed outcome.'),
        ('Editorial composition','Lead with one clear idea. Pair a large headline with a smaller explanation and one next action. Align to a simple grid. Use ruled rows for lists and generous margins for reading.'),
        ('Supporting artwork','Use simple bars, circles, arrows or underlines only when they explain relationships or action. Keep connectors and labels readable. Avoid decorative charts, busy cards, gradients and glass effects.'),
        ('Images and evidence','Use permitted photographs that show real work when available. Do not invent customers, testimonials, results or staff. Label fictional specimens. A graphic of connected tools does not establish actual access or permission.')]:y=item(c,a,b,y)
    c.showPage()
    y=brand_start(c,6,'05 / Words and messages','Sound like someone who understands a small business.')
    for a,b in [
        ('Start with the business','Say what becomes clearer or easier. Follow with how the service helps: business context, agreed tasks, practical training and a useful handover. Match the exact offer and terms to the approved scope.'),
        ('Write for the reader','Use everyday NZ English, short sentences and specific examples. Explain AI as artificial intelligence at first use where the reader needs it. Say what to do next. Keep detailed conditions in a linked background note.'),
        ('Use modest, checkable claims','Describe intended benefits as possibilities. Only publish numerical savings, customer names, quotes, prices, guarantees or case studies when evidence and permission are recorded.'),
        ('Keep one next action','For an introduction page: Book a 15-minute intro. For a guide: Download the cheat sheet. Use the action only when its destination works and the associated handling is ready.')]:y=item(c,a,b,y)
    y=section(c,'EX','Illustrative copy for review',y-6)
    y=para(c,'<font name="Space">Headline:</font> Put AI to work on the jobs that slow you down.',M,y,size=14)-16
    y=para(c,'<font name="Space">Support:</font> Clarity Engine starts with your business, people and existing tools. We agree useful tasks, prepare clear instructions and help your team practise.',M,y,size=12)-15
    y=para(c,'<font name="Space">Action:</font> Book a 15-minute intro.',M,y,size=12)-20
    para(c,'These lines are specimens, not adopted claims or a commitment to a package. Do not write "save 10 hours a week" or "fully secure" without evidence that supports the exact claim.',M,y,size=11)
    c.showPage()
    y=brand_start(c,7,'06 / Applications','Two simple layouts to adapt. Use one message and one action.')
    # Social tile specimen.
    c.setFillColor(LIME);c.rect(M,y-218,218,218,fill=1,stroke=0)
    text(c,'clarity engine',M+17,y-27,12,INK,'Space')
    for i,s in enumerate(['Less guesswork.','A clearer','starting point.']):text(c,s,M+17,y-77-i*28,20,INK,'Space')
    line(c,y-173,M+17,184,INK);text(c,'Explore your AI setup.',M+17,y-199,10,INK)
    para(c,'<font name="Space">Square social post</font><br/><br/>Suggested canvas: 1080 × 1080 px. Keep essential text at least 64 px from the edge. Use a short headline, the name and one action. Test at phone size; include the message in the post text.',M+242,y-10,CW-242,size=11)
    y-=254
    c.setFillColor(INK);c.rect(M,y-164,CW,164,fill=1,stroke=0)
    text(c,'clarity engine',M+20,y-28,13,LIME,'Space')
    text(c,'Good business.',M+20,y-69,27,PAPER,'Space')
    text(c,'Better equipped.',M+20,y-102,27,PAPER,'Space')
    text(c,'Start with your business. Build from there.',M+20,y-137,11,PAPER)
    y-=191
    y=item(c,'Sales sheet or advertisement','A4: use 18 mm side margins, a clear title, a brief explanation, three useful points and one contact action. Small advertisements need less copy. Confirm final dimensions and safe areas with the placement owner.',y)
    para(c,'Both specimens are fictional layouts for review. No live contact destination or performance result is implied. The editable social specimen is included in assets/.',M,y,size=10,colour=MUTED)
    c.showPage()
    y=brand_start(c,8,'07 / Make and check','Use the kit, adapt the message, then inspect the final output.')
    for a,b in [
        ('Do this','Copy the editable artwork; retain the originals. Choose the audience, one message and one action. Use permitted business facts and assets. Resolve {{business.name}} and other placeholders before delivery.'),
        ('Check this','Read every line. Confirm sources, claims, permissions, status and contact destination. Check fonts, wrapping, alignment, contrast and greyscale. Test mobile layouts and keyboard use on interactive outputs.'),
        ('Expected result','A readable draft that someone can review without guessing what it means or what happens next. Save the editable source beside the final output and record its version, reviewer and accepted scope.'),
        ('Technical documents','Preserve CE-012 v0.2 and its supplied identity. The separate technical bridge proposes a small lime section marker and optional blue underlined links. It is a specimen only, not permission to restyle documents or open CE-013.'),
        ('Before public or client use','Brad Friis approves the exact identity, messaging and accepted applications. Confirm provider guidance against current official help. Print-proof colour, check PDF reading order and resolve booking/enquiry handling before launch.')]:y=item(c,a,b,y)
    y=section(c,'KIT','What is included',y)
    y=para(c,'Five two-page provider PDFs and matching readable web pages; local SVG/PNG marketing artwork; this guide; editable content and a rebuild script; a separate technical bridge proposal and specimen. See README.md for file paths, authority, checks and limits.',M,y,size=11)-18
    para(c,'Source: website v3 CSS, fonts and graphics, checked 10 October 2026; D64-D65; CE-012 technical guide. New recommendations are proposals. No final master-brand approval, participant trial, print proof, trademark clearance or accessibility certification is claimed.',M,y,size=10,colour=MUTED)
    c.save()

def svg_assets():
    font=base64.b64encode((SITE/'assets/space-grotesk.ttf').read_bytes()).decode()
    defs=f'<defs><style>@font-face{{font-family:CE;src:url(data:font/ttf;base64,{font}) format("truetype")}}text{{font-family:CE,Arial,sans-serif;font-weight:700}}</style></defs>'
    for variant,bg,fg,word in [('ink','#17191b','#dfff62','#17191b'),('reverse','#dfff62','#17191b','#fafbf8'),('mono','#17191b','#ffffff','#17191b')]:
        mark=f'<circle cx="32" cy="32" r="32" fill="{bg}"/><text x="10" y="47" font-size="43" fill="{fg}">c</text><text x="27" y="50" font-size="43" fill="{fg}">e</text>'
        for kind,width,body in [('roundel',64,mark),('lockup',420,mark+f'<text x="82" y="45" font-size="38" letter-spacing="-1.8" fill="{word}">clarity engine</text>')]:
            (KIT/'assets'/f'ce-{kind}-{variant}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} 64" role="img" aria-label="Clarity Engine marketing {kind}, Review">{defs}{body}</svg>')
    social=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1080" role="img" aria-label="Clarity Engine social post specimen, Review">{defs}<rect width="1080" height="1080" fill="#dfff62"/><text x="80" y="145" font-size="54" fill="#17191b">clarity engine</text><g fill="#17191b" font-size="100" letter-spacing="-4"><text x="80" y="390">Less guesswork.</text><text x="80" y="515">A clearer</text><text x="80" y="640">starting point.</text></g><path d="M80 815H1000" stroke="#17191b" stroke-width="3"/><text x="80" y="930" font-size="45" fill="#17191b">Explore your AI setup.</text></svg>'
    (KIT/'assets/social-post-specimen.svg').write_text(social)
    (KIT/'assets/tokens.css').write_text(':root { --ce-ink:#17191b; --ce-paper:#fafbf8; --ce-lime:#dfff62; --ce-blue:#3448ee; --ce-coral:#ff947c; --ce-muted:#646863; --ce-rule:#d8dcd4; }\n/* CE-BRAND-V3 v0.1 Review. Marketing only; not adopted master tokens. */\n')

def integrate():
    for p in DATA['providers']:
        f=SITE/'setups'/f'{p["slug"]}.html'
        s=f.read_text()
        section=f'''<section class="provider-download section wrap" aria-labelledby="download-title"><div><p class="eyebrow">A PRACTICAL STARTING POINT</p><h2 id="download-title">Your {p['name']}<br>cheat sheet.</h2><p class="section-lead">Useful instructions, context habits and prompting tips. Keep it beside you while you work.</p><div class="actions"><a class="button dark" href="../downloads/clarity-engine-{p['slug']}-cheat-sheet.pdf" download>Download PDF (2 pages)</a><a class="underlink" href="../resources/{p['slug']}-cheat-sheet.html">Read the guide online</a></div><p class="sample-notice">Clarity Engine / Review draft / 10 October 2026. Features depend on your product and account.</p></div><div class="download-board" aria-hidden="true"><span>CLARITY ENGINE / FIELD GUIDE {p['number']}</span><strong>{p['name']}</strong><p>Clear task.<br>Useful context.<br>A human check.</p><span>02 PAGES / KEEP IT HANDY</span></div></section>'''
        if 'class="provider-download ' in s:
            s=re.sub(r'<section class="provider-download .*?</section>',section,s,flags=re.S)
        else:s=s.replace('<section class="wrap section detail-cta">',section+'<section class="wrap section detail-cta">')
        f.write_text(s)
    css='''\n/* CE-S059: provider downloads, Review. */\n.provider-download{display:grid;grid-template-columns:1.35fr 1fr;gap:80px;align-items:center;border-bottom:1px solid var(--line)}.provider-download h2{margin:20px 0 26px}.provider-download .actions{margin-top:28px}.download-board{background:var(--lime);padding:32px;color:var(--ink)}.download-board>span{display:block;font-size:.625rem;letter-spacing:.08em}.download-board>strong{display:block;font:700 clamp(2rem,4vw,3.7rem)/1.05 var(--heading);letter-spacing:-.05em;margin:30px 0}.download-board>p{font:700 1.45rem/1.25 var(--heading);border-top:1px solid var(--ink);padding-top:20px;margin-bottom:26px}@media(max-width:880px){.provider-download{gap:40px}}@media(max-width:640px){.provider-download{grid-template-columns:1fr;gap:32px}.download-board{max-width:400px}.provider-download h2{font-size:2.6rem}}\n'''
    f=SITE/'style.css';s=f.read_text();s=s.split('/* CE-S059: provider downloads, Review. */')[0].rstrip();f.write_text(s+css)
    (SITE/'resources/resources.css').write_text('''.resource-header,.resource-footer{max-width:1000px;margin:auto;padding:30px 24px;display:flex;justify-content:space-between;gap:25px;flex-wrap:wrap}.resource-header{border-bottom:1px solid var(--line)}.resource-body{max-width:760px;margin:auto;padding:50px 24px 70px}.resource-body h1{font-size:clamp(3rem,9vw,5.5rem);margin:25px 0}.resource-body p{margin:18px 0}.resource-body nav{display:flex;gap:20px;flex-wrap:wrap;margin:38px 0}.resource-body a:not(.button){text-decoration:underline;text-underline-offset:4px}.resource-body section{padding-top:35px;margin-top:35px;border-top:1px solid var(--line)}.resource-body h2{font-size:1.9rem;line-height:1.2;margin-bottom:24px}.resource-body h3{font-size:1.3rem;margin-top:30px}.resource-body li{margin:16px 0}.resource-body li>p{margin:7px 0}.resource-body blockquote{margin:22px 0;background:var(--ink);color:var(--paper);padding:24px;border-left:5px solid var(--lime)}.resource-footer{font-size:.875rem;border-top:1px solid var(--line)}@media print{.resource-header,.resource-body,.resource-footer{max-width:none}.resource-body{padding:20px}.resource-body h1{font-size:36pt}.resource-body blockquote{background:white;color:black;border-left-color:black}nav,.actions{display:none}a{overflow-wrap:anywhere}}''')

if __name__=='__main__':
    for p in DATA['providers']:sheet(p);reading_page(p)
    brand_pdf();svg_assets();integrate()
    print('Created five provider PDFs, five reading pages, eight-page brand PDF and SVG assets; integrated provider downloads.')
