from pathlib import Path
from PIL import Image,ImageDraw
import pdfplumber,subprocess,json,logging
logging.getLogger('pdfminer').setLevel(logging.ERROR)
p=Path('00_Governance/Sessions/Checkpoints/2026-10-10-74_CHECKS')
records=[]
for file in sorted(p.glob('*.pdf')):
    with pdfplumber.open(file) as doc:
        text='\n'.join(page.extract_text() or '' for page in doc.pages)
        count=len(doc.pages)
        outside=[i+1 for i,page in enumerate(doc.pages) if any(c['x0']<0 or c['x1']>page.width+1 or c['top']<0 or c['bottom']>page.height+1 for c in page.chars)]
    (p/(file.stem+'.txt')).write_text(text)
    normal=' '.join(text.split())
    if file.name=='notes-no-print.pdf':
        assert 'Sample workshop' not in text and 'Sample owner' not in text
    if file.name in ['owner-long-print.pdf','correction-long-print.pdf']:
        assert 'END OF LONG ANSWER' in normal
    if file.name!='boost-instructions-print.pdf':
        assert '30 days after setup' in normal
        assert '30 days without activity' in normal
    assert 'brad@clarityengine.co.nz' in normal
    assert not outside,(file.name,outside)
    subprocess.run(['pdftoppm','-scale-to','700','-png',str(file),str(p/file.stem)],check=True,capture_output=True)
    pages=[Image.open(p/(file.stem+'-'+str(i+1).zfill(len(str(count)))+'.png')).convert('RGB') for i in range(count)]
    cols=4;w=max(x.width for x in pages);h=max(x.height for x in pages)+24
    contact=Image.new('RGB',(cols*w,((len(pages)+cols-1)//cols)*h),'#ddd');draw=ImageDraw.Draw(contact)
    for i,img in enumerate(pages):
        x=i%cols*w;y=i//cols*h;contact.paste(img,(x,y));draw.text((x+5,y+img.height+4),f'{file.stem} - {i+1}',fill='black')
    contact.save(p/(file.stem+'-contact.png'))
    records.append({'file':file.name,'pages':count,'textChecks':'PASS','pageBounds':'PASS','allPagesRendered':True})
(p/'PRINT_CHECKS.json').write_text(json.dumps(records,indent=2)+'\n')
print(json.dumps(records,indent=2))
