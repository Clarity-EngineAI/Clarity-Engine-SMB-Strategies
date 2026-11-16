"""Build one local monthly PDF and selectable prompt companion. No site mutation.

Use the bundled Python. Pass --data and --output for subsequent issues.
Run the PDF skill's operation marker before authoring a new/revised PDF.
"""
from pathlib import Path
import argparse
import html
import json
import re
import xml.etree.ElementTree as ET
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph
from reportlab.graphics.barcode.qr import QrCodeWidget
from reportlab.graphics.shapes import Drawing
from reportlab.graphics import renderPDF

BASE = Path(__file__).resolve().parents[1]
ROOT = BASE.parents[1]
KIT = ROOT / '01_Brand_System/Brand_Kit_v3/assets'
W, H = 595.276, 841.89
M, CW = 38, W - 76
INK, PAPER, LIME, MUTED, RULE, TINT = [HexColor(s) for s in
    ['#17191b', '#fcfcf9', '#dfff62', '#53564f', '#c4c5bd', '#f1f0eb']]
for name, filename in [('DM','dm-sans.ttf'),('Space','space-grotesk.ttf')]:
    pdfmetrics.registerFont(TTFont(name, str(KIT / filename)))

def safe(s):
    return html.escape(s).replace('\n', '<br/>')

