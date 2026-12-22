// Testa páginas de build no celular (390) e no computador (1366).
const {chromium}=require('playwright');const ids=process.argv.slice(2);
(async()=>{const br=await chromium.launch();let bad=0;
for(const [w,h,n] of [[390,844,'cel'],[1366,900,'pc']]){const pg=await br.newPage({viewport:{width:w,height:h}});const errs=[];pg.on('pageerror',e=>errs.push(e.message));
 for(const id of ids){await pg.goto('http://localhost:8765/#/build/'+id);await pg.waitForTimeout(2200);
  const r=await pg.evaluate(()=>({over:document.documentElement.scrollWidth>innerWidth+1,h1:(document.querySelector('h1')||{}).textContent||'',mec:document.querySelectorAll('[id$=-w] .card').length,
    sk:document.querySelectorAll('[data-gbskc]').length,doll:document.querySelectorAll('[data-poeeq][data-done]').length,gem:document.querySelectorAll('[data-gdg]').length}));
  if(r.over||errs.length||!r.doll)bad++;console.log(n,id,JSON.stringify(r),errs.slice(0,2))}
 await pg.close()}
console.log(bad?'FALHOU '+bad:'TUDO OK');await br.close()})();
