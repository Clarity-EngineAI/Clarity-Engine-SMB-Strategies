from pathlib import Path
from xml.sax.saxutils import escape
import hashlib, json
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether, Image
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import HexColor, white
from reportlab.lib.units import mm
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
OUT = HERE / 'output/pdf/Clarity_Engine_Web_and_Print_Style_Guidelines_2026-10-28_Review.pdf'
OUT.parent.mkdir(parents=True, exist_ok=True)
FONT = ROOT / '01_Brand_System/Website_v8_1_TypeUI_Working_Copy/assets/fonts/instrument-sans.ttf'
LOGO = ROOT / '01_Brand_System/Website_v8_1_TypeUI_Working_Copy/assets/clarity-engine-logomark.png'
pdfmetrics.registerFont(TTFont('Instrument', str(FONT)))
INK = HexColor('#1c1b1f'); MUTED = HexColor('#55525b'); RULE = HexColor('#d5d1d6')
YELLOW = HexColor('#ffd64e'); MINT = HexColor('#c5e5cb'); PURPLE = HexColor('#cec8f4')
WIDTH = 180*mm
styles = {
 'title': ParagraphStyle('title', fontName='Instrument', fontSize=28, leading=32, textColor=INK, spaceAfter=18),
 'h': ParagraphStyle('h', fontName='Instrument', fontSize=18, leading=22, textColor=INK, spaceBefore=12, spaceAfter=9, keepWithNext=True),
 'body': ParagraphStyle('body', fontName='Instrument', fontSize=13.5, leading=20, textColor=INK, spaceAfter=10),
 'small': ParagraphStyle('small', fontName='Instrument', fontSize=10.5, leading=15.2, textColor=MUTED, spaceAfter=8),
 'cell': ParagraphStyle('cell', fontName='Instrument', fontSize=13.5, leading=18.5, textColor=INK),
 'label': ParagraphStyle('label', fontName='Instrument', fontSize=10.5, leading=14.5, textColor=INK, spaceAfter=9),
}
story=[]
def p(text, kind='body'): return Paragraph(text, styles[kind])
def add(text, kind='body'): story.append(p(text,kind))
def title(n, heading, lead):
 if story: story.append(PageBreak())
 add(f'{n:02d} / WEB AND PRINT', 'label'); add(heading, 'title'); add(lead)
def section(heading, text): add(heading,'h'); add(text)
def table(rows, widths, header=True):
 cells=[[p(escape(str(v)), 'cell') for v in row] for row in rows]
 t=Table(cells,colWidths=[v*mm for v in widths],repeatRows=1 if header else 0,hAlign='LEFT')
 commands=[('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),9),('RIGHTPADDING',(0,0),(-1,-1),9),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6),('LINEBELOW',(0,0),(-1,-1),.4,RULE)]
 if header: commands += [('BACKGROUND',(0,0),(-1,0),PURPLE)]
 t.setStyle(TableStyle(commands));story.append(t);story.append(Spacer(1,9))
def panel(label,text,colour=MINT):
 t=Table([[p(label,'label')],[p(text)]],colWidths=[WIDTH]);t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),colour),('LEFTPADDING',(0,0),(-1,-1),15),('RIGHTPADDING',(0,0),(-1,-1),15),('TOPPADDING',(0,0),(-1,0),12),('BOTTOMPADDING',(0,-1),(-1,-1),8)]));story.append(KeepTogether([Spacer(1,8),t]))

title(1,'Web and print\nstyle guidelines','One recognisable Clarity Engine identity, adapted for screens and for comfortable reading on paper.')
section('The design family','Use charcoal text, clear headings, comfortable spacing and the existing Clarity Engine logo. Let the content decide the layout. Use colour and graphics when they help someone understand or find information.')
section('Web and print have different jobs','The website uses warm-white, charcoal and yellow sections, large headings and responsive layouts. Printed documents use mainly white reading pages with selective yellow, mint and pale purple backgrounds.')
section('Keep the identity intact','Use the supplied mark in its original proportions beside the Clarity Engine name. Do not redraw, stretch or recolour it. On documents, put a client name under “Prepared for”. Keep Clarity Engine as the brand.')
panel('READING FIRST','Give the reader a clear purpose, useful content and an obvious next action. Add pages when needed; do not squeeze the text to meet a fixed page count.')
add('Reference compiled 28 October 2026 from the current website specification, accepted editorial direction and detailed editorial rules. Source map: page 9.','small')

title(2,'Colour','Use colour to organise information. Always keep meaning clear in words as well.')
table([['Colour','Value','Role'],['Charcoal','#1c1b1f','Text, headings, meaningful icons and arrows.'],['White','#ffffff','Main print page and reading area.'],['Warm white','#f9f6f0','Website canvas; document source notes or examples.'],['Yellow','#ffd64e','Web emphasis and major sections; labelled print attention panels.'],['Mint','#c5e5cb','Helpful notes, worked results and selected accents.'],['Pale purple','#cec8f4','Reference headers, quote rules and selected accents.'],['Secondary text','#55525b','Editorial captions and supporting information.'],['Fine rule','#d5d1d6','Editorial decorative separators.']],[38,34,108])
panel('PRINT RULE','All document headings and text stay charcoal or the specified supporting grey. Yellow is a background, never a text or heading colour.',YELLOW)
add('Website supporting values differ: muted text #676367, sand #eae7e1 and shared rule #d4d0c8. Preserve the colour combinations in the relevant website component.','small')

