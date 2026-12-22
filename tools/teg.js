const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();for(const w of [390,1366]){const c=await b.newContext({viewport:{width:w,height:900}});await c.addInitScript(()=>{localStorage.setItem('cd-fan-ok','1');localStorage.setItem('cd-has-acc','1')});const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('http://localhost:8765/#/builds');await p.waitForTimeout(1500);
await p.click('[data-bft="endgame"]');await p.waitForTimeout(500);
const r=await p.evaluate(()=>({c:document.querySelector('#bldc').innerText,n:[...document.querySelectorAll('#bldl a,#bldl .bcard,#blds a')].slice(0,8).map(a=>a.innerText.split('\n')[0])}));
await p.screenshot({path:'/tmp/claude-0/s/760956131925/scratchpad/eg'+w+'.png'});console.log(w,JSON.stringify(r),errs);await c.close()}await b.close()})();
