"use strict";
// Reuse an existing authenticated local connection. Never run a command or grant access.
const reopenButton=document.getElementById('reopen-form');
reopenButton.addEventListener('click',async()=>{
  const feedback=document.getElementById('opening-feedback');
  if(location.protocol==='file:'){
    window.open('http://127.0.0.1:8772/','_blank','noopener');
    feedback.textContent='The form opens in a new tab if its local service is running. If it does not open, use the steps below.';
    return;
  }
  reopenButton.disabled=true;
  try{
    const response=await fetch('/api/session',{credentials:'same-origin'});
    if(response.ok){location.assign('/');return;}
    feedback.textContent='A current access link is needed. Use the latest link from Clarity Engine or follow the steps below.';
  }catch{
    feedback.textContent='The local service is not responding. Follow the steps below to start it.';
  }finally{reopenButton.disabled=false;}
});
