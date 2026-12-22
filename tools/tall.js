const {chromium}=require('playwright');const fs=require('fs');
const L=JSON.parse(fs.readFileSync('/home/user/cyclone-duelist-estudo/builds/index.json'));const ids=L.map(x=>x.id);
(async()=>{const b=await chromium.launch();const out=[];
for(const w of [390,1366]){const c=await b.newContext({viewport:{width:w,height:900}});await c.addInitScript(()=>{localStorage.setItem('cd-fan-ok','1');localStorage.setItem('cd-has-acc','1')});
 for(const id of ids){const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message.slice(0,90)));p.on('response',r=>{if(r.status()>=400&&!/favicon/.test(r.url()))errs.push(r.status()+' '+r.url().split('/').slice(-2).join('/'))});
  await p.goto('http://localhost:8765/#/build/'+id);await p.waitForTimeout(1300);
  await p.evaluate(async()=>{for(let y=0;y<document.body.scrollHeight;y+=1500){window.scrollTo(0,y);await new Promise(r=>setTimeout(r,40))}});await p.waitForTimeout(500);
  const r=await p.evaluate(()=>{const vis=e=>e.offsetParent;const bad=[...document.images].filter(i=>vis(i)&&i.complete&&i.naturalWidth===0).map(i=>i.src.split('/').slice(-2).join('/'));
   const ov=document.documentElement.scrollWidth>innerWidth+2;const empty=[...document.querySelectorAll('section h2')].filter(h=>vis(h)&&h.parentElement.innerText.trim().length<h.innerText.length+15).map(h=>h.innerText);
   const raw=(document.body.innerText.match(/\{0\}|undefined|NaN|\[object/g)||[]).slice(0,3);return {bad:[...new Set(bad)].slice(0,4),ov,empty,raw,h:document.body.scrollHeight}});
  if(errs.length||r.bad.length||r.ov||r.empty.length||r.raw.length||r.h<1500)out.push([w,id,errs.slice(0,3),r]);await p.close()}
 await c.close()}
console.log(JSON.stringify(out,null,0));console.log('páginas com problema',out.length,'de',ids.length*2);await b.close()})();
