/* Neutral acceptance checks for the actual ordinary save and dirty handlers. */
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const src=fs.readFileSync(process.argv[2]||__dirname+'/web/app.js','utf8');
function harness(){
 const requests=[],messages=[];
 const c=vm.createContext({record:{schema:'ce-managed-1',revision:1,answers:{a:{state:'answered',value:'First draft'},b:{state:'answered',value:'Second field'}},people:[{id:'p1',name:'Reviewer'}]},session:{fields:[{id:'a'},{id:'b'}]},shared:null,assignmentDraft:null,saving:false,dirty:true,managedEditVersion:0,replaceInstructionTarget:false,instructionChecked:new Set(),clone:structuredClone,document:{getElementById(){return null},querySelector(){return null}},updateSaveState(){},acceptedTerms:()=>true,announce(m){messages.push(m)},render(){},showValidationIssues(){},api:(_,body)=>new Promise((resolve,reject)=>requests.push({body:structuredClone(body),resolve,reject}))});
 vm.runInContext(src.slice(src.indexOf('  function markDirty(){'),src.indexOf('  function admin(){'))+src.slice(src.indexOf('  async function save(){'),src.indexOf('  function helpLink(){')),c);
 const edit=fn=>{fn(c.record);c.markDirty()};
 const finish=index=>requests[index].resolve({record:{...structuredClone(requests[index].body.record),revision:requests[index].body.revision+1},message:'Saved'});
 return {c,requests,messages,edit,finish};
}
let count=0;async function check(name,fn){await fn();console.log('PASS '+name);count++}
(async()=>{
 await check('unchanged draft accepts confirmed revision',async()=>{const h=harness(),p=h.c.save();h.finish(0);await p;assert.equal(h.c.dirty,false);assert.equal(h.c.record.revision,2)});
 for(const [name,change,read] of [
  ['same field',r=>r.answers.a.value='Latest words',r=>r.answers.a.value],
  ['other field',r=>r.answers.b.value='Latest words',r=>r.answers.b.value],
  ['clear',r=>{r.answers.a.value='';r.answers.a.state='unanswered'},r=>r.answers.a.value],
  ['repeated row',r=>r.people[0].name='Latest words',r=>r.people[0].name],
  ['added row',r=>r.people.push({id:'p2',name:'Latest words'}),r=>r.people[1].name],
  ['status',r=>r.answers.a.state='deferred',r=>r.answers.a.state],
 ])await check('later '+name+' survives and persists on second save',async()=>{const h=harness(),p=h.c.save();h.edit(change);const expected=read(h.c.record);h.finish(0);await p;assert.equal(read(h.c.record),expected);assert.equal(h.c.dirty,true);assert.equal(h.c.record.revision,2);assert.match(h.messages.at(-1),/newer changes are still unsaved/);const p2=h.c.save();assert.equal(h.requests[1].body.revision,2);assert.equal(read(h.requests[1].body.record),expected);h.finish(1);await p2;assert.equal(h.c.dirty,false);assert.equal(read(h.c.record),expected)});
 await check('wire snapshot stays unchanged; parallel request is held',async()=>{const h=harness(),p=h.c.save();h.edit(r=>r.answers.a.value='Later');await h.c.save();assert.equal(h.requests.length,1);assert.equal(h.requests[0].body.record.answers.a.value,'First draft');h.finish(0);await p});
 await check('edits returning to original text remain conservatively unsaved',async()=>{const h=harness(),p=h.c.save();h.edit(r=>r.answers.a.value='Temporary');h.edit(r=>r.answers.a.value='First draft');h.finish(0);await p;assert.equal(h.c.dirty,true)});
 for(const [name,error] of [['offline',{network:true}],['timeout',{}],['conflict',{status:409}],['rejected',{status:403}]])await check(name+' retains latest draft and original revision',async()=>{const h=harness(),p=h.c.save();h.edit(r=>r.answers.a.value='Keep this');h.requests[0].reject(Object.assign(new Error(name),error));await p;assert.equal(h.c.record.answers.a.value,'Keep this');assert.equal(h.c.record.revision,1);assert.equal(h.c.dirty,true);assert.equal(h.c.managedSaveError,name==='offline'?'Offline':'Save failed');assert.equal(h.c.saving,false)});
 await check('new target typing during first save retains replacement intent',async()=>{const h=harness();h.c.record.instruction_setup={target:{project:'First project'}};const p=h.c.save();h.edit(r=>r.instruction_setup.target.project='Later project');h.finish(0);await p;assert.equal(h.c.instructionSavedTarget.project,'First project');assert.equal(h.c.record.instruction_setup.target.project,'Later project');assert.equal(h.c.replaceInstructionTarget,true)});
 // F3 (S303 owner trial): saving own answers must not leave an unfinished view setup on the old version.
 await check('own save moves an unfinished view setup to the saved version',async()=>{const h=harness();h.c.assignmentDraft={sourceRevision:1,phase:'conflict',message:'Saved answers changed.',busy:false,retry:null};const p=h.c.save();h.finish(0);await p;assert.equal(h.c.assignmentDraft.sourceRevision,2);assert.equal(h.c.assignmentDraft.phase,'unsaved')});
 await check('an unconfirmed view request keeps its own version',async()=>{const h=harness();const retry={source_revision:1};h.c.assignmentDraft={sourceRevision:1,phase:'failed',message:'',busy:false,retry};const p=h.c.save();h.finish(0);await p;assert.equal(h.c.assignmentDraft.sourceRevision,1);assert.equal(h.c.assignmentDraft.retry.source_revision,1)});
 console.log(count+' save concurrency checks passed');
})().catch(e=>{console.error(e);process.exitCode=1});
