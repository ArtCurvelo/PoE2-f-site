const {chromium}=require('playwright');
const SHOT=process.env.SHOT;
(async()=>{const b=await chromium.launch();let bad=0;
for(const [w,h] of [[390,844],[1366,860]]){const p=await b.newPage({viewport:{width:w,height:h}});const errs=[];p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>{if(m.type()==='error')errs.push(m.text())});
 await p.addInitScript(()=>{localStorage.setItem('cd-fan-ok','1');localStorage.setItem('cd-has-acc','1')});await p.goto('http://localhost:8765/#/planner');await p.waitForTimeout(900);
 for(const g of ['poe2','poe1','d4','d3','d2']){
  await p.evaluate(g=>window.__plDemo(g),g);await p.waitForTimeout(1200);
  const cls=await p.$$eval('#plc option',o=>o.map(x=>x.value).filter(Boolean));
  await p.selectOption('#plc',cls[0]);await p.waitForTimeout(300);
  // escolhe um item no primeiro espaço
  await p.click('#pldollw [data-slot="'+(g==='d3'?'hm':'hm')+'"]');await p.waitForSelector('#plpk .plpki',{timeout:5000});
  const n=await p.$$eval('#plpk .plpki',x=>x.length);
  await p.fill('#plpkq','a');await p.waitForTimeout(250);
  await p.click('#plpk .plpki');await p.waitForTimeout(300);
  const slot=await p.evaluate(()=>{const s=document.querySelector('#plslot .tip-h b');return s&&s.textContent});
  const hasIcon=await p.evaluate(()=>{const e=document.querySelector('#pldollw [data-slot="hm"] .pli');return e?getComputedStyle(e).backgroundImage!=='none':false});
  // gemas ou skills
  let sk='';if(g==='d4'){await p.click('[data-s4="sk"]');await p.waitForTimeout(300)}
  if(await p.$('#pladdg')){await p.click('#pladdg');await p.waitForSelector('#plpk .plpki',{timeout:5000});await p.click('#plpk .plpki');await p.waitForTimeout(200);
   await p.click('[data-gsup="0"]');await p.waitForSelector('#plpk .plpki');await p.click('#plpk .plpki');await p.waitForTimeout(200);sk=await p.$eval('#plgems',e=>e.innerText.replace(/\s+/g,' ').slice(0,60))}
  else if(await p.$('[data-sk="0"]')){await p.click('[data-sk="0"]');await p.waitForSelector('#plpk .plpki',{timeout:5000});await p.click('#plpk .plpki');await p.waitForTimeout(200);sk=await p.$eval('#plskw',e=>e.innerText.replace(/\s+/g,' ').slice(0,60))}
  else if(await p.$('[data-skadd]')){await p.click('[data-skadd]');await p.waitForSelector('#plpk .plpki',{timeout:5000});await p.click('#plpk .plpki');await p.waitForTimeout(200);sk=await p.$eval('#plskw',e=>e.innerText.replace(/\s+/g,' ').slice(0,60))}
  const ov=await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth);
  const ok=n>0&&slot&&ov<=0&&sk;if(!ok)bad++;
  console.log(w,g,ok?'OK':'FALHA',JSON.stringify({cls:cls[0],itens:n,slot,icone:hasIcon,sk,ov}));
  if(SHOT)await p.screenshot({path:`/tmp/claude-0/s/760956131925/scratchpad/pl_${g}_${w}.png`,fullPage:true});
 }
 if(errs.length){bad++;console.log('ERROS',errs.slice(0,5))}await p.close()}
console.log(bad?'FALHAS '+bad:'TUDO OK');await b.close()})();
