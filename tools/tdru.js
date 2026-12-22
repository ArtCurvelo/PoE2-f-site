const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:1366,height:900}});await c.addInitScript(()=>{localStorage.setItem('cd-fan-ok','1');localStorage.setItem('cd-has-acc','1')});const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('http://localhost:8765/#/planner');await p.waitForTimeout(1500);
await p.evaluate(()=>window.__plDemo('poe2'));await p.waitForTimeout(800);await p.selectOption('#plc','Druid');await p.waitForTimeout(500);
await p.click('#pltreeo');await p.waitForSelector('#pltreebox canvas');await p.waitForTimeout(2500);
const r=await p.evaluate(async()=>{const d=await window.__loadTree();const N=d.forCls('Druid');const base=d.N;let dif=[];for(const [k,v] of N){const b=base.get(k);if(b!==v)dif.push([b[4]&&b[4][0],v[4][0],v[6]&&v[6][0]])}
 const st=[...d.N.values()].find(n=>n[3]===5&&n[4][0]==='TEMPLAR');return {dif:dif.slice(0,5),n:dif.length,duel:d.forCls('Duelist').size,ws3:!!document.querySelector('#pltreebox [data-ws=w3]')?.hidden}});
await p.evaluate(()=>document.querySelector('#pltreebox .treebox').scrollIntoView({block:'center'}));await p.waitForTimeout(500);
await p.screenshot({path:'/tmp/claude-0/s/760956131925/scratchpad/dru.png'});console.log(JSON.stringify(r),errs);await b.close()})();
