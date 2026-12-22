const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();
for(const [w,h] of [[390,844],[1366,860]]){const p=await b.newPage({viewport:{width:w,height:h}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
 await p.goto('http://localhost:8765/#/planner');await p.waitForTimeout(800);const ok=await p.$('#fanm button');if(ok)await ok.click();
 await p.evaluate(()=>window.__plDemo('poe2'));await p.waitForTimeout(800);
 await p.selectOption('#plc','Ranger');await p.waitForTimeout(400);
 await p.click('#pltreeo');await p.waitForSelector('#pltreebox canvas');await p.waitForTimeout(2500);
 const box=await (await p.$('#pltreebox .treebox canvas')).boundingBox();
 await p.evaluate(()=>document.querySelector('#pltreebox').scrollIntoView({block:'center'}));await p.waitForTimeout(300);
 const bb=await (await p.$('#pltreebox .treebox canvas')).boundingBox();
 let got=[];
 for(const [dx,dy] of [[60,0],[-60,0],[0,60],[0,-60],[90,40],[-90,-40],[120,0],[0,120]]){await p.mouse.click(bb.x+bb.width/2+dx,bb.y+bb.height/2+dy);await p.waitForTimeout(150);got.push(await p.$eval('.plpts b',e=>+e.textContent))}
 const saved=await p.evaluate(()=>document.querySelector('#pltreew .meta b')?.textContent);
 console.log(w,'pontos após cada toque:',got.join(','),'| contador da fase:',saved,'| erros:',errs.length);
 await p.screenshot({path:`/tmp/claude-0/s/760956131925/scratchpad/tree_${w}.png`});
 await p.close()}
await b.close()})();
