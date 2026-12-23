/* Equipamento em "boneco" (paper doll), ficha do item e skill tree do D4.
   Usado nas páginas de build de todos os jogos. */
(()=>{
const esc=s=>String(s==null?'':s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const RAR={unique:'Único',mythic:'Mythic',legendary:'Legendary',rare:'Rare',magic:'Magic',normal:'Normal',set:'Peça de set',charm:'Charm',seal:'Seal',relic:'Relic',jewel:'Jewel'};
const SRC={boss:'Chefe',random:'Drop aleatório',mythic:'Mythic',unknown:'A confirmar'};

/* posição de cada espaço no boneco: [coluna, linha, largura, altura] */
const LAY={
 poe:{cols:'var(--gA) var(--gB) var(--gA) var(--gB) var(--gA)',rows:'var(--gA) var(--gB) var(--gB) var(--gA)',
  pos:{w1:[1,1,1,3],hm:[3,1,1,1],w2:[5,1,1,3],r1:[2,2,1,1],bd:[3,2,1,2],am:[4,2,1,1],r2:[4,3,1,1],gl:[1,4,2,1],bt:[3,4,1,1],bo:[4,4,2,1]}},
 d4:{cols:'var(--gA) var(--gA) var(--gA)',rows:'var(--gA) var(--gA) var(--gA) var(--gA) var(--gA)',
  pos:{w1:[1,1,1,1],w2:[1,2,1,1],w3:[1,3,1,1],w4:[1,4,1,1],hm:[2,1,1,1],ch:[2,2,1,1],gl:[2,3,1,1],pa:[2,4,1,1],bo:[2,5,1,1],am:[3,1,1,1],r1:[3,2,1,1],r2:[3,3,1,1]}}};
const LBL={w1:'Arma',w2:'Mão secundária',w3:'Arma',w4:'Arma',hm:'Elmo',bd:'Armadura',ch:'Peitoral',gl:'Luvas',bo:'Botas',bt:'Cinto',am:'Amuleto',r1:'Anel',r2:'Anel',pa:'Calças'};

let UID=0;const STORE={};
/* ícone: imagem própria (ico) ou pedaço do sprite (sp = {f,c,r,i}) */
const pic=(it,px)=>it.sp?`<span class="gdsp" aria-hidden="true" style="${px?`width:${px}px;height:${px}px;`:''}background-image:url(${esc(it.sp.f)});background-size:${it.sp.c*100}% ${it.sp.r*100}%;background-position:${(it.sp.i%it.sp.c)/(it.sp.c-1)*100}% ${Math.floor(it.sp.i/it.sp.c)/Math.max(1,it.sp.r-1)*100}%"></span>`:it.ico?`<img src="${esc(it.ico)}" alt=""${px?` width="${px}" height="${px}"`:''} loading="lazy">`:'';
const AIM=(s,w,t,at)=>(window.__atl&&window.__atl(s,w,t))||`<img ${/icons\/(p2r|d4i)\//.test(s)?'data-atl':'src'}="${esc(s)}" alt="" ${at||`width="${w}" height="${w}"`}${t?` title="${esc(t)}"`:''} loading="lazy">`;
const SOK=it=>it&&it.sk&&it.sk.length&&Array.isArray(it.sk[0])?`<span class="gdso" aria-hidden="true">${it.sk.map(x=>x[1]?AIM(x[1],14,x[0]):`<em title="${esc(x[0])}"></em>`).join('')}</span>`:'';
const GAN=it=>it?[...(it.af||[]),...(it.tp||[])].filter(x=>x[1]).length:0;
const d4x=it=>{let h='';
 if(it.af&&it.af.length)h+=`<p class="gdsub">Atributos do item <small>(★ = GA, Greater Affix)</small></p><ul class="gdfx d4af">${it.af.map(x=>`<li class="${x[1]?'ga':''}">${x[1]?'<b class="gaS">★ GA</b> ':''}${esc(x[0])}${x[2]&&x[2]!==x[0]?` <small class="gden2">(${esc(x[2])})</small>`:''}</li>`).join('')}</ul>`;
 if(it.tp&&it.tp.length)h+=`<p class="gdsub">Têmpera (Tempering)</p><ul class="gdfx d4af">${it.tp.map(x=>`<li class="${x[1]?'ga':''}">${x[1]?'<b class="gaS">★ GA</b> ':''}${esc(x[0])}${x[3]&&x[3]!==x[0]?` <small class="gden2">(${esc(x[3])})</small>`:''}${x[2]?`<br><small>Manual: <b>${esc(x[2])}</b>${x[4]&&x[4]!==x[2]?` (${esc(x[4])})`:''}</small>`:''}</li>`).join('')}</ul>`;
 if(it.sk&&it.sk.length&&Array.isArray(it.sk[0]))h+=`<p class="gdsub">Engastes (Sockets)</p><ul class="gdso2">${it.sk.map(x=>`<li>${x[1]?AIM(x[1],28,'','width="28" height="28"'):''}${esc(x[0])}</li>`).join('')}</ul>`;
 return h};
const cell=(id,k,it,p)=>{const st=`grid-column:${p[0]} / span ${p[2]};grid-row:${p[1]} / span ${p[3]}`;
 if(!it)return `<div class="gdc empty" style="${st}" aria-hidden="true"><small>${LBL[k]||''}</small></div>`;
 return `<button type="button" class="gdc r-${esc(it.r||'rare')}" style="${st}" data-gd="${id}" data-gk="${esc(k)}" aria-label="${esc((LBL[k]||it.tipo||'')+': '+it.n)}">${pic(it)||`<span class="gdn">${esc(it.n)}</span>`}${it.badge?`<i>${esc(it.badge)}</i>`:''}${SOK(it)}${GAN(it)?`<b class="gdga" title="Greater Affixes neste item">${GAN(it)} GA</b>`:''}${it.src&&it.src.k==='boss'&&it.src.b?`<b class="gdcb" title="${esc(it.src.t)}">${esc(/Expedition|Breach|Delirium|Ritual|Abyss/.test(it.src.b)?it.src.b:'Chefe')}</b>`:''}</button>`};
const chip=(id,k,it)=>`<button type="button" class="gdc sm r-${esc(it.r||'rare')}" data-gd="${id}" data-gk="${esc(k)}" aria-label="${esc((it.tipo||'')+': '+it.n)}">${pic(it)||`<span class="gdn">${esc(it.n)}</span>`}${SOK(it)}${it.setI?`<em class="gdset" style="--sc:${esc(it.setC||'#7fd1a8')}"></em>`:''}</button>`;

const SRCK={boss:'Origem fixa',random:'Drop aleatório',mythic:'Mythic',unknown:'A confirmar'};
const PFX=it=>{const R=[[],[],[]];it.mods.forEach((m,i)=>{const k=(it.mg||[])[i]||0,p=(it.mp||[])[i]||'';R[k].push(`<li>${esc(p||m)}${p&&p!==m?` <small class="gden2">(${esc(m)})</small>`:''}</li>`)});
 const sec=(t,h,c)=>h.length?`<p class="gdsub">${t}</p><ul class="gdfx gdaf ${c}">${h.join('')}</ul>`:'';
 return `${sec('Prefixos <small class="gdin">(Prefix)</small>',R[1],'pre')}${sec('Sufixos <small class="gdin">(Suffix)</small>',R[2],'suf')}${sec(R[1].length||R[2].length?'Outros (runas, implícitos e efeitos)':'Atributos para procurar',R[0],'oth')}<p class="gdnote">Atributos do item montado no guia. ${it.r==='magic'?'Um item mágico tem no máximo 1 prefixo e 1 sufixo.':'Um item raro tem no máximo 3 prefixos e 3 sufixos.'}</p>`};
const tip=it=>{if(!it)return'';const r=RAR[it.r]||'';const U=it.r==='unique',poe=it.fx||it.req||it.props;
 const src=it.src||(poe&&!U?{k:'random',t:'Item raro: qualquer item desta base com atributos parecidos serve. Procure nos drops, nos vendedores ou no Trade.'}:null);
 return `<div class="gdt r-${esc(it.r||'rare')}"><div class="gdth">${pic(it,64)}<div><b class="gdtn">${esc(it.n)}</b>${it.en?` <small class="gden2">(${esc(it.en)})</small>`:''}${it.corr?' <small class="gdcor">Corrompido</small>':''}<small>${esc([r,it.tipo].filter(Boolean).join(' · '))}${it.base&&it.base!==it.n?` · base ${esc(it.base)}`:''}</small></div></div>
  <div class="gdtb">
  ${it.props&&it.props.length?`<ul class="gdpr">${it.props.map((x,i)=>`<li${i?'':' class="cls"'}>${esc(x)}</li>`).join('')}</ul>`:''}
  ${it.req?`<p class="gdrq"><b>Requer:</b> ${esc(it.req)}</p>`:''}
  ${it.socks&&it.socks.length?`<p class="gdrq"><b>Encaixes:</b> ${it.socks.map(esc).join(', ')}</p>`:''}
  ${it.imp&&it.imp.length?`<ul class="gdfx imp">${it.imp.map(m=>`<li>${esc(m)}</li>`).join('')}</ul>`:''}
  ${U&&it.fx&&it.fx.length?`<ul class="gdfx">${it.fx.map(m=>`<li>${esc(m)}</li>`).join('')}</ul>`:''}
  ${!U&&it.mods&&it.mods.length&&(it.mg||it.mp)?PFX(it):it.mods&&it.mods.length?(U&&it.fx&&it.fx.length?`<details><summary>Valores do item montado no guia (inglês)</summary><ul class="gdm">${it.mods.map(m=>`<li>${esc(m)}</li>`).join('')}</ul></details>`:`<p class="gdsub">${U?'Efeitos do item (inglês)':'Atributos para procurar (do guia, em inglês)'}</p><ul class="gdfx en">${it.mods.map(m=>`<li>${esc(m)}</li>`).join('')}</ul>`):''}
  ${d4x(it)}
  ${it.flav?`<p class="gdfl">${esc(it.flav)}</p>`:''}
  ${it.p?`<p>${esc(it.p)}</p>`:''}
  ${it.asp?`<p><b>Aspect:</b> ${esc(it.asp)}</p>${it.aspd?`<details><summary>Texto do aspect no jogo (inglês)</summary><p class="gden">${esc(it.aspd)}</p></details>`:''}`:''}
  ${it.set?`<p><b>Set:</b> ${esc(it.set)}</p>${it.setb&&it.setb.length?`<details><summary>Bônus do set (inglês)</summary>${it.setb.map(x=>`<p class="gden"><b>${x.q} peças:</b> ${esc(x.t)}</p>`).join('')}</details>`:''}`:''}
  ${it.pw?`<details${it.p?'':' open'}><summary>Poder do único no jogo (inglês)</summary><p class="gden">${esc(it.pw)}</p></details>`:''}
  </div>
  ${src?`<div class="gdbar s-${esc(src.k)}"><span class="tag">${esc(poe?(SRCK[src.k]||'Onde conseguir'):(SRC[src.k]||'Onde conseguir'))}</span><span><b>Onde conseguir:</b> ${esc(src.t)}</span></div>`:''}</div>`};

/* sets = [{t:'Fase', slots:{w1:item,...}, extra:[item...], extraT:'Flasks e Charms'}] */
const doll=(game,sets,opt={})=>{const id='gd'+(++UID);STORE[id]={sets,game,cur:0};const L=LAY[game]||LAY.poe;
 const tabs=sets.length>1?`<div class="gbgt gdtabs" role="tablist" aria-label="${esc(opt.tabsLabel||'Fase')}">${sets.map((s,i)=>`<button type="button" role="tab" data-gdt="${id}" data-i="${i}" aria-selected="${i===(opt.start||0)}">${esc(s.t)}</button>`).join('')}</div>`:'';
 STORE[id].cur=opt.start||0;
 return `<div class="gdwrap" id="${id}" data-noptn>${tabs}<div class="gdbody">${body(id)}</div></div>`};
const body=id=>{const S=STORE[id],P=S.sets[S.cur],L=LAY[S.game]||LAY.poe;const s=P.vars?P.vars[S.v||0]:P;
 const vr=P.vars&&P.vars.length>1?`<div class="seg gdsw gdv" role="group" aria-label="Sets do guia nesta fase"><small>Set do guia:</small>${P.vars.map((x,i)=>`<button type="button" data-gdv="${id}" data-i="${i}" aria-pressed="${(S.v||0)===i}">${esc(x.t)}</button>`).join('')}</div>`:'';
 const SW=P.vars?(s.p1?[0,1]:[0,1,2]).map(i=>(s.swap||[]).find(w=>w.t==='Set '+(i+1))||(s.swap||[])[i]&&!/^Set \d/.test(s.swap[i].t)&&s.swap[i]||{t:'Set '+(i+1),slots:{}}):(s.swap||[]);
 const sw=SW.length>1?`<div class="seg gdsw gdws" role="group" aria-label="Weapon set"><small>Weapon set:</small>${SW.map((x,i)=>`<button type="button" class="ws${i+1}" data-gds="${id}" data-i="${i}" aria-pressed="${(S.sw||0)===i}">${P.vars?'Weapon Set '+(i+1):esc(x.t)}${P.vars&&!Object.keys(x.slots).length?' <small>(vazio)</small>':''}</button>`).join('')}</div>`:'';
 const base={...s.slots};if(P.vars&&(S.sw||0)>0){delete base.w1;delete base.w2}
 const cw=SW.length?SW[S.sw||0]:null,slots={...base,...(cw?cw.slots:{})};
 const swNote=P.vars&&cw&&!slots.w1&&!slots.w2?`<p class="meta gdwse">Nenhuma arma neste weapon set no guia${(S.sw||0)===2?' (o Weapon Set 3 só existe para o Mestre de Armas, o Master at Arms)':''}.</p>`:'';
 const keys=Object.keys(L.pos).filter(k=>slots[k]||!/^w[34]$/.test(k));
 const grid=`<div class="gdgrid" style="grid-template-columns:${L.cols};grid-template-rows:${L.rows}">${keys.map(k=>cell(id,k,slots[k],L.pos[k])).join('')}</div>`;
 const ex=(s.extra||[]).length?`<div class="gdex"><small>${esc(s.extraT||'Flasks e Charms')}</small><div>${s.extra.map((it,i)=>chip(id,'x'+i,it)).join('')}</div></div>`:'';
 S.all={...slots};(s.extra||[]).forEach((it,i)=>S.all['x'+i]=it);
 const first=Object.keys(S.all).find(k=>S.all[k]&&(S.all[k].r==='unique'||S.all[k].r==='mythic'))||Object.keys(S.all).find(k=>S.all[k]);S.sel=first;
 return `${vr}${sw}${swNote}<div class="gdlay">${grid}${ex}</div><div class="gdtip" aria-live="polite">${tip(S.all[first])}</div>${s.note?`<p class="meta">${esc(s.note)}</p>`:''}${P.gems?`<div class="gdgem">${gemBox(id)}</div>`:''}`};
document.addEventListener('click',e=>{
 const c=e.target.closest('[data-gd]');if(c){const S=STORE[c.dataset.gd];if(!S)return;S.sel=c.dataset.gk;const w=document.getElementById(c.dataset.gd);w.querySelector('.gdtip').innerHTML=tip(S.all[S.sel]);w.querySelectorAll('[data-gd]').forEach(x=>x.classList.toggle('on',x===c));return}
 const t=e.target.closest('[data-gdt]');if(t){const id=t.dataset.gdt,S=STORE[id];S.cur=+t.dataset.i;S.sw=0;S.v=0;S.gi=0;const w=document.getElementById(id);w.querySelectorAll('[data-gdt]').forEach(x=>x.setAttribute('aria-selected',String(x===t)));w.querySelector('.gdbody').innerHTML=body(id);return}
 const gg=e.target.closest('[data-gdg]');if(gg){const id=gg.dataset.gdg,S=STORE[id];S.gi=+gg.dataset.i;document.getElementById(id).querySelector('.gdgem').innerHTML=gemBox(id);return}
 const vb=e.target.closest('[data-gdv]');if(vb){const id=vb.dataset.gdv,S=STORE[id];S.v=+vb.dataset.i;S.sw=0;document.getElementById(id).querySelector('.gdbody').innerHTML=body(id);return}
 const sb=e.target.closest('[data-gds]');if(sb){const id=sb.dataset.gds,S=STORE[id];S.sw=+sb.dataset.i;document.getElementById(id).querySelector('.gdbody').innerHTML=body(id)}});
document.addEventListener('keydown',e=>{const t=e.target.closest&&e.target.closest('[data-gdt]');if(!t||(e.key!=='ArrowRight'&&e.key!=='ArrowLeft'))return;const a=[...t.parentElement.querySelectorAll('[data-gdt]')],i=a.indexOf(t),n=a[(i+(e.key==='ArrowRight'?1:a.length-1))%a.length];n.focus();n.click()});

/* ---------- gemas por etapa, com o que entra e o que sai ---------- */
const gnm=o=>`${pic(o,o.k==='sup'?26:34)}<span>${esc(o.n||o.en)}${o.n?` <small>(${esc(o.en)})</small>`:''}</span>`;
const KIND={sk:'Skills',spi:'Gemas espirituais (Spirit)',sup:'Suportes (Support)'};
const gset=st=>{const r={sk:new Map(),spi:new Map(),sup:new Map()};(st?st.g:[]).forEach(g=>{r[g.s.k==='spi'?'spi':'sk'].set(g.s.en,g.s);g.sup.forEach(x=>r.sup.set(x.en,x))});return r};
const gemBox=id=>{const S=STORE[id],P=S.sets[S.cur],st=P.gems;if(!st||!st.length)return '';const gi=Math.min(S.gi||0,st.length-1);
 let prev=gi>0?st[gi-1]:null,pl='';if(!prev){for(let j=S.cur-1;j>=0;j--){const q=S.sets[j].gems;if(q&&q.length){prev=q[q.length-1];pl=S.sets[j].t+(q.length>1?' · '+prev.t:'');break}}}else pl=prev.t;
 const A=gset(prev),B=gset(st[gi]);
 const rows=prev?Object.keys(KIND).map(k=>{const add=[...B[k].values()].filter(x=>!A[k].has(x.en)),rem=[...A[k].values()].filter(x=>!B[k].has(x.en));return add.length||rem.length?`<div class="gddk"><h5>${KIND[k]}</h5><div class="dchips">${add.map(x=>`<span class="dchip p"><i class="s">+</i>${gnm(x)}</span>`).join('')}${rem.map(x=>`<span class="dchip m"><i class="s">−</i>${gnm(x)}</span>`).join('')}</div></div>`:''}).join(''):'';
 const nP=prev?Object.keys(KIND).reduce((t,k)=>t+[...B[k].keys()].filter(x=>!A[k].has(x)).length,0):0,nM=prev?Object.keys(KIND).reduce((t,k)=>t+[...A[k].keys()].filter(x=>!B[k].has(x)).length,0):0;
 const tabs=st.length>1?`<div class="seg gdsw" role="group" aria-label="Etapa das gemas"><small>Etapa:</small>${st.map((x,i)=>`<button type="button" data-gdg="${id}" data-i="${i}" aria-pressed="${i===gi}">${esc(x.t)}</button>`).join('')}</div>`:'';
 const grp=st[gi].g.map(g=>`<div class="gdgg${g.s.k==='spi'?' spi':''}"><div class="gdgs">${gnm(g.s)}${g.s.k==='spi'?'<em class="tag">Spirit</em>':''}${g.lv?`<em class="tag">Nv ${g.lv}</em>`:''}${g.ws===1||g.ws===2?`<em class="tag">Weapon set ${g.ws}</em>`:''}</div>${g.sup.length?`<ol>${g.sup.map(x=>`<li>${gnm(x)}</li>`).join('')}</ol>`:'<p class="meta">Sem suportes</p>'}</div>`).join('');
 return `<h3>Gemas: ${esc(P.t)}</h3>${tabs}${prev?`<details class="dif" open><summary>O que muda em relação a ${esc(pl)} <span class="sum"><b class="p">+${nP}</b> entram · <b class="m">−${nM}</b> saem</span></summary>${rows||'<p class="dnone">Nenhuma gema muda.</p>'}</details>`:'<p class="meta">Primeira etapa do guia: estas são as gemas iniciais.</p>'}<div class="gdgl">${grp}</div>`};

/* ---------- D4: itens do perfil viram o boneco ---------- */
const D4S={'Helm':'hm','Chest Armor':'ch','Gloves':'gl','Pants':'pa','Boots':'bo','Amulet':'am'};
const d4doll=b=>{if(!b.gear||!b.gear.length)return'';const slots={},extra=[];let r=0,w=0;const PT={};[...(b.uni||[]),...(b.asp||[])].forEach(x=>{PT[x.n]=x.p});
 b.gear.forEach(g=>{const it={...g};if(PT[g.n])it.p=PT[g.n];else if(g.asp&&PT[g.asp])it.p=PT[g.asp];if(it.r==='set'){it.setI=1}
  if(D4S[g.tipo]&&!slots[D4S[g.tipo]])slots[D4S[g.tipo]]=it;
  else if(g.tipo==='Ring'&&r<2)slots['r'+(++r)]=it;
  else if(/Charm|Seal/.test(g.tipo))extra.push(it);
  else if(w<4)slots['w'+(++w)]=it});
 return doll('d4',[{t:b.prof||'Perfil',slots,extra,extraT:'Talismãs (Seal e Charms)'}])};

/* ---------- D4: skill tree ---------- */
const TREES={};
const d4tree=b=>b.tree&&b.tree.order&&b.tree.order.length?`<div class="d4tr" data-d4tree="${esc(b.tree.cls)}" data-bid="${esc(b.id)}"><p class="meta">Carregando a skill tree…</p></div>`:'';
const drawTree=async(el,b)=>{const cls=el.dataset.d4tree;let T=TREES[cls];
 if(!T){try{T=TREES[cls]=await fetch('builds/d4/tree/'+encodeURIComponent(cls)+'.json').then(r=>r.json())}catch(e){el.innerHTML='<p class="meta">Não consegui carregar a skill tree.</p>';return}}
 const tr=b.tree,rk=tr.rank,info=tr.info;const by={};T.nodes.forEach(n=>by[n.i]=n);
 let x0=1e9,y0=1e9,x1=-1e9,y1=-1e9;T.nodes.filter(n=>rk[n.i]>0||n.r===1).forEach(n=>{x0=Math.min(x0,n.x);y0=Math.min(y0,n.y);x1=Math.max(x1,n.x);y1=Math.max(y1,n.y)});
 const pad=420,W=x1-x0+pad*2,Hh=y1-y0+pad*2,X=x=>x-x0+pad,Y=y=>y-y0+pad;
 const on=id=>rk[id]>0;
 const lines=T.con.map(([a,c])=>{const A=by[a],B=by[c];if(!A||!B)return'';const lit=(on(a)||A.r)&&(on(c)||B.r)&&(on(a)||on(c));return `<line x1="${X(A.x)}" y1="${Y(A.y)}" x2="${X(B.x)}" y2="${Y(B.y)}" class="${lit?'on':''}"/>`}).join('');
 const step={};tr.order.forEach((o,i)=>{if(!(o[0] in step))step[o[0]]=i+1});
 const nodes=T.nodes.map(n=>{const a=on(n.i),I=info[n.i],x=X(n.x),y=Y(n.y);
  if(n.r)return `<circle cx="${x}" cy="${y}" r="${n.r===1?120:70}" class="rt${n.r===1?' big':''}"/>`;
  if(!a)return `<circle cx="${x}" cy="${y}" r="${I&&I.k==='skill'?95:60}" class="nd"/>`;
  const R=I&&I.k==='skill'?150:105;
  return `<g class="nd on" data-tn="${n.i}" tabindex="0" role="button" aria-label="${esc((I?I.n:'')+' '+rk[n.i]+' de '+(I?I.max:''))}"><circle cx="${x}" cy="${y}" r="${R+18}" class="ring"/>${I&&I.ico?`<image href="${esc(I.ico)}" x="${x-R}" y="${y-R}" width="${R*2}" height="${R*2}" clip-path="circle(50%)"/>`:''}<rect x="${x+R-90}" y="${y+R-110}" width="190" height="130" rx="30" class="rk"/><text x="${x+R+5}" y="${y+R-14}" class="rkt">${rk[n.i]}/${I?I.max:''}</text></g>`}).join('');
 const ord=tr.order.map((o,i)=>{const I=info[o[0]];return I?`<li data-tn="${o[0]}"><span class="tro">${i+1}</span>${I.ico?`<img src="${esc(I.ico)}" alt="" width="34" height="34" loading="lazy">`:''}<span><b>${esc(I.n)}</b>${I.of&&I.k==='mod'?`<small>upgrade de ${esc(I.of)}</small>`:I.k==='passive'?'<small>passiva</small>':'<small>skill</small>'}</span><em>+${o[1]}</em></li>`:''}).join('');
 el.innerHTML=`<div class="d4trw"><svg viewBox="0 0 ${Math.round(W)} ${Math.round(Hh)}" role="img" aria-label="Skill tree da build com os pontos marcados">${lines}${nodes}</svg></div>
  <p class="meta">Os nós com ícone são os que a build pega, com os pontos colocados (ex.: 5/5). Toque num nó para ver o nome. Abaixo está a ordem para colocar os ${tr.pts} pontos, como no guia.</p>
  <div class="d4trs" aria-live="polite"></div><ol class="d4tro">${ord}</ol>`;
 const show=id=>{const I=info[id];el.querySelector('.d4trs').innerHTML=I?`<b>${esc(I.n)}</b>${I.of&&I.k==='mod'?` · upgrade de ${esc(I.of)}`:''} · ${rk[id]}/${I.max} pontos`:'';el.querySelectorAll('[data-tn]').forEach(x=>x.classList.toggle('sel',x.dataset.tn==id))};
 el.addEventListener('click',e=>{const t=e.target.closest('[data-tn]');if(t)show(t.dataset.tn)});
 el.addEventListener('keydown',e=>{if((e.key==='Enter'||e.key===' ')&&e.target.closest('[data-tn]')){e.preventDefault();show(e.target.closest('[data-tn]').dataset.tn)}})};

/* ícone ao lado do nome de skills e itens nas listas */
const icoN=(x)=>x&&x.ico?`<img class="gbni" src="${esc(x.ico)}" alt="" width="40" height="40" loading="lazy">`:'';

/* ---------- PoE2: equipamento completo do guia (todas as fases e sets) ---------- */
const poeEq=(id,o={})=>`<div class="gdeq${o.pos!=null?' inph':''}" data-poeeq="${esc(id)}"${o.pos!=null?` data-pos="${o.pos}"`:''}><p class="meta">Carregando o equipamento…</p></div>`;
const drawEq=async el=>{let d=(window.__EQ||{})[el.dataset.poeeq];if(!d)try{d=await fetch('builds/eq/'+encodeURIComponent(el.dataset.poeeq)+'.json').then(r=>{if(!r.ok)throw 0;return r.json()})}catch(e){el.innerHTML='';return}
 const A=d.atlas,sp=o=>{if(o&&typeof o==='object'){if(A&&o.si!=null&&o.r)o.sp={f:A.f,c:A.c,r:A.r,i:o.si};Object.values(o).forEach(sp)}};sp(d.fases);
 const GA=d.gatlas;d.fases.forEach(f=>(f.gems||[]).forEach(st=>st.g.forEach(g=>[g.s,...g.sup].forEach(o=>{if(GA&&o.si!=null)o.sp={f:GA.f,c:GA.c,r:GA.r,i:o.si}}))));
 const P1=d.game==='poe1';const sets=d.fases.map(f=>({t:f.t,gems:f.gems,vars:f.sets.map(v=>({...v,p1:P1,extraT:P1?'Frascos (Flasks)':'Frascos e Patuás (Flasks e Charms)'}))}));
 const nV=sets.reduce((t,s)=>t+s.vars.length,0);
 el.innerHTML=`<p class="meta">${el.dataset.pos!=null?'<b>Todos os sets do guia.</b> Já abre na fase mais próxima desta; troque nos botões. ':''}${d.fases.length} fases e ${nV} sets montados pelo autor (${d.src==='mobalytics'?'Mobalytics':'Maxroll'}). Escolha a fase; se a fase tiver mais de um set, escolha o set; e use "Weapon set" para ver as armas de cada conjunto. Toque num item para ver os atributos. ${P1?'Itens tirados do Path of Building (PoB) do guia, com os nomes em inglês como aparecem no jogo; os valores dos atributos são a média de cada faixa.':'Abaixo do boneco ficam as gemas de cada etapa, com o que entra (+) e o que sai (−) em relação à etapa anterior. Nomes oficiais em português, com o original em inglês entre parênteses.'}</p>${doll('poe',sets,{tabsLabel:'Fase do equipamento',start:el.dataset.pos!=null?Math.round(+el.dataset.pos*(sets.length-1)):0})}`};

window.__gear={d4x,SOK,GAN,doll,d4doll,d4tree,poeEq,tip,icoN,pic,bind:(root,b)=>{root.querySelectorAll('[data-d4tree]').forEach(el=>drawTree(el,b));root.querySelectorAll('[data-poeeq]:not([data-done])').forEach(el=>{el.dataset.done=1;drawEq(el)})}};
})();
