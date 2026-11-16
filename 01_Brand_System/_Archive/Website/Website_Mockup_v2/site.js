'use strict';
const parts = {
 knowledge: ['01 / BUSINESS CONTEXT', 'Less explaining. More relevant drafts.', 'We organise the business information AI is allowed to use, so you have a starting point that reflects your services, voice and way of working.'],
 instructions: ['02 / BUSINESS SETUP', 'A clearer way to ask for useful work.', 'We turn the agreed tasks into clear instructions and reusable prompts. Your team has a starting point to follow, with boundaries on what AI should use or do.'],
 training: ['03 / PRACTICAL TRAINING', 'People who can use it, check it and improve it.', 'Your team practises with familiar tasks, learns how to check the result and gets a personalised guide to refer to when they need a reminder.'],
 improvement: ['04 / ONGOING REFINEMENT', 'Build on the work that proves useful.', 'We review what is helping, adjust what is not and identify sensible next steps. The scope and support arrangements are agreed with you.']
};
const tasks = {
 email: {title:'A reply that sounds like your business.', inputTitle:'The facts, in your words.', input:'Customer asks if we can meet Tuesday. We can do 10 am. Need their site address. Keep it friendly and short.', context:'your business’s tone and instructions to use only the facts supplied.', outputTitle:'A clear draft to work from.', output:'Hi Sam, Tuesday at 10 am works for us. Could you send through the site address? Thanks, Alex', check:'Check the name, time and availability before sending.', value:'Spend less effort turning rough notes into a clear reply. Keep your attention on the customer.'},
 document: {title:'Get past the blank page.', inputTitle:'A few notes and a clear purpose.', input:'Make a short site-visit checklist. Include the address, access, customer priorities, photos with permission and any questions to follow up.', context:'a repeatable document structure and the writing style you have agreed.', outputTitle:'A first draft you can refine.', output:'SITE-VISIT CHECKLIST\n1. Confirm the address and access.\n2. Ask what matters most to the customer.\n3. Get permission before taking photos.\n4. Note questions to follow up.', check:'Check that the list fits the job. Add any required safety and business checks before using it.', value:'Start from a useful structure instead of an empty page. Reuse it once you have checked it.'},
 knowledge: {title:'A starting answer, with a source to check.', inputTitle:'A question and an approved source.', input:'Question: What should I check before taking site photos?\nSupplied team note: Ask the customer for permission before taking photos. Keep private papers out of the shot.', context:'the team note you have approved for this task, with an instruction to flag missing information.', outputTitle:'A short answer grounded in the note.', output:'Ask the customer for permission first. Keep private papers out of the photo.\nSource to check: the supplied team note.\nThe note does not say where to store the photos. Ask the owner.', check:'Read the source and check that it is current. Confirm any missing instructions with the owner.', value:'Make business knowledge easier to use, with the source and unanswered questions still visible.'}
};
const starts = {
 new:['START SMALL','You don’t need to know what to ask for.','We start with your business and the work you do. Then we explain the tools, choose a useful first task together and practise at your pace.'],
 trying:['MAKE IT MORE USEFUL','Bring more consistency to the work.','If people are getting different results or repeating the same instructions, we review your current use and build clearer starting points for agreed tasks.'],
 next:['BUILD ON WHAT WORKS','Choose the next step for a reason.','We review what your team can already use confidently. Then we explore useful templates or tool connections, with permissions and checks agreed before changes.']
};
const steps = [
 {title:'Start with the work, people and information.', description:'We learn how your business runs, what you already use and what needs protecting. Then we look for slow, repeated or frustrating work where AI could help.', action:'Talk with you, review the starting point and agree a suitable first task.', get:'A clear starting plan, with priorities, boundaries and questions to resolve.', inputs:['Your business','Your people','Your tools','Information to protect'], diagramAction:'Understand together', result:'A clear starting plan', caption:'Choose a useful first task before making changes.'},
 {title:'Give AI a useful business starting point.', description:'We organise the information AI may use and create instructions for the agreed tasks. We check access and permissions, then check the setup with suitable examples.', action:'Build and check the agreed business context, instructions and reusable prompts.', get:'A business-specific setup to practise with, plus a record of its boundaries.', inputs:['Agreed tasks','Approved information','Your business voice','Access & permissions'], diagramAction:'Build and check', result:'A setup to practise with', caption:'Check the agreed setup before relying on it.'},
 {title:'Learn by doing the work you recognise.', description:'We guide your team through familiar tasks. People practise asking, checking and correcting, with clear steps they can find again later.', action:'Teach the task, practise together and check what the person can do independently.', get:'Practical experience and a personalised guide to the tasks you learned.', inputs:['Familiar tasks','Guided practice','Checking the result','Questions & feedback'], diagramAction:'Practise and check', result:'Skills + a personal guide', caption:'Check understanding before handing the task over.'},
 {title:'Keep what helps. Improve what gets in the way.', description:'We review how the setup is being used, adjust the parts that need work and choose sensible next steps. Ongoing work follows the scope agreed with you.', action:'Review feedback and task results, then agree what to refine or try next.', get:'An updated setup and clear next priorities, with people still making the important decisions.', inputs:['Team feedback','Task results','Changed information','New priorities'], diagramAction:'Review and refine', result:'A useful next step', caption:'Agree the next change before expanding the work.'}
];
const setText = (id, value) => { document.getElementById(id).textContent = value; };
const setPressed = (selector, active) => document.querySelectorAll(selector).forEach(button => button.setAttribute('aria-pressed', String(button === active)));
document.querySelectorAll('[data-part]').forEach(button => button.addEventListener('click', () => {
 setPressed('[data-part]',button); const part=parts[button.dataset.part];
 ['part-index','part-title','part-copy'].forEach((id,i)=>setText(id,part[i]));
}));
document.querySelectorAll('[data-task]').forEach(button => button.addEventListener('click', () => {
 setPressed('[data-task]',button); const task=tasks[button.dataset.task];
 Object.entries({'task-title':task.title,'input-title':task.inputTitle,'input-copy':task.input,'output-title':task.outputTitle,'output-copy':task.output,'check-copy':task.check,'value-copy':task.value}).forEach(([id,value])=>setText(id,value));
 const context=document.getElementById('context-copy');const label=document.createElement('strong');label.textContent='Your setup adds: ';context.replaceChildren(label,document.createTextNode(task.context));
}));
document.querySelectorAll('[data-start]').forEach(button => button.addEventListener('click', () => {
 setPressed('[data-start]',button); const start=starts[button.dataset.start];
 ['start-label','start-title','start-copy'].forEach((id,i)=>setText(id,start[i]));
}));
let currentStep=0;
const showStep = index => {
 currentStep=index; const step=steps[index];const button=document.querySelector(`[data-step="${index}"]`);setPressed('[data-step]',button);
 Object.entries({'process-count':`STEP ${String(index+1).padStart(2,'0')} / 04`,'process-title-detail':step.title,'process-description':step.description,'process-do':step.action,'process-get':step.get,'step-action':step.diagramAction,'step-result':step.result,'step-caption':step.caption}).forEach(([id,value])=>setText(id,value));
 const inputs=document.getElementById('step-inputs');inputs.replaceChildren(...step.inputs.map(text=>{const span=document.createElement('span');span.textContent=text;return span;}));
 setText('next-step',index===3?'Back to step 1':'Next step');
};
document.querySelectorAll('[data-step]').forEach(button=>button.addEventListener('click',()=>showStep(Number(button.dataset.step))));
document.getElementById('next-step').addEventListener('click',()=>showStep((currentStep+1)%steps.length));
const dialog=document.getElementById('contact-dialog');let contactTrigger;
document.querySelectorAll('[data-contact]').forEach(button=>button.addEventListener('click',()=>{contactTrigger=button;dialog.showModal();}));
dialog.querySelectorAll('.close').forEach(button=>button.addEventListener('click',()=>dialog.close()));
dialog.addEventListener('close',()=>{if(contactTrigger)contactTrigger.focus();});
// Keep keyboard focus inside the contact preview while it is open.
dialog.addEventListener('keydown',event=>{
 if(event.key!=='Tab')return;
 const buttons=[...dialog.querySelectorAll('button')];const first=buttons[0],last=buttons[buttons.length-1];
 if(event.shiftKey&&document.activeElement===first){event.preventDefault();last.focus();}
 else if(!event.shiftKey&&document.activeElement===last){event.preventDefault();first.focus();}
});
