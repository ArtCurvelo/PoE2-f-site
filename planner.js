/* Grimório Planner: cada conta monta as próprias builds, fase por fase (Path of Exile 2).
   Salva no Xano (tabela user_build) pelos endpoints planner/builds. */
(()=>{
const W=()=>document.getElementById('plw');
const esc=s=>String(s==null?'':s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const acc=()=>window.__acc||{};
const FASES=[
 ['act1','Act 1','1–15'],['act2','Act 2','15–27'],['act3','Act 3','27–38'],['act4','Act 4','38–47'],['act5','Act 5','47–56'],['act6','Act 6','56–65'],
 ['early','Early Endgame','65–80'],['end','Endgame','80–90'],['late','Late Endgame','90+']];
const SLOTS=[['w1','Arma (Set 1)'],['o1','Off-hand (Set 1)'],['w2','Arma (Set 2)'],['o2','Off-hand (Set 2)'],['helm','Helmet'],['body','Body Armour'],['gloves','Gloves'],['boots','Boots'],['amulet','Amulet'],['ring1','Ring 1'],['ring2','Ring 2'],['belt','Belt'],['flask','Flasks'],['charm','Charms'],['jewel','Jewels']];
let CLS={};const clsLoad=fetch('passives-data.json').then(r=>r.json()).then(d=>{(d.cls||[]).forEach(c=>{CLS[c.n]=c.asc||[]})}).catch(()=>{});
const MAXB=50,MAXG=12;
let L=null,cur=null,dirty=false,fase='act1',busy=false,msg='',err=false,lists=null;

const blank=()=>({v:1,notas:'',fases:Object.fromEntries(FASES.map(([k,,lv])=>[k,{lv,gems:[],gear:{},tree:'',notes:''}]))});
const norm=b=>{const d=b&&b.data&&typeof b.data==='object'?b.data:{};const o=blank();o.notas=String(d.notas||'');
 FASES.forEach(([k])=>{const f=(d.fases||{})[k]||{};const t=o.fases[k];if(f.lv!=null)t.lv=String(f.lv);t.gems=Array.isArray(f.gems)?f.gems.slice(0,MAXG).map(g=>({s:String(g.s||''),sup:String(g.sup||'')})):[];t.gear=f.gear&&typeof f.gear==='object'?Object.fromEntries(SLOTS.map(([s])=>[s,String(f.gear[s]||'')]).filter(x=>x[1])):{};t.tree=String(f.tree||'');t.notes=String(f.notes||'')});
 return {id:b.id||null,title:String(b.title||''),cls:String(b.cls||''),asc:String(b.asc||''),game:b.game||'poe2',updated_at:b.updated_at||0,data:o}};
const filled=f=>f.gems.some(g=>g.s||g.sup)||Object.values(f.gear).some(Boolean)||f.tree||f.notes;
const when=t=>t?new Date(t).toLocaleString('pt-BR',{day:'2-digit',month:'2-digit',year:'numeric',hour:'2-digit',minute:'2-digit'}):'';
const errTxt=x=>{const m=x&&x.j&&(x.j.message||'');if(x&&x.st===401)return'Sua sessão expirou. Entre de novo.';if(x&&!x.st)return'Sem conexão. Confira a internet e tente de novo.';if(/Limite|nome/i.test(m))return m.replace(/^Param:\s*-\s*/,'');return'Não deu certo agora (erro '+(x&&x.st)+'). Tente de novo em instantes.'};

/* listas de gemas para sugerir nomes enquanto digita */
const loadLists=()=>lists||(lists=Promise.all([fetch('skills-data.json').then(r=>r.json()).catch(()=>[]),fetch('supports-data.json').then(r=>r.json()).catch(()=>[])]).then(([sk,sp])=>{
 const dl=(id,a)=>{if(document.getElementById(id))return;const d=document.createElement('datalist');d.id=id;d.innerHTML=[...new Set(a)].sort().map(n=>`<option value="${esc(n)}">`).join('');document.body.appendChild(d)};
 dl('pl-sk',sk.map(x=>x.n));dl('pl-sp',sp.flatMap(x=>(x.lv&&x.lv.length?x.lv.map(l=>l[0]):[x.n])));}));

const say=(t,bad)=>{msg=t;err=!!bad;const e=document.getElementById('plmsg');if(e){e.textContent=t;e.className='plmsg'+(bad?' bad':'')}};
const mark=()=>{dirty=true;const b=document.getElementById('plsave');if(b)b.textContent='Salvar alterações';say('Há alterações não salvas.')};
addEventListener('beforeunload',e=>{if(dirty){e.preventDefault();e.returnValue=''}});

/* ---------- telas ---------- */
const head=(t,lede)=>`<h1 class="hh">${t}</h1>${lede?`<p class="lede">${lede}</p>`:''}`;
const drawOff=()=>{const a=acc();W().innerHTML=head('Grimório Planner','Monte as suas próprias builds de Path of Exile 2, fase por fase: do Act 1 ao Act 6 (level 1 ao 65) e depois Early Endgame, Endgame e Late Endgame.')+
 (a.on?`<div class="callout"><p>O Planner salva as builds na sua conta. Entre ou crie uma conta grátis para começar.</p><p><button type="button" class="btn" id="pllogin">Entrar ou criar conta</button></p></div>`:`<div class="callout"><p>As contas ainda não estão ligadas neste site.</p></div>`);
 const b=document.getElementById('pllogin');if(b)b.onclick=()=>a.open()};

const drawList=()=>{const w=W();
 w.innerHTML=head('Grimório Planner','Suas builds de Path of Exile 2, fase por fase. Só você vê as builds que cria aqui.')+
 `<div class="plbar"><button type="button" class="btn" id="plnew"${L&&L.length>=MAXB?' disabled':''}>+ Nova build</button><span class="meta">${L?L.length:0} de ${MAXB} builds</span></div><p id="plmsg" class="plmsg${err?' bad':''}" role="status">${esc(msg)}</p>`+
 (L&&L.length?`<div class="pllist">${L.map(b=>{const n=FASES.filter(([k])=>filled(b.data.fases[k])).length;return `<a class="card plcard" href="#/planner/${b.id}"><div class="tags"><span class="tag r">PoE 2</span>${b.cls?`<span class="tag">${esc(b.cls)}</span>`:''}${b.asc?`<span class="tag">${esc(b.asc)}</span>`:''}</div><h3>${esc(b.title)}</h3><p class="meta">${n} de ${FASES.length} fases preenchidas · salva em ${esc(when(b.updated_at))}</p><span class="bc-go">Abrir →</span></a>`}).join('')}</div>`:
 `<div class="empty-meta"><p><b>Você ainda não tem builds no Planner.</b> Comece com “Nova build”: dê um nome, escolha a classe e preencha as gemas e os itens de cada fase.</p></div>`);
 document.getElementById('plnew').onclick=()=>{cur=norm({title:''});dirty=false;fase='act1';msg='';history.pushState(null,'','#/planner/nova');drawEd()}};

const gemRow=(g,i)=>`<div class="plgem" data-i="${i}"><label><span>Skill</span><input list="pl-sk" data-g="s" value="${esc(g.s)}" maxlength="80" placeholder="ex.: Cyclone"></label><label><span>Supports (separe com vírgula)</span><input list="pl-sp" data-g="sup" value="${esc(g.sup)}" maxlength="300" placeholder="ex.: Rage I, Brutality I"></label><button type="button" class="plx" data-del="${i}" aria-label="Tirar a gema ${i+1}">×</button></div>`;

const drawFase=()=>{const f=cur.data.fases[fase],F=FASES.find(x=>x[0]===fase),ix=FASES.indexOf(F);
 return `<div class="plfase" role="tabpanel" id="plpanel" aria-labelledby="pltab-${fase}">
 <div class="plrow"><label class="plf"><span>Levels desta fase</span><input id="pllv" value="${esc(f.lv)}" maxlength="20"></label>${ix>0?`<button type="button" class="btn sm" id="plcopy">Copiar tudo de ${esc(FASES[ix-1][1])}</button>`:''}</div>
 <h3>Gemas</h3><p class="meta">Uma linha por skill, com as supports ligadas nela. Os nomes ficam em inglês, como no jogo.</p>
 <div id="plgems">${f.gems.map(gemRow).join('')}</div>
 <button type="button" class="btn sm" id="pladdg"${f.gems.length>=MAXG?' disabled':''}>+ Gema</button>
 <h3>Itens</h3><p class="meta">Escreva o item (ou a base) e o que procurar nele. Deixe em branco o que não muda nesta fase.</p>
 <div class="plgear">${SLOTS.map(([k,t])=>`<label class="plf"><span>${t}</span><input data-slot="${k}" value="${esc(f.gear[k]||'')}" maxlength="200"></label>`).join('')}</div>
 <h3>Árvore de passivas</h3><label class="plf"><span>Nós e keystones para pegar nesta fase</span><textarea id="pltree" rows="3" maxlength="2000">${esc(f.tree)}</textarea></label>
 <h3>Notas da fase</h3><label class="plf"><span>Como jogar, chefes, dicas</span><textarea id="plnotes" rows="3" maxlength="3000">${esc(f.notes)}</textarea></label></div>`};

const drawEd=()=>{const w=W(),b=cur;loadLists();
 w.innerHTML=`<p><a href="#/planner" id="plback">← Minhas builds</a></p>`+head(b.id?esc(b.title||'Build sem nome'):'Nova build')+
 `<div class="plhead"><label class="plf wide"><span>Nome da build</span><input id="plt" value="${esc(b.title)}" maxlength="80" placeholder="ex.: Minha Cyclone"></label>
 <label class="plf"><span>Classe</span><select id="plc"><option value="">Escolha</option>${Object.keys(CLS).map(c=>`<option${b.cls===c?' selected':''}>${c}</option>`).join('')}</select></label>
 <label class="plf"><span>Ascendancy</span><select id="pla"><option value="">Escolha</option>${(CLS[b.cls]||[]).map(a=>`<option${b.asc===a?' selected':''}>${esc(a)}</option>`).join('')}</select></label>
 <label class="plf wide"><span>Notas gerais da build</span><textarea id="pln" rows="2" maxlength="3000">${esc(b.data.notas)}</textarea></label></div>
 <div class="pltabs" role="tablist" aria-label="Fases da build">${FASES.map(([k,t,lv])=>`<button type="button" role="tab" id="pltab-${k}" aria-controls="plpanel" aria-selected="${k===fase}" data-f="${k}" class="${filled(b.data.fases[k])?'has':''}"><b>${t}</b><small>${esc(b.data.fases[k].lv||lv)}</small></button>`).join('')}</div>
 <div id="plbody">${drawFase()}</div>
 <div class="plsave"><button type="button" class="btn" id="plsave">${b.id&&!dirty?'Salvo':'Salvar'}</button>${b.id?`<button type="button" class="btn ghost" id="pldel">Apagar build</button>`:''}<p id="plmsg" class="plmsg${err?' bad':''}" role="status">${esc(msg)}</p></div>`;
 bindEd()};

const bindEd=()=>{const $=s=>document.getElementById(s),f=()=>cur.data.fases[fase];
 $('plback').onclick=e=>{if(dirty&&!confirm('Sair sem salvar as alterações?')){e.preventDefault();return}dirty=false};
 $('plt').oninput=e=>{cur.title=e.target.value;mark()};
 $('plc').onchange=e=>{cur.cls=e.target.value;cur.asc='';$('pla').innerHTML='<option value="">Escolha</option>'+(CLS[cur.cls]||[]).map(a=>`<option>${esc(a)}</option>`).join('');mark()};
 $('pla').onchange=e=>{cur.asc=e.target.value;mark()};
 $('pln').oninput=e=>{cur.data.notas=e.target.value;mark()};
 document.querySelectorAll('.pltabs [data-f]').forEach(t=>{t.onclick=()=>{fase=t.dataset.f;document.querySelectorAll('.pltabs [data-f]').forEach(x=>x.setAttribute('aria-selected',String(x===t)));$('plbody').innerHTML=drawFase();bindFase()};
  t.onkeydown=e=>{if(e.key!=='ArrowRight'&&e.key!=='ArrowLeft')return;const a=[...document.querySelectorAll('.pltabs [data-f]')],i=a.indexOf(t),n=a[(i+(e.key==='ArrowRight'?1:a.length-1))%a.length];n.focus();n.click()}});
 $('plsave').onclick=save;if($('pldel'))$('pldel').onclick=del;bindFase()};

const tabMark=()=>{const t=document.getElementById('pltab-'+fase);if(t){t.classList.toggle('has',!!filled(cur.data.fases[fase]));t.querySelector('small').textContent=cur.data.fases[fase].lv||''}};
const bindFase=()=>{const $=s=>document.getElementById(s),f=cur.data.fases[fase];
 $('pllv').oninput=e=>{f.lv=e.target.value;tabMark();mark()};
 $('pltree').oninput=e=>{f.tree=e.target.value;tabMark();mark()};
 $('plnotes').oninput=e=>{f.notes=e.target.value;tabMark();mark()};
 document.querySelectorAll('[data-slot]').forEach(i=>i.oninput=()=>{const v=i.value;if(v)f.gear[i.dataset.slot]=v;else delete f.gear[i.dataset.slot];tabMark();mark()});
 const G=$('plgems');G.oninput=e=>{const r=e.target.closest('.plgem');if(!r||!e.target.dataset.g)return;f.gems[+r.dataset.i][e.target.dataset.g]=e.target.value;tabMark();mark()};
 G.onclick=e=>{const d=e.target.closest('[data-del]');if(!d)return;f.gems.splice(+d.dataset.del,1);$('plbody').innerHTML=drawFase();bindFase();tabMark();mark();const a=$('pladdg');if(a)a.focus()};
 $('pladdg').onclick=()=>{if(f.gems.length>=MAXG)return;f.gems.push({s:'',sup:''});$('plbody').innerHTML=drawFase();bindFase();mark();const r=document.querySelectorAll('.plgem input[data-g="s"]');if(r.length)r[r.length-1].focus()};
 const c=$('plcopy');if(c)c.onclick=()=>{const ix=FASES.findIndex(x=>x[0]===fase),p=cur.data.fases[FASES[ix-1][0]];if(filled(f)&&!confirm('Isto troca as gemas, itens, árvore e notas desta fase pelos da fase anterior. Continuar?'))return;
  Object.assign(f,{gems:p.gems.map(g=>({...g})),gear:{...p.gear},tree:p.tree,notes:p.notes});$('plbody').innerHTML=drawFase();bindFase();tabMark();mark()}};

const body=()=>{const d=JSON.parse(JSON.stringify(cur.data));FASES.forEach(([k])=>{d.fases[k].gems=d.fases[k].gems.filter(g=>g.s.trim()||g.sup.trim())});return{game:'poe2',title:cur.title.trim(),cls:cur.cls,asc:cur.asc,data:d}};
const save=async()=>{if(busy)return;const a=acc(),bt=document.getElementById('plsave');
 if(!cur.title.trim()){say('Dê um nome para a build antes de salvar.',true);document.getElementById('plt').focus();return}
 busy=true;bt.disabled=true;say('Salvando…');
 try{const r=cur.id?await a.api('/planner/builds/'+encodeURIComponent(cur.id),{method:'PUT',auth:1,body:body()}):await a.api('/planner/builds',{method:'POST',auth:1,body:body()});
  const n=norm(r);const was=cur.id;cur.id=n.id;cur.updated_at=n.updated_at;dirty=false;
  if(L){const i=L.findIndex(x=>x.id===n.id);i>=0?L[i]=n:L.unshift(n);L.sort((x,y)=>(y.updated_at||0)-(x.updated_at||0))}
  if(!was)history.replaceState(null,'','#/planner/'+n.id);
  const h=document.querySelector('#plw h1');if(h)h.textContent=cur.title;bt.textContent='Salvo';say('Build salva na sua conta às '+new Date().toLocaleTimeString('pt-BR',{hour:'2-digit',minute:'2-digit'})+'.');
  if(!was&&!document.getElementById('pldel')){const d=document.createElement('button');d.type='button';d.className='btn ghost';d.id='pldel';d.textContent='Apagar build';d.onclick=del;bt.after(d)}}
 catch(x){say(errTxt(x),true)}finally{busy=false;bt.disabled=false}};
const del=async()=>{if(!cur||!cur.id||busy)return;if(!confirm('Apagar a build “'+cur.title+'”? Não dá para desfazer.'))return;busy=true;
 try{await acc().api('/planner/builds/'+encodeURIComponent(cur.id),{method:'DELETE',auth:1});if(L)L=L.filter(x=>x.id!==cur.id);dirty=false;cur=null;msg='Build apagada.';err=false;location.hash='#/planner'}
 catch(x){say(errTxt(x),true)}finally{busy=false}};

const load=async()=>{const w=W();w.innerHTML=head('Grimório Planner')+'<p class="meta">Carregando as suas builds…</p>';
 try{L=((await acc().api('/planner/builds',{auth:1}))||[]).map(norm);return true}catch(x){w.innerHTML=head('Grimório Planner')+`<div class="callout"><p>${esc(errTxt(x))}</p><p><button type="button" class="btn" id="plre">Tentar de novo</button></p></div>`;document.getElementById('plre').onclick=()=>draw(sub);return false}};

let sub='';
const draw=async s=>{sub=s||'';const a=acc();if(!W())return;await clsLoad;
 if(!a.user||!a.user()){L=null;cur=null;dirty=false;drawOff();return}
 if(!L&&!(await load()))return;
 if(!sub){if(dirty&&cur&&!confirm('Você tem alterações não salvas. Sair mesmo assim?')){history.pushState(null,'','#/planner/'+(cur.id||'nova'));return}cur=null;dirty=false;drawList();msg='';return}
 if(sub==='nova'){if(!cur||cur.id){cur=norm({title:''});fase='act1';dirty=false;msg=''}drawEd();return}
 if(cur&&String(cur.id)===sub){drawEd();return}
 const b=L.find(x=>String(x.id)===sub);if(!b){msg='Essa build não existe mais.';err=true;history.replaceState(null,'','#/planner');sub='';drawList();return}
 cur=JSON.parse(JSON.stringify(b));fase='act1';dirty=false;msg='';err=false;drawEd()};
window.__drawPlanner=draw;
addEventListener('poe2-acc',()=>{const a=acc();if(document.body.dataset.view!=='planner')return;const u=a.user&&a.user();if(!u||!L)draw(sub)});
if(window.__plPend!=null){const p=window.__plPend;window.__plPend=null;draw(p)}
})();
