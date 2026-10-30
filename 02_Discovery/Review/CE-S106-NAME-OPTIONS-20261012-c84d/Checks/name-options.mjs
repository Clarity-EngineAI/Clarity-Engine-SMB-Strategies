import {chromium} from '/Users/admin/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright/index.mjs';
import {readFile,writeFile,mkdir} from 'node:fs/promises';
import {fileURLToPath,pathToFileURL} from 'node:url';
import assert from 'node:assert/strict';
const root=fileURLToPath(new URL('../',import.meta.url));
const dir=root+'Checks/';
const paths={standard:root+'Forms/Standard/START_HERE.html',boost:root+'Forms/BOOST/Owner_Discovery.html',staff:root+'Forms/Staff/START_HERE.html'};
const passed=[],errors=[],requests=[];
let browser,page;
async function launch(){browser=await chromium.launch({headless:true,executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'});page=await browser.newPage({acceptDownloads:true,viewport:{width:1280,height:950}});page.on('dialog',d=>d.accept());page.on('pageerror',e=>errors.push(e.message));page.on('request',r=>{if(/^https?:/.test(r.url()))requests.push(r.url());});}
async function open(path){await page.goto(pathToFileURL(path).href);await page.locator('details').evaluateAll(es=>es.forEach(e=>e.open=true));}
async function save(name){const p=page.waitForEvent('download');await page.locator('#save-draft').click();const path=dir+name;await(await p).saveAs(path);return path;}
async function data(path){return JSON.parse((await readFile(path,'utf8')).match(/<script id="ce-data" type="application\/json">([\s\S]*?)<\/script>/)[1]);}
async function importDraft(path){await page.locator('#open-draft').setInputFiles(path);await page.waitForFunction(()=>document.getElementById('open-draft').value==='');await page.locator('details').evaluateAll(es=>es.forEach(e=>e.open=true));}
function comparable(d){d=structuredClone(d);delete d.savedAt;return d;}
function unknownFor(id){return page.locator('#'+id).locator('..').getByRole('button',{name:/I don.t know/});}
async function layoutAndScreenshot(name){for(const width of [1280,390,320]){await page.setViewportSize({width,height:950});assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),name+' overflow at '+width);await page.locator(name.startsWith('boost')?'#answer-owner':name.startsWith('staff')?'#a-CE-STAFF-01':'#a-CE-PERM-PERSON').scrollIntoViewIfNeeded();await page.screenshot({path:dir+name+'-'+width+'.png'});}await page.setViewportSize({width:1280,height:950});}
try{
await launch();
// Import real downloads made by the earlier renderer, including its inappropriate unknown answers.
await open(root+'Background/originals/standard.html');
await page.locator('#business').fill('Ngā Kōrero & Co');
await page.locator('[data-unknown="CE-PERM-PERSON"]').click();
await page.locator('[data-unknown="CE-OWNER-03"]').click();
await page.locator('#a-CE-PERM-NOTES-0').check();
await page.locator('#a-CE-OWNER-01').fill('Māori artwork; tūī, quotation marks " and apostrophe\'s.');
const oldStandard=await save('standard-earlier.html');
await open(paths.standard);
for(const id of ['CE-PERM-PERSON','CE-OWNER-03'])assert.equal(await page.locator('[data-unknown="'+id+'"]').count(),0);
assert.equal(await page.locator('#business').locator('..').getByRole('button',{name:/I don.t know/}).count(),0);
assert.ok(await page.locator('[data-unknown="CE-OWNER-01"]').count());
await importDraft(oldStandard);
for(const id of ['CE-PERM-PERSON','CE-OWNER-03'])assert.equal(await page.locator('#a-'+id).inputValue(),'I don’t know yet');
const standardSaved=await save('standard-saved.html');assert.deepEqual(comparable(await data(standardSaved)),comparable(await data(oldStandard)));
await browser.close();await launch();await open(standardSaved);
assert.equal(await page.locator('#a-CE-PERM-PERSON').inputValue(),'I don’t know yet');
await page.locator('#a-CE-PERM-PERSON').fill('Aroha Smith');await page.locator('#a-CE-OWNER-03').fill('Owner');
await layoutAndScreenshot('standard');
const standardEdited=await save('standard-edited.html');await open(standardEdited);assert.equal(await page.locator('#a-CE-PERM-PERSON').inputValue(),'Aroha Smith');
await page.locator('#create-review').click();assert.equal(await page.locator('#preview').contentFrame().locator('#reviewer').count(),1);assert.equal(await page.locator('#preview').contentFrame().locator('[data-unknown]').count(),0);
passed.push('Standard: identity shortcuts absent, genuine uncertainty retained, earlier answers imported unchanged, edited names persist after download and browser restart; correction reviewer has no shortcut.');

await open(root+'Background/originals/boost.html');
await page.locator('#answer-notesPermission').selectOption('Yes');await page.locator('#answer-recordPermission').selectOption('No');
for(const id of ['answer-owner','answer-business','answer-permissionPerson'])await unknownFor(id).click();
await page.locator('#answer-businessWork').fill('Ngā kōrero, tūī; punctuation " & apostrophe\'s.');
const oldBoost=await save('boost-earlier.html');
await open(paths.boost);
for(const id of ['answer-owner','answer-business','answer-permissionPerson'])assert.equal(await unknownFor(id).count(),0);
assert.equal(await unknownFor('answer-businessWork').count(),1);
await importDraft(oldBoost);
for(const id of ['answer-owner','answer-business','answer-permissionPerson'])assert.equal(await page.locator('#'+id).inputValue(),"I don't know yet");
const boostSaved=await save('boost-saved.html');assert.deepEqual(comparable(await data(boostSaved)),comparable(await data(oldBoost)));
await browser.close();await launch();await open(boostSaved);
await page.locator('#answer-owner').fill('Kyle Smith');await page.locator('#answer-business').fill('BOOST');await page.locator('#answer-permissionPerson').fill('Kyle Smith');
await layoutAndScreenshot('boost');
await page.locator('[data-section="4"]').click();await page.locator('#add-workflows').click();await page.locator('details').evaluateAll(es=>es.forEach(e=>e.open=true));
const workflowName=page.locator('#list-workflows [data-field="name"]').first();assert.equal(await workflowName.locator('..').getByRole('button',{name:/I don.t know/}).count(),0);await workflowName.fill('Prepare a quote');
await page.locator('[data-section="1"]').click();await page.locator('#add-systems').click();await page.locator('details').evaluateAll(es=>es.forEach(e=>e.open=true));
assert.equal(await page.locator('#list-systems [data-field="owner"]').locator('..').getByRole('button',{name:/I don.t know/}).count(),1);
await page.locator('#check-answers').click();assert.equal(await unknownFor('answer-reviewer').count(),0);assert.equal(await unknownFor('answer-reviewNotes').count(),1);await page.locator('#answer-reviewer').fill('Kyle Smith');
const boostEdited=await save('boost-edited.html');await browser.close();await launch();await open(boostEdited);assert.equal(await page.locator('#answer-owner').inputValue(),'Kyle Smith');await page.locator('#check-answers').click();assert.equal(await page.locator('#answer-reviewer').inputValue(),'Kyle Smith');assert.equal(await unknownFor('answer-reviewer').count(),0);
passed.push('BOOST: business/person/permission/reviewer and workflow-title shortcuts absent; systems account ownership remains unknown-capable; earlier answers preserve exactly through import/save, and corrected names and workflow persist after fresh browser process.');

await open(paths.staff);assert.equal(await page.locator('[data-unknown="CE-NOTES-01"]').count(),0);assert.equal(await page.locator('[data-na="CE-NOTES-01"]').count(),0);assert.equal(await page.locator('[data-unknown="CE-STAFF-01"]').count(),0);assert.equal(await page.locator('[data-na="CE-STAFF-01"]').count(),0);assert.equal(await page.locator('[data-unknown="CE-AI-03"]').count(),1);await page.locator('#a-CE-STAFF-01').fill('Office administrator');await layoutAndScreenshot('staff');
passed.push('Staff: own-role unknown and not-applicable shortcuts absent; uncertainty retained for plan details. Desktop/390px/320px checks and screenshots captured for all three revised forms.');
assert.deepEqual(errors,[]);assert.deepEqual(requests,[]);
await writeFile(dir+'RESULTS.json',JSON.stringify({status:'PASS',browser:await browser.version(),date:'2026-10-12',passed,errors,requests,limits:['Focused correction regression, not a repeat of the full parent questionnaire test','Chrome only; Safari/Firefox and participant trial unverified','Screenshots need separate visual inspection','Shared source versions remain unchanged']},null,2)+'\n');
console.log('PASS',passed.length,'groups');
}catch(e){await writeFile(dir+'RESULTS.json',JSON.stringify({status:'FAIL',passed,error:e.stack,errors,requests},null,2)+'\n');throw e;}finally{await browser?.close();}
