const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();for(const vp of [{width:390,height:844},{width:1366,height:860}]){const c=await b.newContext({viewport:vp});await c.addInitScript(()=>{localStorage.setItem('cd-fan-ok','1');localStorage.setItem('cd-has-acc','1')});const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('http://localhost:8765/#/planner');await p.waitForTimeout(800);
for(const [g,cl] of [['poe2','Ranger'],['poe1','Marauder'],['d4','Barbarian'],['d3','barbarian'],['d2','Amazon']]){await p.evaluate(g=>window.__plDemo(g),g);await p.waitForTimeout(700);await p.selectOption('#plc',cl);await p.waitForTimeout(900);
 for(const k of ['hm','w1','bd','ch','am','r1']){const e=await p.$(`#pldollw [data-slot="${k}"]`);if(!e)continue;await e.click();await p.waitForSelector('#plpk .plpki');await p.click('#plpk .plpki');await p.waitForTimeout(150)}
 const ov=await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth);
 const el=await p.$('#pldollw .pldoll');await el.screenshot({path:`doll_${g}_${vp.width}.png`});console.log(vp.width,g,'ov',ov)}
console.log(errs);await c.close()}await b.close()})();
