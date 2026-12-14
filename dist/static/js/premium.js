const labTabs=[...document.querySelectorAll('[data-lab]')],labPanels=[...document.querySelectorAll('[data-lab-panel]')],labCode=document.querySelector('[data-lab-code]'),labCodes={lead:'LEAD / 001',document:'DOC / 002',support:'SUPPORT / 003'};
function selectLab(tab,focus=false){labTabs.forEach(item=>{const active=item===tab;item.setAttribute('aria-selected',String(active));item.tabIndex=active?0:-1});labPanels.forEach(panel=>{panel.hidden=panel.dataset.labPanel!==tab.dataset.lab});if(labCode)labCode.textContent=labCodes[tab.dataset.lab]||'';if(focus)tab.focus()}
labTabs.forEach((tab,index)=>{tab.addEventListener('click',()=>selectLab(tab));tab.addEventListener('keydown',event=>{const step=event.key==='ArrowDown'||event.key==='ArrowRight'?1:event.key==='ArrowUp'||event.key==='ArrowLeft'?-1:0;if(!step)return;event.preventDefault();selectLab(labTabs[(index+step+labTabs.length)%labTabs.length],true)})});

const videoIntro=document.querySelector('[data-video-intro]'),introVideo=document.querySelector('[data-intro-video]');
if(videoIntro){
  let seen=false;
  try{seen=sessionStorage.getItem('wetakefwd-intro-seen')==='1'}catch(error){}
  const closeIntro=()=>{if(videoIntro.classList.contains('is-closing'))return;videoIntro.classList.add('is-closing');document.body.classList.remove('intro-active');try{sessionStorage.setItem('wetakefwd-intro-seen','1')}catch(error){}setTimeout(()=>videoIntro.remove(),500)};
  if(seen||window.matchMedia('(prefers-reduced-motion: reduce)').matches){videoIntro.remove()}else{
    document.body.classList.add('intro-active');
    introVideo?.addEventListener('ended',closeIntro,{once:true});
    introVideo?.addEventListener('error',closeIntro,{once:true});
    const attempt=introVideo?.play();if(attempt?.catch)attempt.catch(closeIntro);
    setTimeout(closeIntro,6500);
  }
}

// Purposeful motion: reveal the story in sequence and add restrained depth on capable devices.
const reduceMotion=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
const home=document.querySelector('.neo-home');
if(home&&!reduceMotion){
  document.documentElement.classList.add('premium-motion');
  const revealSections=[...home.querySelectorAll(':scope > section:not(.neo-hero)')];
  revealSections.forEach(section=>section.classList.add('motion-section'));
  if('IntersectionObserver' in window){
    const revealObserver=new IntersectionObserver(entries=>{
      entries.forEach(entry=>{
        if(!entry.isIntersecting)return;
        entry.target.classList.add('is-inview');
        revealObserver.unobserve(entry.target);
      });
    },{threshold:.08,rootMargin:'0px 0px -8%'});
    revealSections.forEach(section=>revealObserver.observe(section));
  }else revealSections.forEach(section=>section.classList.add('is-inview'));

  const finePointer=window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  if(finePointer){
    home.addEventListener('pointermove',event=>{
      home.style.setProperty('--pointer-x',`${event.clientX}px`);
      home.style.setProperty('--pointer-y',`${event.clientY}px`);
    },{passive:true});
    home.querySelectorAll('.neo-card,.neo-story,.neo-authority-grid a,.neo-audit-grid').forEach(card=>{
      card.classList.add('motion-depth');
      card.addEventListener('pointermove',event=>{
        const rect=card.getBoundingClientRect();
        const rotateY=((event.clientX-rect.left)/rect.width-.5)*5;
        const rotateX=((event.clientY-rect.top)/rect.height-.5)*-5;
        card.style.setProperty('--tilt-x',`${rotateX.toFixed(2)}deg`);
        card.style.setProperty('--tilt-y',`${rotateY.toFixed(2)}deg`);
      },{passive:true});
      card.addEventListener('pointerleave',()=>{
        card.style.setProperty('--tilt-x','0deg');
        card.style.setProperty('--tilt-y','0deg');
      });
    });
  }
}

// First-party conversion signals for GTM/GA4. No personal form data is collected here.
window.dataLayer=window.dataLayer||[];
const pushConversion=(eventName,details={})=>window.dataLayer.push({event:eventName,...details});
document.querySelectorAll('[data-track]').forEach(element=>{
  element.addEventListener('click',()=>pushConversion(element.dataset.track,{
    cta_location:element.dataset.trackLocation||'unspecified',
    page_path:window.location.pathname
  }));
});
const pendingLeadKey='wtf_pending_audit_submit';
const pendingLeadMaxAge=15*60*1000;
const leadDetails={form_name:'free_workflow_audit',page_path:window.location.pathname};
const leadForm=document.querySelector('[data-lead-form]');
if(leadForm){
  let started=false;
  leadForm.addEventListener('input',()=>{
    if(started)return;
    started=true;
    pushConversion('lead_form_start',{form_name:'free_workflow_audit',page_path:window.location.pathname});
  },{once:true});
  leadForm.addEventListener('submit',()=>{
    pushConversion('lead_form_submit',leadDetails);
    try{window.sessionStorage.setItem(pendingLeadKey,String(Date.now()));}catch{}
  });
}
const leadConfirmation=document.querySelector('[data-lead-success]');
if(leadConfirmation){
  let confirmed=leadConfirmation.dataset.leadSuccess==='server';
  try{
    const pendingAt=Number(window.sessionStorage.getItem(pendingLeadKey));
    window.sessionStorage.removeItem(pendingLeadKey);
    const age=Date.now()-pendingAt;
    if(leadConfirmation.dataset.leadSuccess==='provider'){
      confirmed=pendingAt>0&&age>=0&&age<=pendingLeadMaxAge;
    }
  }catch{}
  if(confirmed){
    pushConversion('generate_lead',leadDetails);
    pushConversion('lead_confirmation_view',leadDetails);
  }
}

const quickSignup=document.querySelector('[data-quick-signup]');
if(quickSignup){
  const signupButton=quickSignup.querySelector('button[type="submit"]');
  const signupStatus=quickSignup.querySelector('[data-quick-signup-status]');
  const originalButtonText=signupButton?.textContent||'Get useful updates';
  quickSignup.addEventListener('submit',async event=>{
    event.preventDefault();
    if(!quickSignup.reportValidity())return;
    if(signupButton){signupButton.disabled=true;signupButton.textContent='Sending…'}
    if(signupStatus){signupStatus.hidden=false;signupStatus.className='quick-signup-status';signupStatus.textContent='Sending your request…'}
    try{
      const response=await fetch(quickSignup.action,{method:'POST',body:new FormData(quickSignup),headers:{Accept:'application/json'}});
      const result=await response.json().catch(()=>({}));
      if(!response.ok||result.success===false)throw new Error(result.message||'Unable to subscribe');
      quickSignup.reset();
      if(signupStatus){signupStatus.classList.add('is-success');signupStatus.textContent='You’re in. We’ll send only occasional, practical AI and automation updates.'}
      pushConversion('newsletter_signup',{form_name:'homepage_ai_updates',page_path:window.location.pathname});
    }catch(error){
      if(signupStatus){signupStatus.classList.add('is-error');signupStatus.textContent='We could not send this right now. Please try again or email wetakefwd@gmail.com.'}
    }finally{
      if(signupButton){signupButton.disabled=false;signupButton.textContent=originalButtonText}
    }
  });
}
