const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:390,height:844}});await c.addInitScript(()=>{localStorage.setItem('cd-fan-ok','1');localStorage.setItem('cd-has-acc','1')});const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('http://localhost:8765/#/planner');await p.waitForTimeout(800);
for(const g of ['poe2','poe1','d4','d3','d2']){await p.evaluate(g=>window.__plDemo(g),g);await p.waitForTimeout(900);
 const cls=await p.$$eval('#plc option',o=>o.map(x=>x.value).filter(Boolean));await p.selectOption('#plc',cls[0]);await p.waitForTimeout(300);
 for(const s of await p.$$eval('#pldollw [data-slot]',x=>x.map(e=>e.dataset.slot))){
  await p.click(`[data-slot="${s}"]`);await p.waitForSelector('#plpk .plpki,#plpk .meta',{timeout:5000});await p.waitForTimeout(150);
  const chips=await p.$$eval('#plpk [data-c]',x=>x.map(e=>e.textContent));const res=[];
  for(let i=0;i<chips.length;i++){await p.click(`#plpk [data-c]:nth-child(${i+1})`);await p.waitForTimeout(80);res.push(chips[i]+':'+await p.$$eval('#plpk .plpki',x=>x.length))}
  const n=await p.$$eval('#plpk .plpki',x=>x.length);
  await p.click('#plpkx');await p.waitForTimeout(100);const open=!!await p.$('#plpk');
  if(open||n===0||res.some(r=>r.endsWith(':0')))console.log(g,s,'n=',n,'aberto=',open,res.join(' '));
 }}
console.log('erros',errs);await b.close()})();
