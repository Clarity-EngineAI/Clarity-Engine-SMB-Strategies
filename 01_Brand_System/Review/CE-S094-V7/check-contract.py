from pathlib import Path
import json
r=Path(__file__).resolve().parent;j=json.loads((r/'BROWSER_CHECKS.json').read_text());checks=[]
def eq(label,actual,expected,tolerance=.08):checks.append({'label':label,'actual':actual,'expected':expected,'passed':abs(actual-expected)<=tolerance})
for c in j['matched']:
 w=c['width'];roles=c['roles'];cards=[x for x in roles if x['tag']=='H3'];cardp=[x for x in roles if x['tag']=='P' and x['class']==''][1:5];hero=roles[0];button=next(x for x in roles if x['tag']=='A');prompt=next(x for x in roles if x['class']=='how-label');overview=next(x for x in roles if x['class']=='overview-copy')
 # Select card descriptions as the paragraph immediately following each H3.
 cardp=[roles[i+1] for i,x in enumerate(roles) if x['tag']=='H3']
 target={1440:(19.44,25.272,16.2,22.68,64.8,25.92,36.288,19.44,27.216),768:(20,26,20,28,80,28,39.2,16,22.4),390:(18,24.3,18,25.2,64,24,28.8,16,22.4)}[w]
 for i,(h,p) in enumerate(zip(cards,cardp)):
  for name,value,wanted in [('heading size',h['size'],target[0]),('heading line height',h['lineHeight'],target[1]),('body size',p['size'],target[2]),('body line height',p['lineHeight'],target[3]),('pill height',h['height'],target[4])]:eq(f'{w} card {i+1} {name}',value,wanted)
 eq(f'{w} button size',button['size'],16);eq(f'{w} button line height',button['lineHeight'],16)
 padding={1440:[19.44,25.92,19.44,25.92],768:[24,32,24,32],390:[22.4,25.6,22.4,25.6]}[w]
 for i,v in enumerate(button['padding']):eq(f'{w} button padding {i}',float(v[:-2]),padding[i])
 eq(f'{w} prompt size',prompt['size'],target[5]);eq(f'{w} prompt line height',prompt['lineHeight'],target[6]);eq(f'{w} overview copy size',overview['size'],target[7]);eq(f'{w} overview copy line height',overview['lineHeight'],target[8])
for c in j['checks']:
 for role in c['roles']:
  s=role['styles'];checks.append({'label':f"{c['width']} {role['selector']} native width and variation",'passed':s['stretch']=='100%' and s['variation']=='normal' and s['synthesis']=='none'})
  if role['selector'] not in ['.brand']:checks.append({'label':f"{c['width']} {role['selector']} normal spacing",'passed':s['spacing']=='normal'})
for a,b in [(479,480),(767,768),(991,992)]:
 sizes={c['width']:float(c['roles'][0]['styles']['size'][:-2]) for c in j['checks']};checks.append({'label':f'Hero size continuity {a}/{b}','difference':sizes[b]-sizes[a],'passed':abs(sizes[b]-sizes[a])<.1})
result={'checks':len(checks),'failures':[c for c in checks if not c['passed']],'results':checks};(r/'CORRECTION_CHECKS.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({'checks':len(checks),'failures':result['failures']}));assert not result['failures']
