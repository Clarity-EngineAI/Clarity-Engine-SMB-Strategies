# Side-by-side comparison: reference screenshots (left, from bn-measure.js) against ours (right, from site-check.js).
# Usage: python3 site-compare.py <scratchpad> with <scratchpad>/bn and <scratchpad>/ours filled. Output: <scratchpad>/cmp/.
import sys
from PIL import Image
S=sys.argv[1]
def sbs(theirs, ours, tag, step=1400, scale=2):
    a=Image.open(f'{S}/bn/{theirs}').convert('RGB'); b=Image.open(f'{S}/ours/{ours}').convert('RGB')
    w=a.width; H=max(a.height,b.height); i=0
    for y in range(0,H,step):
        c=Image.new('RGB',(w*2+20,step),'red')
        c.paste(a.crop((0,y,w,y+step)),(0,0)); c.paste(b.crop((0,y,w,y+step)),(w+20,0))
        c.resize(((w*2+20)//scale,step//scale)).save(f'{S}/cmp/{tag}-{i}.png'); i+=1
    print(tag,i)
import os; os.makedirs(f'{S}/cmp',exist_ok=True)
sbs('home-1440.png','index-1440.png','home1440',1000,2)
sbs('makesense-1440.png','business-assessment-1440.png','as1440',1000,2)
sbs('home-390.png','index-390.png','home390',1300,1)
sbs('makesense-390.png','business-assessment-390.png','as390',1300,1)
