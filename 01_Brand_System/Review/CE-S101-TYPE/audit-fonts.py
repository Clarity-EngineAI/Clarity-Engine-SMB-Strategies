from pathlib import Path
import struct,json,hashlib
ROOT=Path('/Users/admin/Downloads/the-pangram-pangram-font/PPF Fonts - v7.8')
OUT=Path(__file__).parent
FAMILIES=['Frama','Neue Montreal v3.0 NEWLY ADDED','Editorial New']
def u16(d,o): return struct.unpack_from('>H',d,o)[0]
def u32(d,o): return struct.unpack_from('>I',d,o)[0]
def inspect(p):
 d=p.read_bytes(); n=u16(d,4); tables={}
 for i in range(n):
  o=12+i*16; tag=d[o:o+4].decode('latin1'); start=u32(d,o+8); length=u32(d,o+12); tables[tag]=d[start:start+length]
 names={}; nt=tables['name']; count=u16(nt,2); base=u16(nt,4)
 for i in range(count):
  platform,enc,lang,nid,length,offset=struct.unpack_from('>6H',nt,6+i*12)
  if nid in [1,2,5,6,16,17] and platform in [0,3]:
   value=nt[base+offset:base+offset+length].decode('utf-16-be',errors='replace'); names[str(nid)]=value
 cmap=tables['cmap']; glyphs={}
 for i in range(u16(cmap,2)):
  off=u32(cmap,4+i*8+4); fmt=u16(cmap,off)
  if fmt==12:
   for j in range(u32(cmap,off+12)):
    s,e,g=struct.unpack_from('>3I',cmap,off+16+j*12)
    for cp in range(s,e+1): glyphs[cp]=g+cp-s
  elif fmt==4:
   seg=u16(cmap,off+6)//2; end=off+14; start=end+seg*2+2; delta=start+seg*2; ranges=delta+seg*2
   for j in range(seg):
    s=u16(cmap,start+j*2); e=u16(cmap,end+j*2); de=u16(cmap,delta+j*2); ro=u16(cmap,ranges+j*2)
    for cp in range(s,e+1):
     if cp==65535: continue
     if ro==0: g=(cp+de)%65536
     else:
      loc=ranges+j*2+ro+(cp-s)*2; g=u16(cmap,loc); g=(g+de)%65536 if g else 0
     if g:glyphs[cp]=g
 features=[]
 for tag in ['GSUB','GPOS']:
  if tag in tables:
   b=tables[tag]; fl=u16(b,6)
   features+= [b[fl+2+j*6:fl+6+j*6].decode('latin1') for j in range(u16(b,fl))]
 os=tables['OS/2']; hmtx=tables['hmtx']; nh=u16(tables['hhea'],34)
 def width(cp): return u16(hmtx,min(glyphs.get(cp,0),nh-1)*4)
 return dict(path=str(p),file=p.name,bytes=len(d),sha256=hashlib.sha256(d).hexdigest(),names=names,weight=u16(os,4),fsType=u16(os,8),missing=[c for c in 'ĀāĒēĪīŌōŪū‘’“”0123456789?!&:;(),.$%/' if not glyphs.get(ord(c))],features=sorted(set(features)),digitWidths=[width(ord(c)) for c in '0123456789'],unitsPerEm=u16(tables['head'],18),variable='fvar' in tables)
files=[p for fam in FAMILIES for p in (ROOT/fam).rglob('*') if p.suffix.lower() in ['.otf','.ttf','.woff2']]
records=[inspect(p) for p in files if p.suffix.lower() in ['.otf','.ttf']]
(OUT/'FONT_AUDIT.json').write_text(json.dumps(dict(root=str(ROOT),inventory=[dict(path=str(p),bytes=p.stat().st_size) for p in files],records=records),indent=2))
protected={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for folder in ['Website_Mockup_v6','Website_Mockup_v7','Website_Mockup_v8','Review/CE-S100-HERO'] for p in (Path('01_Brand_System')/folder).rglob('*') if p.is_file()}
for name in ['01_Brand_System/CE-012_DOCUMENT_STYLE_GUIDE.md','01_Brand_System/CE-012_DOCUMENT_STYLE_PREVIEW.html']:
 p=Path(name); protected[str(p)]=hashlib.sha256(p.read_bytes()).hexdigest()
(OUT/'BASELINE.json').write_text(json.dumps(protected,indent=2))
print(json.dumps(dict(files=len(files),binaries=len(records),protected=len(protected),selected=[dict(file=r['file'],weight=r['weight'],missing=r['missing'],features=r['features'],fsType=r['fsType'],version=r['names'].get('5')) for r in records if r['file'] in ['PPFrama-Regular.otf','PPFrama-Medium.otf','PPFramaText-Regular.otf','PPFramaText-Bold.otf','PPNeueMontreal-Regular.otf','PPNeueMontreal-Medium.otf','PPEditorialNew-Regular.otf']]),indent=2))
