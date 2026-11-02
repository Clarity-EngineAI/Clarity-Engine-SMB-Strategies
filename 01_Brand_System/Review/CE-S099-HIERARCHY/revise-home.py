from pathlib import Path
import re
site=Path('01_Brand_System/Website_Mockup_v8');p=site/'index.html';s=p.read_text()
s=re.sub(r'<span class="chapter-symbol".*?</span>','',s)
s=re.sub(r'<span class="scene-index".*?</span>','',s)
s=re.sub(r'<span class="scene-cross".*?</span>\s*','',s)
s=re.sub(r'<span class="hero-location".*?</span>','',s)
s=re.sub(r'<p class="task-footnote".*?</p>','',s)
s=re.sub(r'<span class="before-arrow".*?</span>','',s)
s=s.replace('See what a clearer start looks like','Choose a familiar task')
s=s.replace('<h2 id="create-heading">Your business.<br>In the brief.</h2>','<h2 id="create-heading">Your business. In the brief.</h2>')
s=s.replace('The repeated reply. The meeting notes. The steps only one person knows.','Find one repeated task worth improving.')
s=s.replace('<span aria-hidden="true">↗</span></button>','</button>')
s=re.sub(r'(<div class="task-before">.*?</div>)',lambda m:m.group().replace('<br>',' '),s)
s=re.sub(r'<a class="closing-arrow".*?</a>','',s)
s=s.replace('<span>People. Business. AI.</span>','')
# Process links serve navigation without four decorative arrows.
start=s.index('<nav class="story-index"');end=s.index('</nav>',start)
s=s[:start]+re.sub(r'\s*<span aria-hidden="true">↗</span>','',s[start:end])+s[end:]
p.write_text(s)
p=site/'experience.js';s=p.read_text().replace("narrow.matches ? 'horizontal' : 'vertical'","'horizontal'");p.write_text(s)
# Apply the exact footer removal to the current site only, preserving prior versions.
phrase='Independent consultancy. Provider names and logos belong to their owners. No affiliation or endorsement implied.'
changed=[]
for p in site.rglob('*.html'):
 s=p.read_text()
 if phrase in s:
  s=s.replace('<span>'+phrase+'</span>','').replace(phrase,'');p.write_text(s);changed.append(str(p.relative_to(site)))
print('Footer sentence removed from',len(changed),'current-site pages.')
