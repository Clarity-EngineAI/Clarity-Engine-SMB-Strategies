/* Exercise the production question handlers without a browser or client records. */
const fs = require('node:fs');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const source = fs.readFileSync(process.argv[2] || __dirname + '/web/app.js', 'utf8');
class Element {
  constructor(tag, text, cls) {
    this.tagName = tag; this.textContent = text; this.children = []; this.events = {};
    this.value = ''; this.selectedIndex = 0;
    this.classList = {contains: name => cls === name};
  }
  append(...children) { this.children.push(...children); }
  prepend(...children) { this.children.unshift(...children); }
  setAttribute() {}
  addEventListener(name, fn) { (this.events[name] ||= []).push(fn); }
  fire(name) { for (const fn of this.events[name] || []) fn({target: this}); }
  querySelectorAll(selector) {
    return this.children.flatMap(child => [child, ...child.querySelectorAll('*')])
      .filter(child => selector === '*' || selector === 'input:checked' && child.tagName === 'input' && child.checked);
  }
}
const context = vm.createContext({
  E: (tag, text, cls) => new Element(tag, text, cls),
  record: {answers: {}}, states: [['unanswered','Unanswered'],['answered','Answer provided'],['unknown',"I don't know yet"],['declined','Prefer not to answer'],['deferred','Leave for later'],['conflict','Conflicting answers']],
  session: {fields: []}, admin: () => false, shared: null,
  answer(id) { return context.record.answers[id] ?? {state: 'unanswered', value: ''}; },
  markDirty() { context.dirty = true; }, render() { context.renders++; },
  addSaveFeedback() {}, dirty: false, renders: 0,
});
vm.runInContext(source.match(/const textInput = .*?;\n/)[0] +
  source.slice(source.indexOf('  function select('), source.indexOf('  function availableSections(')), context);
const question = spec => context.question(spec);
const find = (box, id) => box.querySelectorAll('*').find(child => child.id === id);
let passed = 0;
function check(name, fn) { context.record.answers = {}; fn(); passed++; console.log('PASS ' + name); }
for (const [id, initial, value] of [
  ['business.service_areas', undefined, 'Wellington region\nOnline across New Zealand'],
  ['business.base', {state:'answered',value:'Earlier town'}, 'New town'],
]) {
  check(id + ': typing updates status; selecting status keeps latest text', () => {
    if (initial) context.record.answers[id] = {...initial};
    const spec = {id, type:'text', label:'Neutral question'};
    const box = question(spec), key = 'question-' + id.replace(/[^\w-]/g, '-');
    const input = find(box,key), status = find(box,key+'-state');
    input.value = value; input.fire('input');
    const displayedStatus = status.value;
    status.value = 'answered'; status.fire('change');
    assert.equal(context.record.answers[id].value, value);
    assert.equal(displayedStatus, 'answered');
    assert.equal(find(question(spec),key).value, value);
  });
}
for (const state of ['unknown','declined','deferred','conflict']) {
  check('Changing to ' + state + ' retains current non-consent text', () => {
    const id = 'business.service_areas'; context.record.answers[id] = {state:'answered',value:'Earlier'};
    const box = question({id,type:'text',label:'Neutral question'});
    find(box,'question-business-service_areas').value = 'Latest explanation';
    find(box,'question-business-service_areas').fire('input');
    const status = find(box,'question-business-service_areas-state'); status.value = state; status.fire('change');
    assert.equal(context.record.answers[id].state,state);
    assert.equal(context.record.answers[id].value,'Latest explanation');
  });
}
check('Clearing text also clears Answer provided in the visible status', () => {
  const id = 'business.base'; context.record.answers[id] = {state:'answered',value:'Earlier'};
  const box = question({id,type:'text',label:'Neutral question'});
  const input = find(box,'question-business-base'); input.value = ''; input.fire('input');
  assert.equal(find(box,'question-business-base-state').value,'unanswered');
  assert.equal(context.record.answers[id].state,'unanswered');
});
check('Separate answer edit and later rerender retain both typed values', () => {
  const specs = ['business.base','business.service_areas'].map(id=>({id,type:'text',label:'Neutral question'}));
  const boxes = specs.map(question);
  specs.forEach((spec,i)=>{const input=find(boxes[i],'question-'+spec.id.replace(/[^\w-]/g,'-'));input.value='Latest '+i;input.fire('input');});
  const status=find(boxes[1],'question-business-service_areas-state');status.value='answered';status.fire('change');
  specs.forEach((spec,i)=>assert.equal(find(question(spec),'question-'+spec.id.replace(/[^\w-]/g,'-')).value,'Latest '+i));
});
console.log(passed + ' question retention checks passed');
