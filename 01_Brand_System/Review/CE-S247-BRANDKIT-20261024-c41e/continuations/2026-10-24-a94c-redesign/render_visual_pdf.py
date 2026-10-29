from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader
from pypdf import PdfReader
from PIL import Image
import json,hashlib,subprocess,shutil
r=Path.cwd();o=r/'01_Brand_System/Review/CE-S247-BRANDKIT-20261024-c41e/continuations/2026-10-24-a94c-redesign';checks=json.loads((o/'local-evidence/RENDER_CHECK.json').read_text());results=[];ids=['start','foundations','information','task','review'];titles=['A clearer start with AI','People and tools','Information check','One familiar task','Recorded answers and open questions']
for v in checks:
 kind=v['kind'];assert all(not p['overflow'] and p['contentBottom']<p['footerTop']-20 for p in v['pages']);assert v['yellowText']==0 and all(x['loaded']for x in v['images']) and all(f['status']=='loaded'for f in v['fonts']);assert not v['errors'];assert len(v['pages'])==5
 name={'harbour':'Harbour Office Services','kowhai':'Kōwhai Property and Office Support'}[kind];p=o/f'output/pdf/Clarity_Engine_{kind.title()}_Document_Specimen_v0.2_Review.pdf';c=canvas.Canvas(str(p),pagesize=A4,pageCompression=1);c.setTitle('Clarity Engine | '+name);c.setAuthor('Clarity Engine');c.setSubject('Document style visual review');w,h=A4
 for i,info in enumerate(v['pages']):
  c.bookmarkPage(ids[i]);c.addOutlineEntry(titles[i],ids[i],level=0,closed=False);c.drawImage(ImageReader(str(o/f'output/preview/{kind}-page-{i+1}.png')),0,0,width=w,height=h)
  for link in info.get('links',[]):
   target=link['target'].lstrip('#');assert target in ids
   x1,y1,x2,y2=link['rect'];c.linkAbsolute(target,target,Rect=(x1/794*w,(1123-y2)/1123*h,x2/794*w,(1123-y1)/1123*h),thickness=0)
  c.showPage()
 c.save();reader=PdfReader(p);assert len(reader.pages)==5 and len(reader.outline)==5;assert not reader.attachments;assert '/JavaScript'not in str(reader.trailer)
 for i,page in enumerate(reader.pages,1):
  assert not page.extract_text().strip();ims=list(page.images);assert len(ims)==1;actual=ims[0].image.convert('RGB');expected=Image.open(o/f'output/preview/{kind}-page-{i}.png').convert('RGB');assert actual.size==expected.size and actual.tobytes()==expected.tobytes()
  fonts=page['/Resources'].get('/Font',{});fonts=fonts.get_object()if hasattr(fonts,'get_object')else fonts
  for f in fonts.values():assert not any(k in str(f.get_object())for k in ['/FontFile','/FontFile2','/FontFile3'])
 annotations=[(i,len(page.get('/Annots',[])))for i,page in enumerate(reader.pages,1)];assert sum(n for _,n in annotations)==4
 for page in reader.pages:
  for ann in page.get('/Annots',[]):
   a=ann.get_object();assert a['/Subtype']=='/Link';dest=a['/Dest'];assert any(dest[0].idnum==q.indirect_reference.idnum for q in reader.pages)
 results.append({'variant':kind,'pdf':str(p.relative_to(r)),'pages':5,'image_pixels_exact':True,'image_only_not_selectable':True,'no_font_software_embedded':True,'bookmarks':5,'internal_links':4,'annotations_by_page':annotations,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size})
 d=o/'local-evidence/pdf-render';d.mkdir(exist_ok=True);subprocess.run(['/opt/homebrew/bin/pdftoppm','-r','96','-png',str(p),str(d/kind)],check=True,capture_output=True)
for i in [1,2,3,5]:subprocess.run(['/opt/homebrew/bin/pdftoppm','-f',str(i),'-singlefile','-gray','-r','96','-png',str(o/'output/pdf/Clarity_Engine_Harbour_Document_Specimen_v0.2_Review.pdf'),str(o/f'local-evidence/pdf-render/greyscale-{i}')],check=True,capture_output=True)
(o/'local-evidence/PDF_CHECKS.json').write_text(json.dumps(results,indent=2)+'\n');shutil.copyfile('/tmp/ce250-render.mjs',o/'render_sample.mjs');shutil.copyfile('/tmp/ce250-pdf.py',o/'render_visual_pdf.py');print(json.dumps(results))
