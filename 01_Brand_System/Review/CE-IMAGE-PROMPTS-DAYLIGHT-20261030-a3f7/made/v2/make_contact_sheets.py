from pathlib import Path
from PIL import Image,ImageDraw,ImageOps
import math
p=Path(__file__).resolve().parent
photos=sorted(p.glob('[0-9][0-9]-*.png'))
def sheet(paths,name):
 w=1600;cellw=400;cellh=330;can=Image.new('RGB',(w,math.ceil(len(paths)/4)*cellh),'#ffffff');d=ImageDraw.Draw(can)
 for i,x in enumerate(paths):
  im=Image.open(x).convert('RGB');im.thumbnail((388,295));xx=(i%4)*cellw;yy=(i//4)*cellh;can.paste(im,(xx+(388-im.width)//2,yy));d.text((xx+5,yy+300),x.stem,fill='#051c1f')
 can.save(p/name)
sheet(photos,'CONTACT_SHEET.png')
sheet(list((p/'_references').glob('*.webp'))+photos,'CONTACT_SHEET_WITH_OLD.png')
(p/'_crop_checks').mkdir(exist_ok=True)
for x in photos:
 if x.name[:2]in ['02','03','10']:
  im=Image.open(x);h=round(im.width/2.8);y=(im.height-h)//2;im.crop((0,y,im.width,y+h)).save(p/'_crop_checks'/(x.stem+'-central.png')); pos={'02':.68,'03':.45,'10':.5}[x.name[:2]]; y=round((im.height-h)*pos); im.crop((0,y,im.width,y+h)).save(p/'_crop_checks'/x.name)
print('Contact sheets and available central 2.8:1 crops saved.')