class Sheet:
    def __init__(self, path, data):
        self.c = canvas.Canvas(str(path), pagesize=(W,H), pageCompression=1)
        self.d = data
        self.bounds = []
        self.c.setTitle(f"Clarity Engine | {data['series']} | {data['provider']} | Issue {data['issue']}")
        self.c.setAuthor('Clarity Engine')
        self.c.setSubject(f"{data['asset_id']} v{data['version']} {data['status']}; monthly series prototype")
        self.c.setFillColor(PAPER); self.c.rect(0,0,W,H,fill=1,stroke=0)

    def para(self, s, x, top, width, size=10, font='DM', colour=INK, leading=None, limit=None, raw=False):
        st=ParagraphStyle('p',fontName=font,fontSize=size,leading=leading or size*1.23,textColor=colour)
        p=Paragraph(s if raw else safe(s),st)
        _, h=p.wrap(width,H)
        bottom=top+h
        assert bottom <= (limit if limit else H-25), f'Overflow {s[:60]}: {bottom} > {limit}'
        p.drawOn(self.c,x,H-bottom)
        self.bounds.append({'kind':'paragraph','text':s, 'x':x,'top':top,'width':width,'bottom':bottom})
        return bottom

    def text(self,s,x,top,size=10,font='DM',colour=INK):
        self.c.setFont(font,size); self.c.setFillColor(colour)
        self.c.drawString(x,H-top-size*.8,s)
        self.bounds.append({'kind':'text','text':s,'x':x,'top':top,'width':pdfmetrics.stringWidth(s,font,size),'bottom':top+size})

    def rect(self,x,top,w,h,fill=None,stroke=None,radius=0):
        self.c.setFillColor(fill or PAPER); self.c.setStrokeColor(stroke or PAPER)
        if radius:
            self.c.roundRect(x,H-top-h,w,h,radius,stroke=bool(stroke),fill=bool(fill))
        else:
            self.c.rect(x,H-top-h,w,h,stroke=bool(stroke),fill=bool(fill))

    def line(self,x,top,w,colour=RULE):
        self.c.setStrokeColor(colour);self.c.setLineWidth(.55)
        self.c.line(x,H-top,x+w,H-top)

    def section(self,n,title,x,top,w,rule=True):
        # Shared baseline, title inset and body start for every numbered section.
        if rule:
            self.line(x,top,w)
        self.text(f'{n:02}',x,top+12,9,'Space',MUTED)
        self.para(title,x+24,top+9,w-24,size=13,font='Space',leading=16,limit=top+26)
        return top+33

    def prompt(self,s,x,top,w,limit,size=10.2):
        bottom=self.para(s,x+11,top,w-11,size,leading=12.8,limit=limit)
        self.c.setStrokeColor(RULE);self.c.setLineWidth(1)
        self.c.line(x,H-top-1,x,H-bottom+1)
        return bottom

    def check_region(self,name,start,top,bottom):
        # Fail before saving if replacement copy crosses into the next section.
        for item in self.bounds[start:]:
            assert item['top'] >= top and item['bottom'] <= bottom, f"{name} overflow: {item['text'][:60]}"
            assert item['x'] >= M and item['x']+item['width'] <= W-M+.01, f"{name} outside margin"

    def link(self,url,x,top,w,h):
        self.c.linkURL(url,(x,H-top-h,x+w,H-top),relative=0,thickness=0)

    def logo(self,x,top,height):
        # Preserve the supplied SVG geometry as vector paths. Its vocabulary is M/C/Z.
        root=ET.parse(KIT/'CE_Logomark_Black.svg').getroot()
        sw,sh=float(root.get('width')),float(root.get('height'))
        c=self.c;c.saveState();c.translate(x,H-top);c.scale(height/sh,-height/sh)
        c.setFillColor(INK)
        for el in root:
            if not el.tag.endswith('path'): raise ValueError('Unsupported SVG element')
            c.saveState()
            tr=el.get('transform','')
            if tr:
                m=re.fullmatch(r'translate\(([-\d.]+),([-\d.]+)\)',tr)
                if not m: raise ValueError('Unsupported SVG transform')
                c.translate(float(m[1]),float(m[2]))
            tokens=re.findall(r'[A-Za-z]|[-+]?(?:\d*\.\d+|\d+)(?:[eE][-+]?\d+)?',el.get('d'))
            p=c.beginPath();i=0;cmd=None
            while i<len(tokens):
                if tokens[i].isalpha(): cmd=tokens[i];i+=1
                if cmd=='M': p.moveTo(float(tokens[i]),float(tokens[i+1]));i+=2
                elif cmd=='C': p.curveTo(*map(float,tokens[i:i+6]));i+=6
                elif cmd=='Z': p.close();cmd=None
                else: raise ValueError(f'Unsupported SVG path {cmd}')
            c.drawPath(p,fill=1,stroke=0,fillMode=1);c.restoreState()
        c.restoreState()
        return sw/sh*height

    def bulb(self,x,top):
        # A bounded 28 x 32 pt vector, drawn in local top-down coordinates.
        # The complete feature text sits outside this footprint, not just its title.
        c=self.c;c.saveState();c.translate(x,H-top);c.scale(1,-1)
        c.setStrokeColor(INK);c.setLineWidth(1.05);c.setLineCap(1);c.setLineJoin(1)
        p=c.beginPath();p.moveTo(10,24);p.lineTo(10,21)
        p.curveTo(10,18,6,17,6,12);p.curveTo(6,2,22,2,22,12)
        p.curveTo(22,17,18,18,18,21);p.lineTo(18,24);p.close()
        c.drawPath(p,fill=0,stroke=1)
        c.line(11,27,17,27);c.line(12,30,16,30)
        c.line(14,23,14,17);c.line(14,17,11,14);c.line(14,17,17,14)
        for x1,y1,x2,y2 in [(14,0,14,1),(2,12,0,12),(26,12,28,12),(4,3,2,1),(24,3,26,1)]:
            c.line(x1,y1,x2,y2)
        c.restoreState()
        self.bounds.append({'kind':'icon','text':'Lightbulb','x':x,'top':top,'width':28,'bottom':top+32})

    def build(self):
        d=self.d;c=self.c
        # An understated masthead, aligned to the same outer grid as the page.
        lw=self.logo(M,24,26)
        self.text('Clarity Engine',M+lw+10,25,14.5,'Space')
        self.text(d['series'].upper(),M+lw+10,43,7.2,'DM',MUTED)
        label=f"{d['date']}  /  ISSUE {d['issue']}  /  {d['status'].upper()}"
        c.setFont('DM',7.1);c.setFillColor(MUTED);c.drawRightString(W-M,H-32,label)
        top_offer='Free monthly PDF: get the next issue'
        c.setFont('DM',7.4);c.setFillColor(INK);c.drawRightString(W-M,H-47,top_offer)
        tw=pdfmetrics.stringWidth(top_offer,'DM',7.4)
        self.line(W-M-tw,50,tw,INK)
        self.link(d['signup_url'],W-M-tw,38,tw,14)
        self.line(M,61,CW)
        self.para(d['title'],M,74,CW,33,'Space',leading=37,limit=111)
        self.para(d['intro'],M,116,CW,10.3,leading=13,limit=129)

        # Two working columns repeat exactly in the upper and lower rows.
        left=302;gap=26;right=CW-left-gap;rx=M+left+gap
        top=141;start=len(self.bounds)
        y=self.section(1,d['brief']['title'],M,top,left)
        y=self.para(d['brief']['instruction'],M,y,left,9.6,leading=12,limit=210)+7
        self.text('PASTE THIS',M,y,7.1,'Space',MUTED);y+=13
        y=self.prompt(d['brief']['prompt'],M,y,left,limit=300)+8
        self.para(d['brief']['check'],M,y,left,9,leading=11.5,colour=MUTED,limit=321)
        y=self.section(2,d['habits']['title'],rx,top,right)
        for title,body in d['habits']['items']:
            y=self.para(title,rx,y,right,10.1,'Space',leading=12,limit=317)+2
            y=self.para(body,rx,y,right,9.6,leading=12,limit=317)+7

        self.check_region('Upper lessons',start,top,306)

        # The setup is a single reading group. Four equal definition columns
        # share label and description baselines, with no decorative separators.
        top=318;ph=139;start=len(self.bounds)
        self.rect(M,top,CW,ph,fill=TINT)
        sx=M+14;sw=CW-28
        y=self.section(3,d['shortcuts']['title'],sx,top+2,sw,rule=False)-1
        y=self.para(d['shortcuts']['note'],sx,y,sw,9.5,leading=12,limit=top+55)+4
        y=self.para(d['shortcuts']['prompt'],sx,y,sw,9.5,leading=12,limit=top+72)+7
        col=(sw+14)/4
        end=y
        for i,(label,body) in enumerate(d['shortcuts']['labels']):
            x=sx+i*col
            self.text(label,x,y,11.5,'Space')
            end=max(end,self.para(body,x,y+19,col-14,9.7,leading=12,limit=top+ph-27))
        self.para(d['shortcuts']['try'],sx,end+6,sw,9.2,leading=12,limit=top+ph-9)

        self.check_region('Commands',start,top,top+ph-9)

        top=473;start=len(self.bounds)
        y=self.section(4,d['checklist']['title'],M,top,left)
        y=self.para(d['checklist']['instruction'],M,y,left,9.6,leading=12,limit=551)+7
        y=self.prompt(d['checklist']['prompt'],M,y,left,limit=605,size=10.1)+8
        self.para(d['checklist']['check'],M,y,left,9,leading=11.5,colour=MUTED,limit=624)
        y=self.section(5,d['followups']['title'],rx,top,right)
        y=self.para(d['followups']['instruction'],rx,y,right,9.6,leading=12,limit=553)+9
        for title,body in d['followups']['items']:
            y=self.para(f'<font name="Space">{safe(title)}</font> {safe(body)}',rx,y,right,9.4,leading=11.6,limit=628,raw=True)+3

        self.check_region('Lower lessons',start,top,609)

        top=621;start=len(self.bounds)
        self.line(M,top,CW)
        self.bulb(M+1,top+15)
        fx=M+42;fw=CW-42
        self.para(d['fact']['title'],fx,top+12,fw,12.8,'Space',leading=16,limit=top+28)
        y=self.para(d['fact']['body'],fx,top+35,fw,9.5,leading=12,limit=top+59)+4
        y=self.para(d['fact']['try'],fx,y,fw,9.5,leading=12,limit=top+84)+5
        self.para(d['fact']['check'],fx,y,fw,7.8,leading=10,colour=MUTED,limit=top+94)

        self.check_region('Sketch feature',start,top,715)

        top=727;ph=56;start=len(self.bounds)
        # One crisp lime invitation. QR quiet zone is white and wholly contained.
        self.rect(M,top,CW,ph,fill=LIME)
        sx=M+12;qw=48;qx=W-M-qw-6;offer_width=qx-sx-12
        self.para(d['cta']['title'],sx,top+8,offer_width,14.7,'Space',leading=17,limit=top+25)
        self.para(d['cta']['offer'],sx,top+27,offer_width,9,leading=11,limit=top+39)
        self.text(d['cta']['button'],sx,top+43,8.8,'Space')
        self.line(sx,top+53,pdfmetrics.stringWidth(d['cta']['button'],'Space',8.8),INK)
        self.text(d['cta']['frequency'],sx+100,top+43,7.6,'DM')
        self.check_region('Monthly invitation',start,top,top+ph-3)
        qr=QrCodeWidget(d['signup_url'],barLevel='M',barBorder=4)
        x0,y0,x1,y1=qr.getBounds()
        dr=Drawing(qw,qw,transform=[qw/(x1-x0),0,0,qw/(y1-y0),0,0]);dr.add(qr)
        self.rect(qx,top+4,qw,qw,fill=HexColor('#ffffff'))
        renderPDF.draw(dr,c,qx,H-top-qw-4)
        self.link(d['signup_url'],M,top,CW,ph)
        self.para(d['cta']['print_url'],M,789,244,7.8,'Space',leading=10,limit=799)
        self.link(d['signup_url'],M,787,234,12)
        # Measure this small navigation row so its final edge is truly flush right.
        date='10 Oct 2026';date_w=pdfmetrics.stringWidth(date,'DM',7.1)
        edge=W-M
        self.text(date,edge-date_w,789,7.1,'DM',MUTED)
        edge-=date_w+12
        for label,source in [('Images',d['sources'][1]),('Prompts',d['sources'][0])]:
            width=pdfmetrics.stringWidth(label,'DM',7.3);x=edge-width
            self.text(label,x,789,7.3,'DM')
            self.line(x,798,width,INK)
            self.link(source['url'],x-1,787,width+2,12)
            edge=x-12
        self.text('Sources:',edge-pdfmetrics.stringWidth('Sources:','DM',7.3),789,7.3,'DM',MUTED)
        # Exact supplied footer. Document footer is aligned to the outer margin.
        fs=7.2
        assert pdfmetrics.stringWidth(d['footer'],'DM',fs)<=CW
        self.text(d['footer'],M,806,fs,'DM',MUTED)
        c.bookmarkPage('issue');c.addOutlineEntry(f"Issue {d['issue']} | {d['provider']}",'issue')
        c.save()
        return self.bounds

