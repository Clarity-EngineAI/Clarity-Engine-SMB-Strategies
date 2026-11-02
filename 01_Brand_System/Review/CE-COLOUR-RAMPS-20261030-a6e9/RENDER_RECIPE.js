/* Code-native photographic filters, based on the successful ramps2.html canvas method.
   No synthesis, masks, crops, shapes or generated people. */
const rgb=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16));
const mix=(a,b,t)=>a.map((v,i)=>v+(b[i]-v)*t);
const website=[['White','#FFFFFF'],['Tidal ink','#051C1F'],['Kōwhai','#FCBB20'],['Tide','#005860'],['Slate','#445D60']];
const recipes=[
 {id:'blue',name:'Blue and apricot',colours:['#16374C','#396B88','#76B1CC','#B8D8E4','#F2C49C','#FFE4CB','#FFFFFF'],gamma:.85,description:'Clear blue shadows, apricot light and white highlights. The strongest link to Kōwhai without turning the whole photograph gold.',tradeoff:'The blue is most noticeable in dark clothing. Faces take on a gentle warm cast.'},
 {id:'leaf',name:'Leaf and citron',colours:['#243E35','#4F7958','#8EB17A','#C7D995','#E5EDB3','#F4F7D9','#FFFFFF'],gamma:.78,description:'Green shadows open into fresh leaf, light citron and white. The brightest option, with a different feel from the blue photograph.',tradeoff:'Skin becomes yellow-green. Best as a supporting image rather than the only treatment across the site.'},
 {id:'rose',name:'Rose and peach',colours:['#3B3044','#7E637C','#B693A6','#DEB9BF','#F2D2C2','#FFE9DC','#FFFFFF'],gamma:.86,description:'Muted plum shadows, rose middle tones and peach light. A warmer alternative with no teal or gold in the colour ramp.',tradeoff:'The softer contrast makes dark clothing less distinct. Use at a size where faces stay easy to read.'}
];
const reference={id:'reference',name:'Full Kōwhai ramp',colours:['#051C1F','#051C1F','#005860','#445D60','#E5A700','#FCBB20','#FFFFFF'],gamma:1};
const natural={id:'natural',name:'Original photograph'};
const sources={team:'../../Website_v8_1_TypeUI_Working_Copy/assets/team-learning.webp',solo:'../../Website_v8_1_TypeUI_Working_Copy/assets/business-work.webp'};
function swatches(el){el.innerHTML=website.map(([n,c])=>`<span class="colour"><i style="background:${c}"></i>${n}</span>`).join('')}
document.querySelectorAll('.website-colours').forEach(swatches);
function ramp(cols,y){const t=Math.max(0,Math.min(1,y))*(cols.length-1),i=Math.min(Math.floor(t),cols.length-2);return mix(cols[i],cols[i+1],t-i)}
async function makeFigure(recipe,source){
 const im=new Image();im.src=sources[source];await im.decode();
 const canvas=document.createElement('canvas');canvas.width=im.naturalWidth;canvas.height=im.naturalHeight;canvas.setAttribute('role','img');canvas.setAttribute('aria-label',`${recipe.name}: ${source==='team'?'two people learning at a laptop, both faces visible':'a person working at a desk, face visible'}`);
 const ctx=canvas.getContext('2d',{willReadFrequently:true});ctx.drawImage(im,0,0);const original=ctx.getImageData(0,0,canvas.width,canvas.height);const data=original.data;
 if(recipe.colours){const cols=recipe.colours.map(rgb);for(let i=0;i<data.length;i+=4){const y=(.2126*data[i]+.7152*data[i+1]+.0722*data[i+2])/255;const c=ramp(cols,Math.pow(y,recipe.gamma));data[i]=c[0];data[i+1]=c[1];data[i+2]=c[2]}ctx.putImageData(original,0,0)}
 const fig=document.createElement('figure');fig.append(canvas);const caption=document.createElement('figcaption');caption.innerHTML=`<strong>${recipe.name}</strong>`;fig.append(caption);
 const link=document.createElement('a');link.className='download';link.textContent='Save full-size PNG';link.download=`clarity-engine-${source}-${recipe.id}.png`;link.href=canvas.toDataURL('image/png');fig.append(link);return fig;
}
async function start(){
 for(const r of [natural,reference])document.querySelector('#baselines').append(await makeFigure(r,'team'));
 for(const r of recipes){const row=document.createElement('article');row.className='experiment';row.append(await makeFigure(r,'team'));const copy=document.createElement('div');copy.innerHTML=`<h3>${r.name}</h3><div class="ramp-strip" aria-label="Photograph colour ramp">${r.colours.map(c=>`<i style="background:${c}" title="${c}"></i>`).join('')}</div><p class="description">${r.description}</p><p>${r.tradeoff}</p><div class="website-colours" aria-label="Existing website colours"></div>`;swatches(copy.querySelector('.website-colours'));row.append(copy);document.querySelector('#experiments').append(row)}
 for(const r of recipes.slice(0,2))document.querySelector('#transfer').append(await makeFigure(r,'solo'));
 for(const r of [natural,reference])document.querySelector('#second-baselines').append(await makeFigure(r,'solo'));
 const site=document.querySelector('#site-image');site.append(await makeFigure(recipes[0],'team'));
 document.querySelectorAll('[data-choice]').forEach(b=>b.addEventListener('click',async()=>{document.querySelectorAll('[data-choice]').forEach(x=>x.setAttribute('aria-pressed',String(x===b)));site.replaceChildren(await makeFigure(recipes.find(r=>r.id===b.dataset.choice),'team'))}));
 document.documentElement.dataset.ready='true';
}
start().catch(e=>{const p=document.createElement('p');p.textContent='The photographs could not load. Open this page from the local review server.';document.querySelector('header').append(p);console.error(e)});
