const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();for(const vp of [{width:390,height:844},{width:1366,height:860}]){const c=await b.newContext({viewport:vp});await c.addInitScript(()=>{localStorage.setItem('cd-fan-ok','1');localStorage.setItem('cd-has-acc','1')});const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
for(const u of ['#/build/cyclone-invoker','#/']){await p.goto('http://localhost:8765/'+u);await p.waitForTimeout(1500)}
await p.goto('http://localhost:8765/#/build/cyclone-invoker');await p.waitForTimeout(1500);
const gb=await p.evaluate(()=>[...document.querySelectorAll('section[data-view=gb]')].filter(s=>!s.hidden&&s.offsetHeight>0).map(s=>s.id+':'+(s.querySelector('h2')||{}).textContent));
await p.goto('http://localhost:8765/#/build/cyclone-duelist');await p.waitForTimeout(1500);
const cy=await p.evaluate(()=>[...document.querySelectorAll('section[data-view=build]')].filter(s=>s.offsetHeight>0).map(s=>s.id));
const ov=await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth);
console.log(vp.width,JSON.stringify({gb,cy,ov}),errs);await c.close()}await b.close()})();
