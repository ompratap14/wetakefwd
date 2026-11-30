const calculator=document.querySelector('[data-automation-calculator]');
if(calculator){
  const form=calculator.querySelector('[data-calculator-form]');
  const output={readiness:calculator.querySelector('[data-result-readiness]'),hours:calculator.querySelector('[data-result-hours]'),annual:calculator.querySelector('[data-result-annual]'),value:calculator.querySelector('[data-result-value]'),title:calculator.querySelector('[data-result-title]'),copy:calculator.querySelector('[data-result-copy]')};
  const formatNumber=value=>new Intl.NumberFormat('en-IN',{maximumFractionDigits:0}).format(value);
  const calculate=()=>{
    const data=new FormData(form),people=Math.max(1,Number(data.get('people'))||1),hours=Math.max(.5,Number(data.get('hours'))||.5),hourly=Math.max(0,Number(data.get('hourly_value'))||0),repeatability=Number(data.get('repeatability')),readinessInput=Number(data.get('readiness')),judgement=Number(data.get('judgement')),workflow=data.get('workflow');
    const readiness=Math.round(((repeatability+readinessInput+(6-judgement))/15)*100);
    const recoverableShare=Math.min(.68,Math.max(.18,.14+(readiness/100)*.54));
    const weeklyHours=people*hours,possibleHours=Math.round(weeklyHours*recoverableShare*2)/2,annualHours=Math.round(possibleHours*48),annualValue=Math.round((annualHours*hourly)/1000)*1000;
    output.readiness.textContent=readiness;output.hours.textContent=formatNumber(possibleHours);output.annual.textContent=formatNumber(annualHours);output.value.textContent=formatNumber(annualValue);
    if(readiness>=74){output.title.textContent=`Pilot one ${workflow} step.`;output.copy.textContent='The workflow appears suitable for a controlled pilot. Confirm the real baseline, define exceptions and keep a named owner for review.'}
    else if(readiness>=48){output.title.textContent='Map and simplify before building.';output.copy.textContent=`There may be useful potential in ${workflow}, but the process or information needs clarification before automation will be dependable.`}
    else{output.title.textContent='Improve the process before automating.';output.copy.textContent='High variation, inaccessible information or frequent judgement makes immediate automation risky. Standardise one small step and measure it first.'}
    window.dataLayer=window.dataLayer||[];window.dataLayer.push({event:'calculator_complete',tool_name:'automation_opportunity_calculator',readiness_band:readiness>=74?'high':readiness>=48?'medium':'low'});
  };
  form.addEventListener('submit',event=>{event.preventDefault();calculate();calculator.querySelector('.calculator-result').scrollIntoView({behavior:window.matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth',block:'center'})});
  calculator.querySelector('[data-copy-result]').addEventListener('click',async event=>{const text=`WeTakeFWD automation planning estimate: ${output.readiness.textContent}/100 readiness, ${output.hours.textContent} potentially recoverable hours per week, ${output.annual.textContent} indicative annual hours. ${output.title.textContent} This is a directional estimate, not a guaranteed saving.`;try{await navigator.clipboard.writeText(text);event.currentTarget.textContent='Copied'}catch(error){event.currentTarget.textContent='Copy unavailable'}});
  calculate();
}
