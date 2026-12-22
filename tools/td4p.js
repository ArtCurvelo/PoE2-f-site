const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();for(const vp of [{width:390,height:844},{width:1366,height:860}]){const c=await b.newContext({viewport:vp});await c.addInitScript(()=>{localStorage.setItem('cd-fan-ok','1');localStorage.setItem('cd-has-acc','1')});const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
await p.goto('http://localhost:8765/#/planner');await p.waitForTimeout(800);
await p.evaluate(()=>window.__plDemo('d4'));await p.waitForTimeout(600);await p.selectOption('#plc','Barbarian');await p.waitForTimeout(500);
const W=vp.width;const out={};
// skills e árvore
await p.click('[data-s4="sk"]');await p.waitForSelector('#plst4 .pl4n',{timeout:8000});
const ids=await p.$$eval('#plst4 .pl4n',x=>x.map(e=>e.dataset.n));out.nos=ids.length;
for(const i of [0,3,7]){const sel=`#plst4 [data-n="${ids[i]}"]`;await p.$eval(sel,e=>e.scrollIntoView({block:'center',inline:'center'}));await p.click(sel);await p.waitForTimeout(80)}
await p.click('#plst4 [data-r="9"]').catch(()=>{});await p.waitForTimeout(100);
out.pontos=await p.$eval('#plst4 .pl4bar b',e=>e.textContent);out.info=(await p.$eval('#plst4 .pl4info',e=>e.innerText)).slice(0,90).replace(/\s+/g,' ');
await p.click('#plst4 [data-z="1"]');await p.waitForTimeout(100);
await p.screenshot({path:`/tmp/claude-0/s/760956131925/scratchpad/d4sk_${W}.png`});
// paragon
await p.click('[data-s4="pg"]');await p.waitForSelector('[data-pa="add"]');await p.click('[data-pa="add"]');await p.waitForSelector('#plpk .plpki');out.tabs=await p.$$eval('#plpk .plpki',x=>x.length);await p.click('#plpk .plpki:nth-child(2)');await p.waitForTimeout(300);
const ci=await p.$$eval('.pl4c',x=>x.map(e=>e.dataset.c));out.celulas=ci.length;for(const i of [0,1,2,5,9])await p.click(`.pl4c[data-c="${ci[i]}"]`);await p.waitForTimeout(100);
await p.click('[data-pa="glyph"]');await p.waitForSelector('#plpk .plpki');out.glyphs=await p.$$eval('#plpk .plpki',x=>x.length);await p.click('#plpk .plpki');await p.waitForTimeout(200);
await p.click('[data-pa="rot"]');await p.waitForTimeout(100);
out.pg=await p.$eval('#plpg4 .pl4bar',e=>e.innerText.replace(/\s+/g,' '));out.pgh=await p.$eval('.pl4pbh',e=>e.innerText.replace(/\s+/g,' '));
await p.screenshot({path:`/tmp/claude-0/s/760956131925/scratchpad/d4pg_${W}.png`});
// mercenários
await p.click('[data-s4="mc"]');await p.waitForSelector('[data-m]');await p.click('[data-m]');await p.waitForSelector('#plmct .pl4n');await p.click('#plmct .pl4n');await p.click('[data-rf]');
out.merc=await p.$eval('#plmct .pl4bar b',e=>e.textContent);
await p.screenshot({path:`/tmp/claude-0/s/760956131925/scratchpad/d4mc_${W}.png`});
// war plan
await p.click('[data-s4="wp"]');await p.waitForSelector('#plwpt .pl4n');await p.click('#plwpt .pl4n');await p.click('[data-w="Warplans_Pit"]');await p.waitForSelector('#plwpt .pl4n');await p.click('#plwpt .pl4n');
out.wp=await p.$eval('.pl4wp',e=>e.innerText.replace(/\s+/g,' ').slice(0,200));
await p.screenshot({path:`/tmp/claude-0/s/760956131925/scratchpad/d4wp_${W}.png`});
out.ov=await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth);
// dados salvos e volta ao equipamento
const f=await p.evaluate(()=>{const s=document.querySelector('[data-s4="eq"]');s.click();return 1});await p.waitForTimeout(300);out.boneco=!!await p.$('#pldollw .pldoll');
console.log(W,JSON.stringify(out),'erros',errs);await c.close()}await b.close()})();
