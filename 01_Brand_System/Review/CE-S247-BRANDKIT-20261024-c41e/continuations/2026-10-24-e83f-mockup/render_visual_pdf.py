from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader
from pypdf import PdfReader
from PIL import Image
import json,hashlib
r=Path.cwd();out=r/'01_Brand_System/Review/CE-S247-BRANDKIT-20261024-c41e/continuations/2026-10-24-e83f-mockup';checks=json.loads((out/'local-evidence/RENDER_CHECK.json').read_text());results=[]
for variant in checks:
 kind=variant['kind'];assert all(not p['overflow'] and p['contentBottom']<p['footerTop']-20 for p in variant['pages']);assert not variant['errors'];assert all(f['status']=='loaded' for f in variant['fonts'])
 name={'harbour':'Harbour Office Services','kowhai':'Kōwhai Property and Office Support'}[kind];path=out/f'output/pdf/Clarity_Engine_{kind.title()}_Mockup_v0.1_Review.pdf';c=canvas.Canvas(str(path),pagesize=A4,pageCompression=1);c.setTitle('Clarity Engine | '+name);c.setAuthor('Clarity Engine');c.setSubject('Visual document review');w,h=A4
 for i,info in enumerate(variant['pages'],1):
  imagepath=out/f'output/preview/{kind}-page-{i}.png';c.bookmarkPage('page'+str(i));c.addOutlineEntry(['Your setup and learning plan','Check the setup','Everyday use'][i-1],'page'+str(i),level=0,closed=False);c.drawImage(ImageReader(str(imagepath)),0,0,width=w,height=h)
  if i==2:c.bookmarkPage('foundations')
  for link in info.get('links',[]):
   if link['target']=='#foundations':
    x1,y1,x2,y2=link['rect'];c.linkAbsolute('Back to setup questions','foundations',Rect=(x1/794*w,(1123-y2)/1123*h,x2/794*w,(1123-y1)/1123*h),thickness=0)
  c.showPage()
 c.save();reader=PdfReader(path);assert len(reader.pages)==3;assert not reader.attachments;assert '/JavaScript' not in str(reader.trailer);assert all(not p.extract_text().strip() for p in reader.pages)
 pixelmatches=[]
 for i,page in enumerate(reader.pages,1):
  ims=list(page.images);assert len(ims)==1;actual=ims[0].image.convert('RGB');expected=Image.open(out/f'output/preview/{kind}-page-{i}.png').convert('RGB');assert actual.size==expected.size and actual.tobytes()==expected.tobytes();pixelmatches.append(True)
  fonts=page['/Resources'].get('/Font',{});fonts=fonts.get_object() if hasattr(fonts,'get_object') else fonts
  for font in fonts.values():assert not any(k in str(font.get_object()) for k in ['/FontFile','/FontFile2','/FontFile3'])
 assert len(reader.pages[2].get('/Annots',[]))==1
 results.append({'variant':kind,'pdf':str(path.relative_to(r)),'pages':3,'image_pixels_exact':pixelmatches,'no_embedded_font_software':True,'image_only_not_selectable':True,'back_link_annotation':True,'bookmarks':len(reader.outline),'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'bytes':path.stat().st_size})
(out/'local-evidence/PDF_CHECKS.json').write_text(json.dumps(results,indent=2)+'\n');print(json.dumps(results))