title(3,'Typography','Satoshi Medium 500 is the heading family. Instrument Sans at full width is the reading family.')
table([['Use','Current web specification','Editorial print starting rule'],['Main title','Homepage 40–79.2 px; services 48–82 px, with phone overrides.','Newsletter 36.75 pt; guide/workbook 33 pt.'],['Main reading text','Shared 17 px, line spacing 1.55. Homepage text varies by section.','15 pt with 23.25 pt line spacing.'],['Article / sidebar','Preserve the relevant page family.','Article 13.5 pt; sidebar 12.75 pt.'],['Section heading','Homepage 40–60 px; services 38–56 px, with responsive overrides.','Guide 21 pt; newsletter article 18.75 pt; sidebar 16.5 pt.'],['Table / caption','Preserve component rules.','Table 13.5 pt; caption 10.5 pt.'],['Footer / small label','Some existing labels are 11–14 px. Check readability.','Minimum 9 pt, with 12.6 pt line spacing.']],[38,71,71])
add('px means screen pixels. pt means print points. Line spacing is the distance between successive lines of text. Print values are the detailed specification’s starting rules, to verify in the finished output.','small')
add('Supporting website pages currently use DM Sans. Their fallback is Arial, then sans-serif. Do not silently restyle those pages or condense text to make it fit. Font supply and output rights must be checked before production.','small')

title(4,'Website layout','Keep the existing page families and their responsive behaviour. Responsive means the layout adjusts to the available screen width.')
section('Homepage','Use the dark opening, strong left-aligned heading, wide people illustration and Discover, Create, Check and Use sequence. Keep the wider yellow and dark chapter bands. Introduce each example before showing it.')
table([['Area','Existing desktop specification'],['Standard chapters','Maximum 1340 px; width is screen width minus 104 px; 88 px vertical padding.'],['Coloured chapters','Maximum 1500 px; width is screen width minus 32 px; padding 64 px vertically and 50 px horizontally.'],['Services','Maximum 1200 px; width is screen width minus 104 px.'],['Supporting pages','Maximum 1280 px; width is screen width minus 80 px. Article reading column maximum 760 px.']],[48,132])
section('Phone and tablet changes','Homepage navigation changes at 991 px. At 767 px, the business-brief diagram becomes vertical and the checking image stacks with its example. At 600 px, standard chapters have 24 px side space; coloured chapters have 12 px outer space and 20 px inner space.')
add('Services and supporting pages have their own thresholds. Check at 320 px as well as wider screens. Keep the established image crops, keyboard access and visible focus indicators. Do not impose a new spacing grid across the site.','small')

title(5,'Print layout','Use A4 portrait, 210 × 297 mm. Keep reading space clear and let longer content continue naturally.')
table([['Part','Detailed editorial starting rule'],['Side margins','15 mm each side; reading width 180 mm.'],['Running header','12–23 mm from the top of the page.'],['First-page title','Begins no earlier than 38 mm from the top.'],['Continuation text','Begins at 28 mm from the top.'],['Main content','Ends by 269 mm from the top.'],['Footer','Rule at 275 mm; footer content ends by 288 mm. Keep at least 6 mm clear above it.'],['Spacing','Use 2, 4, 6, 8 and 12 mm. Start with 4 mm between related paragraphs, 8 mm before sections and 6 mm inside notes.']],[48,132])
section('Keep related content together','Keep a heading with at least two lines of following text. Keep captions with images. Repeat table headings when a table continues. Keep every answer and cell, including long content.')
add('Newsletter lead layout: approximately 104 mm article, 67 mm sidebar and 9 mm gap. Later article pages use a full-width reading column. Verify this arrangement in the finished newsletter.','small')

title(6,'Reusable page parts','Use the same visual language across formats, with each part serving the content.')
table([['Part','How to use it'],['Header and footer','Keep the existing logo and Clarity Engine name. Include the short document title and correct page numbers.'],['Attention panel','Yellow background, charcoal text and a short label such as “Check this”. Use sparingly.'],['Notes and results','Warm white for source notes; mint for helpful notes or worked results; purple for reference accents. Add a clear label.'],['Images and quotes','Use purposeful images, readable captions and short supported quotations. Preserve meaningful details and authorised attribution.'],['Icons and arrows','Use the existing consistent line style. Pair meaningful icons with words. Make connections and choices clear.'],['Tables and diagrams','Use clear labels and readable text. Repeat table headings. Provide a written equivalent for a flowchart.'],['Links','Use descriptive, underlined links. Add bookmarks and a linked contents section when the length warrants them.']],[44,136])
add('Do not put private source paths or internal tracking labels on reader-facing pages. A drawn button, writing line or checkbox must not imply a working feature that the output does not provide.','small')

