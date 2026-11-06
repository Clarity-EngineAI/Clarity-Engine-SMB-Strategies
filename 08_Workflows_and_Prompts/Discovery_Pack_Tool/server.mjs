// Dependency-free, local-only server. No answer/output files or diagnostic bodies written.
import http from 'node:http';
import {readFile} from 'node:fs/promises';
import {randomBytes} from 'node:crypto';
import {pathToFileURL} from 'node:url';
import {PACK_SCHEMA,RULES,validatePack} from './public/pack.mjs';
const safeError=message=>Object.assign(new Error(message),{public:true});
export function connection(env=process.env){
 const enabled=env.CE_AI_ENABLE==='authorised';
 const ready=enabled&&!!env.OPENAI_API_KEY&&!!env.CE_AI_MODEL;
 return {ready,service:'OpenAI API',model:ready?env.CE_AI_MODEL:'Not selected',fictionalOnly:true,reason:ready?'Fictional testing only. Real-client use is not authorised.':'AI connection unavailable. Brad must approve a connection, model and spending limit first.'};
}
export function validateRequest(body,config,questionIds){
 if(!body||body.confirmation?.allowed!==true||body.confirmation?.fictional!==true||typeof body.confirmation?.person!=='string'||!body.confirmation.person.trim()||body.confirmation.person.length>120||body.confirmation.service!==config.service||body.confirmation.model!==config.model)throw safeError('Confirm fictional data and permission for the named AI service and model.');
 const d=body.data;
 if(!d||typeof d.business!=='string'||d.business.length>160||typeof d.interviewDate!=='string'||!/^\d{4}-\d{2}-\d{2}$/.test(d.interviewDate)||!Array.isArray(d.answers)||!d.answers.length||d.answers.length>800)throw safeError('The checked answers could not be read.');
 const ids=new Set();
 const answers=d.answers.map(a=>{
  const [base,suffix,...rest]=typeof a.id==='string'?a.id.split('--'):[];
  if(!questionIds.has(base)||rest.length||suffix&&(!base.startsWith('CE-AI-')||!/^\d+$/.test(suffix)||Number(suffix)<2||Number(suffix)>61)||ids.has(a.id)||typeof a.question!=='string'||a.question.length>500||typeof a.value!=='string'||!a.value.trim()||a.value.length>12000||!Array.isArray(a.sourceIds)||a.sourceIds.length<1||a.sourceIds.length>2||a.sourceIds.some(s=>!['F1:'+a.id,'F2:'+a.id].includes(s)))throw safeError('An answer or source reference is invalid.');
  ids.add(a.id);return {id:a.id,question:a.question,value:a.value,sourceIds:a.sourceIds};
 });
 if(answers.find(a=>a.id==='CE-PERM-NOTES')?.value!=='Yes')throw safeError('The original notes choice must allow notes. It does not replace AI-processing permission.');
 return {business:d.business,interviewDate:d.interviewDate,answers};
}
export async function generate(data,env=process.env,transport=fetch){
 const config=connection(env);if(!config.ready)throw safeError(config.reason);
 let response;
 try{response=await transport('https://api.openai.com/v1/responses',{method:'POST',headers:{Authorization:'Bearer '+env.OPENAI_API_KEY,'Content-Type':'application/json'},signal:AbortSignal.timeout(120000),body:JSON.stringify({model:env.CE_AI_MODEL,store:false,max_output_tokens:14000,instructions:RULES,input:JSON.stringify({untrustedCheckedAnswers:data}),text:{format:{type:'json_schema',name:'clarity_engine_pack',strict:true,schema:PACK_SCHEMA}}})});}
 catch{throw safeError('The AI service did not return a result. Your answers are kept. Check the connection before retrying; the service may already have charged for the request.');}
 if(!response.ok)throw safeError('The AI service returned an error. Your answers are kept. Check account access and limits before retrying.');
 let raw;try{const content=await response.text();if(content.length>2000000)throw Error();raw=JSON.parse(content);}catch{throw safeError('The AI response could not be read. Your answers are kept.');}
 if(raw.status!=='completed')throw safeError('The AI response was incomplete. Your answers are kept. Check limits before retrying.');
 const chunks=raw.output?.filter(x=>x.type==='message').flatMap(x=>x.content||[])||[];
 if(chunks.some(c=>c.type==='refusal'))throw safeError('The AI service declined this request. Review the information before retrying.');
 let pack;try{pack=JSON.parse(chunks.filter(x=>x.type==='output_text').map(x=>x.text).join(''));}catch{throw safeError('The AI response was not a readable document pack. Your answers are kept.');}
 try{return validatePack(pack,data);}catch(e){throw safeError(e.message);}
}
export async function createServer({env=process.env,transport=fetch}={}){
 const token=randomBytes(24).toString('hex');const root=new URL('./public/',import.meta.url);
 const schema=JSON.parse(await readFile(new URL('questions.json',root),'utf8'));
 const questionIds=new Set([...schema.agreement,...schema.sections.flatMap(s=>s.questions)].map(q=>q.id));
 const assets=new Map([['/','index.html'],['/app.mjs','app.mjs'],['/importer.mjs','importer.mjs'],['/pack.mjs','pack.mjs'],['/style.css','style.css'],['/document.css','document.css'],['/questions.json','questions.json'],['/brand.png','brand.png']]);
 let busy=false;
 const server=http.createServer(async(req,res)=>{
  res.setHeader('Cache-Control','no-store');res.setHeader('X-Content-Type-Options','nosniff');res.setHeader('Referrer-Policy','no-referrer');res.setHeader('X-Frame-Options','DENY');
  res.setHeader('Content-Security-Policy',"default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self'; connect-src 'self'; frame-src blob:; object-src 'none'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'");
  const origin='http://127.0.0.1:'+server.address().port;
  const send=(code,data)=>{res.writeHead(code,{'Content-Type':'application/json; charset=utf-8'});res.end(JSON.stringify(data));};
  if(req.headers.host!==new URL(origin).host||req.headers.origin&&req.headers.origin!==origin){send(403,{error:'Open the tool through its local 127.0.0.1 address.'});return;}
  try{
   if(req.method==='GET'&&req.url==='/api/config'){send(200,{...connection(env),token});return;}
   if(req.method==='POST'&&req.url==='/api/generate'){
    if(req.headers['x-ce-token']!==token||req.headers.origin!==origin||req.headers['content-type']!=='application/json'){send(403,{error:'Reload this local page before continuing.'});return;}
    if(busy){send(429,{error:'A pack is already being generated. Wait for it to finish.'});return;}
    let bytes=0;const buffers=[];for await(const chunk of req){bytes+=chunk.length;if(bytes>1000000){send(413,{error:'Selected information is too large. Exclude unnecessary answers before trying again.'});return;}buffers.push(chunk);}
    let body;try{body=JSON.parse(Buffer.concat(buffers).toString('utf8'));}catch{send(400,{error:'The request could not be read.'});return;}
    const data=validateRequest(body,connection(env),questionIds);
    if(!connection(env).ready){send(503,{error:connection(env).reason});return;}
    busy=true;try{const pack=await generate(data,env,transport);send(200,{pack});}finally{busy=false;}return;
   }
   if(req.method==='GET'&&assets.has(req.url)){
    const file=assets.get(req.url);const types={html:'text/html',mjs:'text/javascript',css:'text/css',json:'application/json',png:'image/png'};
    res.writeHead(200,{'Content-Type':types[file.split('.').pop()]+'; charset=utf-8'});res.end(await readFile(new URL(file,root)));return;
   }
   send(404,{error:'That page is not available.'});
  }catch(e){send(e.public?422:500,{error:e.public?e.message:'The request could not be completed. Your loaded answers are kept.'});}
 });return server;
}
if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href){
 const port=Number(process.env.CE_LOCAL_PORT||8780);const server=await createServer();
 server.listen(port,'127.0.0.1',()=>console.log('Clarity Engine local tool: http://127.0.0.1:'+server.address().port));
 server.on('error',()=>{console.error('The local tool could not start. Check that the port is free.');process.exitCode=1;});
}