def companion(d):
    lines=[f"CLARITY ENGINE | {d['series']} | Issue {d['issue']} | {d['provider']}",f"v{d['version']} {d['status']}",'',d['reader_note'],'', '1. GIVE IT A USEFUL BRIEF',d['brief']['prompt'],'',d['brief']['check'],'','2. USEFUL HABITS']
    for title,body in d['habits']['items']: lines.extend([title,body,''])
    lines.extend(['3. MAKE YOUR OWN /COMMANDS',d['shortcuts']['note'],d['shortcuts']['prompt']])
    lines.extend(f'{label}: {body}' for label,body in d['shortcuts']['labels'])
    lines.extend(['',d['shortcuts']['try'],d['shortcuts']['scope'],'','4. MAKE A CHECKLIST',d['checklist']['prompt'],d['checklist']['check'],'','5. FIX THE ANSWER'])
    lines.extend(f'{title} {body}' for title,body in d['followups']['items'])
    lines.extend(['','6. DID YOU KNOW?',d['fact']['body'],d['fact']['try'],d['fact']['check'],'','MONTHLY PDF',d['cta']['title'],d['cta']['offer'],d['signup_url'],f"Review note: {d['signup_state']}",'','Official OpenAI sources checked 10 October 2026:'])
    lines.extend(f"{s['title']}: {s['url']}" for s in d['sources'])
    lines.extend(['',d['footer'],''])
    return '\n'.join(lines)

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--data',type=Path,default=BASE/'source/issue-01-chatgpt.json')
    ap.add_argument('--output',type=Path,default=BASE/'clarity-engine-monthly-01-chatgpt.pdf')
    args=ap.parse_args()
    data=json.loads(args.data.read_text())
    args.output.parent.mkdir(parents=True,exist_ok=True)
    bounds=Sheet(args.output,data).build()
    args.output.with_suffix('.txt').write_text(companion(data))
    args.output.with_suffix('.layout.json').write_text(json.dumps(bounds,indent=2))
    print(f"Saved {args.output}")
