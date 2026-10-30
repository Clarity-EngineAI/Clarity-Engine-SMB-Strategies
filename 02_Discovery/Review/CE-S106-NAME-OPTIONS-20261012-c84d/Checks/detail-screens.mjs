import {chromium} from '/Users/admin/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright/index.mjs';
import {fileURLToPath,pathToFileURL} from 'node:url';
const dir=fileURLToPath(new URL('./',import.meta.url));
const browser=await chromium.launch({headless:true,executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'});
try{
const page=await browser.newPage({viewport:{width:1280,height:950}});
await page.goto(pathToFileURL(dir+'standard-edited.html').href);await page.locator('details').evaluateAll(es=>es.forEach(e=>e.open=true));
for(const id of ['CE-PERM-PERSON','CE-OWNER-03'])await page.locator('[data-row="'+id+'"]').screenshot({path:dir+id+'-detail.png'});
await page.goto(pathToFileURL(dir+'boost-edited.html').href);await page.locator('#check-answers').click();await page.locator('#answer-reviewer').locator('..').screenshot({path:dir+'boost-reviewer-detail.png'});
await page.locator('#answer-reviewer').focus();await page.keyboard.press('Tab');if(await page.locator('#answer-reviewNotes').evaluate(e=>e===document.activeElement)!==true)throw Error('Reviewer does not tab directly to corrections');
}catch(e){throw e;}finally{await browser.close();}
