from pathlib import Path
import json,shutil
from reportlab.pdfgen import canvas
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Table,TableStyle,KeepTogether
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from pypdf import PdfReader
O=Path(__file__).parent
fonts=json.loads((O/'REQUIRED_FILES.json').read_text())
sets={'a':['Frama','Montreal','Montreal Medium','Montreal Italic'],'b':['Frama','Frama Text','Frama Text Bold','Frama Text Italic'],'c':['Editorial','Montreal','Montreal Medium','Montreal Italic']}
results=[]
for pair,roles in sets.items():
 old=O/f'document-{pair}.pdf'; saved=O/'originals'/f'chromium-document-{pair}.pdf'
 if old.exists() and not saved.exists():shutil.copy2(old,saved)
 fn={}
 for role,alias in zip(['head','body','strong','italic'],roles):
  name=pair+'-'+role;pdfmetrics.registerFont(TTFont(name,fonts[alias]['ttf']['path']));fn[role]=name
 pdfmetrics.registerFontFamily(fn['body'],normal=fn['body'],bold=fn['strong'],italic=fn['italic'],boldItalic=fn['strong'])
 body=ParagraphStyle('body',fontName=fn['body'],fontSize=11,leading=16.5,spaceAfter=6,textColor=HexColor('#1c1b1f'))
 lead=ParagraphStyle('lead',parent=body,fontSize=12,leading=18,spaceAfter=12)
 heading=ParagraphStyle('heading',parent=body,fontName=fn['head'],fontSize=18,leading=22,spaceBefore=10,spaceAfter=6)
 title=ParagraphStyle('title',parent=body,fontName=fn['head'],fontSize=28,leading=34,spaceAfter=10)
 eyebrow=ParagraphStyle('eyebrow',parent=body,fontSize=9,leading=12,textColor=HexColor('#555057'),spaceAfter=12)
 strong=ParagraphStyle('strong',parent=body,fontName=fn['strong'])
 cell=ParagraphStyle('cell',parent=body,leading=14.5,spaceAfter=0)
 cellhead=ParagraphStyle('cellhead',parent=cell,fontName=fn['strong'])
 def P(t,style=body):return Paragraph(t,style)
 story=[P('YOUR BUSINESS. YOUR WAY OF WORKING.',eyebrow),P('Make AI Work Your Way.',title),P('Clarity Engine sets up AI around your business knowledge, your voice and the way your team works.',lead),P('Get the basics clear',heading),P('Write down what your business does, who will use AI and which tools you have. Note what needs protecting and who can approve changes.'),P('Unsure? Write “I don’t know yet”.'),P('Choose one useful task',heading),P('Choose slow, repeated work with a result your team can check.')]
 rows=[['Task','AI prepares','Person decides'],['Booking a meeting','Times and an invitation','Approve the invitation'],['Customer complaint','A reply from checked facts','Confirm the reply and remedy'],['Overdue invoices','A report and email drafts','Choose who to chase'],['Meeting follow-up','Tasks and individual emails','Check owners, dates and wording']]
 table=Table([[P(v,cellhead if i==0 else cell) for v in row] for i,row in enumerate(rows)],colWidths=[44*mm,60*mm,70*mm],hAlign='LEFT')
 table.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),5),('RIGHTPADDING',(0,0),(-1,-1),9),('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7),('BACKGROUND',(0,0),(-1,0),HexColor('#eeece7')),('LINEABOVE',(0,0),(-1,0),1,HexColor('#1c1b1f')),('LINEBELOW',(0,0),(-1,-1),.4,HexColor('#b9b5af'))]))
 story += [table,Spacer(1,12),P('Check before sending',strong),P('Alex Morgan · Thursday 22 October 2026 · 2–2.30 pm NZDT · 30 minutes.'),P('Invoice CE-1042 · $1,250.00 · 14 days overdue.')]
 note=Table([[P('<b>People keep the final say.</b><br/>Agree which routine replies AI may handle. Keep sending invitations and other decisions with the person responsible.')]],colWidths=[174*mm])
 note.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),HexColor('#fff8dc')),('LINEBEFORE',(0,0),(0,-1),2,HexColor('#a99234')),('LEFTPADDING',(0,0),(-1,-1),10),('RIGHTPADDING',(0,0),(-1,-1),10),('TOPPADDING',(0,0),(-1,-1),8),('BOTTOMPADDING',(0,0),(-1,-1),5)]))
 story += [Spacer(1,6),note,Spacer(1,10),P('Māori · Tāmaki Makaurau · Whangārei · Ōtaki<br/>Ā ā · Ē ē · Ī ī · Ō ō · Ū ū'),P('“I’ll check our availability and get back to you.”',ParagraphStyle('italic',parent=body,fontName=fn['italic']))]
 def decoration(c,d):
  w,h=A4;c.setFillColor(HexColor('#1c1b1f'));c.drawImage(str(O/'../../Website_Mockup_v7/assets/clarity-engine-logomark.png'),18*mm,h-25*mm,width=8*mm,height=8*mm,mask='auto',preserveAspectRatio=True)
  c.setFont(fn['strong'],15.5);c.drawString(29*mm,h-22.5*mm,'Clarity Engine');c.setFont(fn['body'],9);c.drawRightString(w-18*mm,h-22.5*mm,'Business AI setup');c.setLineWidth(1);c.line(18*mm,h-29*mm,w-18*mm,h-29*mm)
  c.setStrokeColor(HexColor('#77717b'));c.setLineWidth(.4);c.line(18*mm,18*mm,w-18*mm,18*mm);c.setFillColor(HexColor('#555057'));c.setFont(fn['body'],9);c.drawString(18*mm,12*mm,'Clarity Engine · Practical setup guide');c.drawRightString(w-18*mm,12*mm,str(d.page))
 doc=SimpleDocTemplate(str(old),pagesize=A4,leftMargin=18*mm,rightMargin=18*mm,topMargin=36*mm,bottomMargin=24*mm,title='Clarity Engine | '+{'a':'Frama + Neue Montreal','b':'Frama + Frama Text','c':'Editorial New + Neue Montreal'}[pair],author='Clarity Engine')
 doc.build(story,onFirstPage=decoration,onLaterPages=decoration)
 reader=PdfReader(old);text='\n'.join(p.extract_text() for p in reader.pages)
 results.append(dict(pair=pair,pages=len(reader.pages),missing=[v for v in ['Māori','Tāmaki','Whangārei','Ōtaki','Ā ā','Ē ē','Ī ī','Ō ō','Ū ū','Thursday 22 October 2026','$1,250.00'] if v not in text],fonts=fn))
(O/'PDF_CHECKS.json').write_text(json.dumps(results,indent=2));print(json.dumps(results))
