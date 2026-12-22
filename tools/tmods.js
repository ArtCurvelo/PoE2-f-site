const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();for(const vp of [{width:390,height:844},{width:1366,height:860}]){const c=await b.newContext({viewport:vp});await c.addInitScript(()=>{localStorage.setItem('cd-fan-ok','1');localStorage.setItem('cd-has-acc','1')});const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('http://localhost:8765/#/planner');await p.waitForTimeout(800);
await p.evaluate(()=>window.__plDemo('poe2'));await p.waitForTimeout(600);await p.selectOption('#plc','Warrior').catch(async()=>{const o=await p.$$eval('#plc option',x=>x.map(e=>e.value).filter(Boolean));await p.selectOption('#plc',o[0])});await p.waitForTimeout(400);
await p.click('[data-slot="w1"]');await p.waitForSelector('#plpk .plpki');await p.click('#plpk [data-c="base"]');await p.fill('#plpkq','Plated Mace');await p.waitForTimeout(300);await p.click('#plpk .plpki');await p.waitForTimeout(300);
await p.waitForSelector('#plmods [data-ma]');
await p.click('#plmods [data-ma="1"]');await p.waitForSelector('#plpk .plpki');const chips=await p.$$eval('#plpk [data-c]',x=>x.map(e=>e.textContent));
await p.click('#plpk [data-c="phys"]');await p.waitForTimeout(100);const nphys=await p.$$eval('#plpk .plpki',x=>x.map(e=>e.innerText.split('\n')[0]));
await p.click('#plpk .plpki');await p.waitForTimeout(300);
await p.click('#plmods [data-ma="1"]');await p.waitForSelector('#plpk .plpki');await p.click('#plpk [data-c="ele"]');await p.waitForTimeout(100);const nele=await p.$$eval('#plpk .plpki',x=>x.length);await p.fill('#plpkq','fogo');await p.waitForTimeout(250);await p.click('#plpk .plpki');await p.waitForTimeout(300);
await p.click('#plmods [data-ma="2"]');await p.waitForSelector('#plpk .plpki');await p.click('#plpk .plpki');await p.waitForTimeout(300);
await p.selectOption('#plmods [data-mt="0"]',{index:2});await p.waitForTimeout(150);
const mods=await p.$$eval('#plmods .plmod',x=>x.map(e=>e.innerText.replace(/\s+/g,' ').slice(0,110)));const cnt=await p.$eval('.plmodb small',e=>e.textContent);
await p.screenshot({path:`/tmp/claude-0/s/760956131925/scratchpad/mods_${vp.width}.png`});
// gemas: set
await p.click('#pladdg');await p.waitForSelector('#plpk .plpki');await p.click('#plpk .plpki');await p.waitForTimeout(200);await p.click('[data-gws="0"]');await p.waitForTimeout(100);const ws=await p.$eval('[data-gws="0"]',e=>e.textContent);
// árvore com set
await p.click('#pltreeo');await p.waitForSelector('#pltreebox canvas');await p.waitForTimeout(2200);
await p.click('[data-ws="s1"]');await p.evaluate(()=>document.querySelector('#pltreebox .treebox').scrollIntoView({block:'center'}));await p.waitForTimeout(300);const bb=await (await p.$('#pltreebox .treebox canvas')).boundingBox();
let t='';for(let dx=-150;dx<=150;dx+=30)for(const dy of [-60,0,60]){await p.mouse.click(bb.x+bb.width/2+dx,bb.y+bb.height/2+dy);await p.waitForTimeout(120)}
t=await p.$eval('.plpts',e=>e.innerText.slice(0,80));
const saved=await p.evaluate(()=>{return 1});
console.log(vp.width,JSON.stringify({chips,nphys:nphys.slice(0,4),nele,mods,cnt,ws,t}),'erros',errs);await c.close()}await b.close()})();
