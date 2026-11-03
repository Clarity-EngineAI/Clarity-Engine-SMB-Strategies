// Exact canvas mapping extracted from SOURCE_RENDER_RECIPE.js; no per-photo adjustments.
const rgb=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16));
const mix=(a,b,t)=>a.map((v,i)=>v+(b[i]-v)*t);
const colours=['#16374C','#396B88','#76B1CC','#B8D8E4','#F2C49C','#FFE4CB','#FFFFFF'];
const gamma=.85;
function ramp(cols,y){const t=Math.max(0,Math.min(1,y))*(cols.length-1),i=Math.min(Math.floor(t),cols.length-2);return mix(cols[i],cols[i+1],t-i)}
async function renderSource(src){const im=new Image();im.src=src;await im.decode();const canvas=document.createElement('canvas');canvas.width=im.naturalWidth;canvas.height=im.naturalHeight;const ctx=canvas.getContext('2d',{willReadFrequently:true});ctx.drawImage(im,0,0);const original=ctx.getImageData(0,0,canvas.width,canvas.height);const data=original.data;const cols=colours.map(rgb);for(let i=0;i<data.length;i+=4){const y=(.2126*data[i]+.7152*data[i+1]+.0722*data[i+2])/255;const c=ramp(cols,Math.pow(y,gamma));data[i]=c[0];data[i+1]=c[1];data[i+2]=c[2]}ctx.putImageData(original,0,0);return {width:canvas.width,height:canvas.height,png:canvas.toDataURL('image/png').split(',')[1]};}
