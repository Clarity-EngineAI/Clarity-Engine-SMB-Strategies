import fs from 'node:fs';
import path from 'node:path';
import {pathToFileURL} from 'node:url';
import {createRequire} from 'node:module';
const require=createRequire(import.meta.url);
const {chromium}=require('/Users/admin/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const A=path.resolve('01_Brand_System/Review/CE-S106-DOCSYSTEM-20261012-a91c');
const out=path.join(A,'background/revisions/CE-S107-DOCREFINE-20261012-bb53');
const browser=await chromium.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:true});
const p=await browser.newPage({viewport:{width:1200,height:1200}});
await p.goto(pathToFileURL(path.join(A,'samples/component-catalogue-REVIEW.html')).href);
await p.evaluate(()=>document.fonts.ready);
const link=p.locator('#cat-navigation a[href="report-REVIEW.html#appendix"]');
await p.locator('#cat-navigation').scrollIntoViewIfNeeded();
await link.hover();
const hover=await link.evaluate(e=>({background:getComputedStyle(e).backgroundColor,color:getComputedStyle(e).color,decoration:getComputedStyle(e).textDecorationLine,href:e.getAttribute('href')}));
await p.screenshot({path:path.join(out,'page-07-hover.png')});
await p.mouse.move(0,0);await link.focus();
const focus=await link.evaluate(e=>({background:getComputedStyle(e).backgroundColor,outline:getComputedStyle(e).outlineStyle,width:getComputedStyle(e).outlineWidth}));
await p.screenshot({path:path.join(out,'page-07-focus.png')});
const logo=await p.locator('#cat-opener .brand').evaluate(e=>({background:getComputedStyle(e).backgroundColor,padding:getComputedStyle(e).padding,pageBackground:getComputedStyle(e.closest('.page')).backgroundColor,markWidth:e.querySelector('img').getBoundingClientRect().width,markHeight:e.querySelector('img').getBoundingClientRect().height}));
await p.locator('#cat-opener').screenshot({path:path.join(out,'page-16-screen.png')});
const figures=await p.locator('#cat-images .image-specimen').evaluateAll(es=>es.map(e=>({label:e.querySelector('h3').textContent,columns:getComputedStyle(e).gridTemplateColumns,image:e.querySelector('img').getBoundingClientRect().toJSON(),loaded:e.querySelector('img').complete&&e.querySelector('img').naturalWidth>0,captionBeforeImage:e.querySelector('figcaption')===e.firstElementChild})));
await p.locator('#cat-images').screenshot({path:path.join(out,'page-13-screen.png')});
await p.setViewportSize({width:320,height:900});await p.reload();await p.evaluate(()=>document.fonts.ready);
const mobile=await p.locator('#cat-images').evaluate(e=>({overflow:document.documentElement.scrollWidth>innerWidth+1,columns:[...e.querySelectorAll('.image-specimen')].map(x=>getComputedStyle(x).gridTemplateColumns),labels:[...e.querySelectorAll('h3')].map(x=>getComputedStyle(x).fontSize),illustrationLabelPx:20*e.querySelector('.illustration-specimen img').getBoundingClientRect().width/640,illustrationScrollFocusable:e.querySelector('.illustration-specimen .diagram-wrap').tabIndex===0}));
await p.locator('#cat-images').screenshot({path:path.join(out,'page-13-mobile.png')});
await p.setViewportSize({width:1200,height:1200});await p.emulateMedia({media:'print'});await link.focus();
const print=await link.evaluate(e=>({background:getComputedStyle(e).backgroundColor,visible:e.getBoundingClientRect().width>0}));
const checks=[
 {name:'Page 7 yellow pointer hover',pass:hover.background==='rgb(255, 214, 78)'&&hover.color==='rgb(28, 27, 31)'&&hover.decoration.includes('underline')},
 {name:'Page 7 yellow keyboard focus with visible outline',pass:focus.background==='rgb(255, 214, 78)'&&focus.outline==='solid'&&focus.width==='3px'},
 {name:'Report Appendix target preserved',pass:hover.href==='report-REVIEW.html#appendix'},
 {name:'Page 16 no logo box/padding',pass:logo.background==='rgba(0, 0, 0, 0)'&&logo.padding==='0px'&&logo.pageBackground==='rgb(255, 214, 78)'},
 {name:'Logo retains source proportions',pass:Math.abs(logo.markHeight/logo.markWidth-2048/1987)<.002},
 {name:'Page 13 three aligned readable specimen rows',pass:figures.length===3&&figures.every(f=>f.loaded&&f.captionBeforeImage&&f.image.width>430)},
 {name:'Page 13 mobile reflows without horizontal overflow',pass:!mobile.overflow&&mobile.columns.every(c=>!c.includes(' '))},
 {name:'Mobile illustration retains 15 px labels and a keyboard-scrollable region',pass:mobile.illustrationLabelPx>=15&&mobile.illustrationScrollFocusable},
 {name:'Hover colour is screen-only; print link remains visible',pass:print.background==='rgba(0, 0, 0, 0)'&&print.visible}
];
const result={version:'1.0.1',browser:browser.version(),pass:checks.every(c=>c.pass),checks,hover,focus,logo,figures,mobile,print};
fs.writeFileSync(path.join(out,'BROWSER_CORRECTIONS.json'),JSON.stringify(result,null,2));
await browser.close();console.log(JSON.stringify({pass:result.pass,checks},null,2));
if(!result.pass)process.exitCode=1;
