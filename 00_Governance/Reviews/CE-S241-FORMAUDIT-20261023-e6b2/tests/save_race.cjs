// Deterministic production-handler check. No browser or application edits.
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const src=fs.readFileSync(process.argv[2],'utf8');
let respond,wire,rendered;
const c=vm.createContext({record:{schema:'ce-managed-1',revision:1,answers:{'business.base':{state:'answered',value:'Before save'}}},shared:null,saving:false,dirty:true,replaceInstructionTarget:false,clone:structuredClone,api:async(_,body)=>{wire=structuredClone(body);return new Promise(r=>respond=r)},updateSaveState(){},acceptedTerms:()=>true,announce(){},render(){rendered=structuredClone(c.record)}});
vm.runInContext(src.slice(src.indexOf('  async function save(){'),src.indexOf('  function helpLink(){')),c);
(async()=>{const pending=c.save();c.record.answers['business.base'].value='Typed while saving';c.dirty=true;respond({record:{...wire.record,revision:2},message:'Saved'});await pending;
const result={sent:wire.record.answers['business.base'].value,newerTyped:'Typed while saving',visible:c.record.answers['business.base'].value,dirty:c.dirty,rendered:rendered.answers['business.base'].value};
assert.equal(result.visible,'Before save');assert.equal(result.dirty,false);console.log(JSON.stringify({confirmedDataLoss:true,...result},null,2));})();