title(7,'Shape the layout\nto the purpose','Newsletters, guides and workbooks share an identity. Their structures serve different reading needs.')
section('Newsletter','Use articles, useful images, a sidebar and next-reading links. Start with the subject and lead story. A newsletter is reading material, not a discovery questionnaire.')
section('Reference guide','Explain the topic clearly and make information easy to find again. Use clear headings, short procedures, examples and checks. Keep the opening focused on what the guide helps the reader do.')
section('Workbook','Use worked examples, numbered actions, answer space and checks. Reserve writing space for exercises. Give enough room for the task and include “I don’t know yet” when an answer may be unknown.')
panel('TEACHING PATTERN','Do this → Check this → Expected result. Explain an unfamiliar word beside its first use. A person should be able to follow the instructions on their own.')
add('Write naturally in everyday NZ English. Keep sentences and questions brief. The master form supplies relevant, permitted personalisation; the document’s purpose decides the page structure.','small')

title(8,'Check the finished output','Check the actual web page or PDF after content and layout changes.')
section('Readability and access','Check text size, heading order, reading order and clear labels. For digital output, check text contrast at 4.5:1 and essential graphic boundaries at 3:1. Do not rely on colour alone. Check keyboard use and descriptive links on the website.')
section('Page and screen checks','Look for clipped words, overlapping content, awkward page breaks, distorted pictures and missing table cells. Check long titles and answers. Test the website at narrow widths and enlarged text. Inspect every final PDF page.')
section('Printing','Check greyscale as well as colour. Print on the intended printer before relying on margins, colour or writing space. Screen colour values are not a calibrated print specification. No CMYK colour recipe is recorded in the source rules.')
section('Facts, privacy and working features','Check names, facts, sources, image rights and permission to use client information. Confirm that links work and page numbers are correct. Do not treat a visual check as proof of screen-reader access, participant understanding or reliable data handling.')
panel('FINAL CHECK','Add space or pages before shrinking text. Fix a missing or unclear fact before treating a document as ready.')

title(9,'Sources and visual reference','The current editorial direction is anchored in the accepted library, with separate specifications for web and print.')
add('Accepted editorial reference', 'h')
previews=['01_Newsletter.png','02_Guide_Quick_Reference.png','05_Workbook_Exercise.png']
images=[]
for name in previews:
 im=Image(str(ROOT/'Approved_Library/Editorial_Design_v1.0'/name),width=42*mm,height=59*mm,kind='proportional');images.append(im)
t=Table([images,[p('Newsletter','small'),p('Reference guide','small'),p('Workbook','small')]],colWidths=[60*mm]*3);t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),0)]));story.append(t)
add('Editorial sources','h'); add('Accepted editorial direction, 25 October 2026; Shared editorial design rules, v0.1; five-page editorial reference, v1.0.','small')
add('Website sources','h'); add('Current v8.1 TypeUI package: brand and artwork; colours; typography; layout and spacing. The package records differences between existing website page families.','small')
add('The accompanying background record maps every section to its source and preserves approval states, exact paths and export limitations. This PDF gathers existing guidance; it does not introduce a new design direction.','small')
add('This readable export uses Instrument Sans throughout. Satoshi Medium remains the specified production heading font; it has not been converted or embedded in this export. The reference thumbnails show the accepted heading treatment.','small')

def decorate(c,doc):
 c.saveState();w,h=A4
 c.drawImage(str(LOGO),15*mm,h-23*mm,width=8*mm,height=8.5*mm,mask='auto',preserveAspectRatio=True)
 c.setFillColor(INK);c.setFont('Instrument',14);c.drawString(26*mm,h-20.5*mm,'Clarity Engine')
 c.setStrokeColor(RULE);c.setLineWidth(.45);c.line(15*mm,22*mm,w-15*mm,22*mm)
 c.setFillColor(MUTED);c.setFont('Instrument',9);c.drawString(15*mm,15.5*mm,'Web and print style guidelines  |  28 October 2026')
 c.setFillColor(MINT);c.rect(w-28*mm,12*mm,13*mm,8*mm,fill=1,stroke=0)
 c.setFillColor(INK);c.drawCentredString(w-21.5*mm,14.8*mm,str(doc.page))
 c.restoreState()
doc=SimpleDocTemplate(str(OUT),pagesize=A4,rightMargin=15*mm,leftMargin=15*mm,topMargin=36*mm,bottomMargin=30*mm,title='Clarity Engine | Web and print style guidelines',author='Clarity Engine',subject='Current web specifications and editorial design guidance, compiled 28 October 2026')
doc.build(story,onFirstPage=decorate,onLaterPages=decorate)
r=PdfReader(OUT)
print(json.dumps({'output':str(OUT),'pages':len(r.pages),'bytes':OUT.stat().st_size,'sha256':hashlib.sha256(OUT.read_bytes()).hexdigest(),'text_characters':[len(p.extract_text()) for p in r.pages]},indent=2))
