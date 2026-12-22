/* Grimório Planner: cada conta monta as próprias builds, fase por fase, nos 5 jogos
   (Path of Exile 2, Path of Exile, Diablo IV, Diablo III e Diablo II: Resurrected).
   Tudo é escolhido de listas com ícone: itens (items/<jogo>.json), gemas e skills.
   Salva no Xano (tabela user_build) pelos endpoints planner/builds. */
(()=>{
const W=()=>document.getElementById('plw');
const esc=s=>String(s==null?'':s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const acc=()=>window.__acc||{};
const $=s=>document.getElementById(s);
const MAXB=50,MAXG=14;

/* ---------- jogos ---------- */
const POE_DOLL={cols:'var(--pA) var(--pB) var(--pA) var(--pB) var(--pA)',rows:'var(--pA) var(--pB) var(--pB) var(--pA)',
 s:[['w1','Arma',['arma'],[1,1,1,3]],['hm','Elmo',['elmo'],[3,1,1,1]],['o1','Mão secundária',['offhand','arma'],[5,1,1,3]],['r1','Anel',['anel'],[2,2,1,1]],['bd','Armadura',['armadura'],[3,2,1,2]],
  ['am','Amuleto',['amuleto'],[4,2,1,1]],['r2','Anel',['anel'],[4,3,1,1]],['gl','Luvas',['luvas'],[1,4,2,1]],['bt','Cinto',['cinto'],[3,4,1,1]],['bo','Botas',['botas'],[4,4,2,1]]]};
const ex=(p,l,c,n)=>Array.from({length:n},(_,i)=>[p+(i+1),n>1?l+' '+(i+1):l,c]);
const G={
 poe2:{nome:'Path of Exile 2',tag:'PoE 2',ico:'icons/poe2.png',
  fases:[['act1','Act 1','1–15'],['act2','Act 2','15–27'],['act3','Act 3','27–38'],['act4','Act 4','38–47'],['act5','Act 5','47–56'],['act6','Act 6','56–65'],['early','Early Endgame','65–80'],['end','Endgame','80–90'],['late','Late Endgame','90+']],
  doll:POE_DOLL,extra:[['Troca de armas',[['w2','Arma (set 2)',['arma']],['o2','Mão sec. (set 2)',['offhand','arma']]]],['Frascos e charms',[...ex('f','Frasco',['frasco'],2),...ex('c','Charm',['charm'],3)]],['Joias',ex('j','Joia',['joia'],6)]],
  sec:['gems','tree'],gemTxt:'Uma linha por skill, com as gemas de suporte (support) ligadas nela.'},
 poe1:{nome:'Path of Exile',tag:'PoE 1',ico:'icons/poe1.png',
  fases:[['a1','Acts 1–3','1–33'],['a4','Acts 4–6','33–55'],['a7','Acts 7–10','55–68'],['white','Mapas brancos','68–75'],['yellow','Mapas amarelos','75–85'],['red','Mapas vermelhos','85–92'],['uber','Pinnacle e Uber','92+']],
  doll:POE_DOLL,extra:[['Troca de armas',[['w2','Arma (set 2)',['arma']],['o2','Mão sec. (set 2)',['offhand','arma']]]],['Frascos',ex('f','Frasco',['frasco'],5)],['Joias',ex('j','Joia',['joia'],8)]],
  sec:['gems','tree'],gemTxt:'Uma linha por skill, com as gemas de suporte ligadas nela (o grupo de links).',
  cls:{Marauder:['Juggernaut','Berserker','Chieftain'],Duelist:['Slayer','Gladiator','Champion'],Ranger:['Deadeye','Pathfinder','Raider'],Shadow:['Assassin','Trickster','Saboteur'],Witch:['Occultist','Elementalist','Necromancer'],Templar:['Inquisitor','Hierophant','Guardian'],Scion:['Ascendant','Reliquarian','Luminary']}},
 d4:{nome:'Diablo IV',tag:'D4',ico:'icons/d4.png',
  fases:[['camp','Campanha','1–25'],['lv','Leveling','25–60'],['t14','Torment 1–4','60'],['pit','Pit e endgame','60+']],
  doll:{cols:'var(--pA) var(--pA) var(--pA)',rows:'repeat(5,var(--pA))',
   s:[['w1','Arma',['arma'],[1,1,1,1]],['w2','Mão secundária',['offhand','arma'],[1,2,1,1]],['w3','Arma 3',['arma'],[1,3,1,1]],['w4','Arma 4',['arma'],[1,4,1,1]],
    ['hm','Elmo',['elmo'],[2,1,1,1]],['ch','Peitoral',['armadura'],[2,2,1,1]],['gl','Luvas',['luvas'],[2,3,1,1]],['pa','Calças',['calca'],[2,4,1,1]],['bo','Botas',['botas'],[2,5,1,1]],
    ['am','Amuleto',['amuleto'],[3,1,1,1]],['r1','Anel',['anel'],[3,2,1,1]],['r2','Anel',['anel'],[3,3,1,1]]]},
  extra:[['Talismã (charms e selo)',[...ex('c','Charm',['charm'],6),['s1','Selo',['selo']]]]],
  sec:['skills'],skN:6,skTxt:'As 6 skills da barra.',
  cls:{Barbarian:[],Druid:[],Necromancer:[],Rogue:[],Sorcerer:[],Spiritborn:[],Paladin:[],Warlock:[]},
  hide:{w3:c=>c!=='Barbarian'&&c!=='Rogue',w4:c=>c!=='Barbarian'}},
 d3:{nome:'Diablo III',tag:'D3',ico:'icons/d3.png',
  fases:[['lv','Leveling','1–70'],['t','Torment e set inicial','70'],['gr','Greater Rifts','70+']],
  doll:{cols:'var(--pA) var(--pA) var(--pA)',rows:'repeat(5,var(--pA))',
   s:[['sh','Ombros',['ombros'],[1,1,1,1]],['hm','Elmo',['elmo'],[2,1,1,1]],['am','Amuleto',['amuleto'],[3,1,1,1]],['gl','Luvas',['luvas'],[1,2,1,1]],['ch','Peitoral',['armadura'],[2,2,1,1]],
    ['br','Braçadeiras',['bracadeiras'],[3,2,1,1]],['r1','Anel',['anel'],[1,3,1,1]],['bt','Cinto',['cinto'],[2,3,1,1]],['r2','Anel',['anel'],[3,3,1,1]],['w1','Arma',['arma'],[1,4,1,1]],
    ['pa','Calças',['calca'],[2,4,1,1]],['o1','Mão secundária',['offhand','arma'],[3,4,1,1]],['bo','Botas',['botas'],[2,5,1,1]]]},
  extra:[['Cubo de Kanai (poderes extraídos)',[['kw','Arma',['arma','offhand']],['ka','Armadura',['elmo','ombros','armadura','bracadeiras','luvas','cinto','calca','botas']],['kj','Joia',['anel','amuleto']]]],['Legendary Gems',ex('lg','Gema',['gema'],3)]],
  sec:['skills','pas'],skN:6,skTxt:'As 6 skills da barra, cada uma com a runa escolhida.',
  cls:{barbarian:[],crusader:[],demonhunter:[],monk:[],necromancer:[],witchdoctor:[],wizard:[]},
  clsN:{barbarian:'Bárbaro',crusader:'Cruzado',demonhunter:'Caçador de Demônios',monk:'Monge',necromancer:'Necromante',witchdoctor:'Feiticeiro',wizard:'Arcanista'}},
 d2:{nome:'Diablo II: Resurrected',tag:'D2R',ico:'icons/d2.png',
  fases:[['norm','Normal','1–40'],['nm','Nightmare','40–65'],['hell','Hell','65–85'],['end','Endgame','85+']],
  doll:POE_DOLL,extra:[['Troca de armas',[['w2','Arma (troca)',['arma']],['o2','Mão sec. (troca)',['offhand','arma']]]],['Charms',ex('c','Charm',['charm','joia'],6)],['Mercenário',[['mh','Elmo do merc',['elmo']],['mb','Armadura do merc',['armadura']],['mw','Arma do merc',['arma']]]]],
  sec:['skills'],skN:0,skTxt:'As skills em que você coloca pontos, com quantos pontos em cada uma.',
  cls:{Amazon:[],Assassin:[],Barbarian:[],Druid:[],Necromancer:[],Paladin:[],Sorceress:[],Warlock:[]}}};
const ORD=['poe2','poe1','d4','d3','d2'];
const RAR={mythic:'Mythic',unique:'Único',set:'Set',runeword:'Runeword',base:'Base',aspect:'Aspect',gem:'Gema',rune:'Runa',charm:'Charm',seal:'Selo',rare:'Raro',magic:'Mágico',normal:'Normal',txt:'Texto'};
const RCOL={mythic:'#d99bff',unique:'#e8a25a',set:'#6fd36f',runeword:'#e6c46a',rare:'#f3e37a',magic:'#8fa8ff',base:'#cfc8bd',normal:'#cfc8bd',aspect:'#f0a65a',gem:'#8fd6ff',rune:'#e6c46a',charm:'#e8a25a',seal:'#e8a25a',txt:'#cfc8bd'};
const pt=(g,c)=>(G[g].clsN&&G[g].clsN[c])||((window.__GPT||{})[g]||{})[c]||c;

/* ---------- dados (carregados só quando precisa) ---------- */
const CACHE={};
const getJ=u=>CACHE[u]||(CACHE[u]=fetch(u).then(r=>{if(!r.ok)throw 0;return r.json()}).catch(e=>{delete CACHE[u];throw e}));
let CLS2={};const clsLoad=getJ('passives-data.json').then(d=>{(d.cls||[]).forEach(c=>{CLS2[c.n]=c.asc||[]})}).catch(()=>{});
const clsOf=g=>g==='poe2'?CLS2:G[g].cls;
const IDX={};
const cat=g=>getJ('items/'+g+'.json').then(D=>{if(!IDX[g]){const m=new Map();D.it.forEach(r=>{const k=r[0].toLowerCase();if(!m.has(k))m.set(k,r)});IDX[g]=m}return D});
const icoCss=(D,i,px)=>{if(!D||i==null||i<0||!D.sh.length)return '';const s=D.sh[Math.floor(i/D.per)],p=i%D.per;return `background-image:url(${s});background-size:${D.cols*px}px auto;background-position:-${(p%D.cols)*px}px -${Math.floor(p/D.cols)*px}px`};
const ini=n=>esc(String(n||'?').replace(/^(the|a|o)\s+/i,'').slice(0,2));
const pic=(D,i,px,n,cls='')=>{const st=icoCss(D,i,px);return st?`<span class="pli ${cls}" aria-hidden="true" style="width:${px}px;height:${px}px;${st}"></span>`:`<span class="pli none ${cls}" aria-hidden="true" style="width:${px}px;height:${px}px">${ini(n)}</span>`};
/* gemas do PoE 2: sprites já usados no site (skills.webp / supports.webp, 24 colunas de 48px) */
let P2G=null;const p2g=()=>P2G||(P2G=Promise.all([getJ('skills-data.json'),getJ('supports-data.json')]).then(([sk,sp])=>{
 const row=(n,x,f,k,c)=>[n,'',k,c||'',x,f];
 const it=[...sk.filter(s=>s.t!==2).map(s=>row(s.n,s.x,'skills.webp','skill',s.c)),...sp.flatMap(s=>(s.lv&&s.lv.length?s.lv.map(l=>l[0]):[s.n]).map(n=>row(n,s.x,'supports.webp','support',s.c)))];
 return {it,poe2:1}}));
const gemCss=(r,px)=>r&&r[5]?`background-image:url(${r[5]});background-size:${24*px}px auto;background-position:-${(r[4]%24)*px}px -${Math.floor(r[4]/24)*px}px`:'';
/* listas de gemas/skills de cada jogo: {it:[[en,pt,cls|kind,tag,icone]], …} */
const SKF={poe1:'items/poe1-gems.json',d4:'items/d4-skills.json',d3:'items/d3-skills.json',d2:'items/d2-skills.json'};
const skl=g=>g==='poe2'?p2g():getJ(SKF[g]);
const skPic=(g,D,r,px,n)=>{if(g==='poe2'){const st=gemCss(r,px);return st?`<span class="pli gem" aria-hidden="true" style="width:${px}px;height:${px}px;${st}"></span>`:pic(null,-1,px,n)}return pic(D,r?r[4]:-1,px,n,g==='poe1'?'':'round')};
const skFind=(D,n)=>{if(!D._m){D._m=new Map();D.it.forEach(r=>{const k=r[0].toLowerCase();if(!D._m.has(k))D._m.set(k,r)})}return D._m.get(String(n||'').toLowerCase())};

/* ---------- estado ---------- */
let L=null,cur=null,dirty=false,fase='',busy=false,msg='',err=false,slotOn=null;
const blankF=lv=>({lv,gear:{},gems:[],sk:[],pas:[],nodes:[],tree:'',notes:''});
const blank=g=>({v:2,notas:'',fases:Object.fromEntries(G[g].fases.map(([k,,lv])=>[k,blankF(lv)]))});
const OLDSLOT={helm:'hm',body:'bd',gloves:'gl',boots:'bo',amulet:'am',ring1:'r1',ring2:'r2',belt:'bt',flask:'f1',charm:'c1',jewel:'j1'};
const normF=(f,lv)=>{const t=blankF(lv);if(!f||typeof f!=='object')return t;if(f.lv!=null)t.lv=String(f.lv);
 if(f.gear&&typeof f.gear==='object')for(const [k,v] of Object.entries(f.gear)){if(!v)continue;const kk=OLDSLOT[k]||k;t.gear[kk]=typeof v==='string'?{n:v,r:'txt'}:{n:String(v.n||''),r:String(v.r||''),nt:String(v.nt||''),asp:v.asp?String(v.asp):'',soc:Array.isArray(v.soc)?v.soc.map(String).slice(0,3):[]}}
 t.gems=Array.isArray(f.gems)?f.gems.slice(0,MAXG).map(g=>({s:String(g.s||''),sup:Array.isArray(g.sup)?g.sup.map(String).slice(0,6):String(g.sup||'').split(',').map(x=>x.trim()).filter(Boolean).slice(0,6)})):[];
 t.sk=Array.isArray(f.sk)?f.sk.slice(0,40).map(s=>({s:String(s.s||''),ru:String(s.ru||''),p:+s.p||0})):[];
 t.pas=Array.isArray(f.pas)?f.pas.map(String).slice(0,5):[];t.nodes=Array.isArray(f.nodes)?f.nodes.map(Number).filter(Number.isFinite).slice(0,400):[];
 t.tree=String(f.tree||'');t.notes=String(f.notes||'');return t};
const norm=b=>{const g=G[b&&b.game]?b.game:'poe2',d=b&&b.data&&typeof b.data==='object'?b.data:{},o=blank(g);o.notas=String(d.notas||'');
 G[g].fases.forEach(([k,,lv])=>{o.fases[k]=normF((d.fases||{})[k],lv)});
 return {id:b.id||null,title:String(b.title||''),cls:String(b.cls||''),asc:String(b.asc||''),game:g,updated_at:b.updated_at||0,data:o}};
const filled=f=>Object.keys(f.gear).length||f.gems.some(g=>g.s||g.sup.length)||f.sk.some(s=>s.s)||f.pas.some(Boolean)||f.nodes.length||f.tree||f.notes;
const when=t=>t?new Date(t).toLocaleString('pt-BR',{day:'2-digit',month:'2-digit',year:'numeric',hour:'2-digit',minute:'2-digit'}):'';
const errTxt=x=>{const m=x&&x.j&&(x.j.message||'');if(x&&x.st===401)return'Sua sessão expirou. Entre de novo.';if(x&&!x.st)return'Sem conexão. Confira a internet e tente de novo.';if(/Limite|nome/i.test(m))return m.replace(/^Param:\s*-\s*/,'');return'Não deu certo agora (erro '+(x&&x.st)+'). Tente de novo em instantes.'};
const say=(t,bad)=>{msg=t;err=!!bad;const e=$('plmsg');if(e){e.textContent=t;e.className='plmsg'+(bad?' bad':'')}};
const mark=()=>{dirty=true;const b=$('plsave');if(b)b.textContent='Salvar alterações';say('Há alterações não salvas.');tabMark()};
addEventListener('beforeunload',e=>{if(dirty){e.preventDefault();e.returnValue=''}});
const F=()=>cur.data.fases[fase];

/* ---------- seletor (itens, gemas, skills) ---------- */
let PK=null;
const pickClose=()=>{const o=$('plpk');if(o)o.remove();document.body.classList.remove('plpk-on');if(PK&&PK.back)try{PK.back.focus()}catch(_){}PK=null};
/* o: {title, load:()=>Promise<D>, rows:D=>[...], name:r=>, sub:r=>, picon:(D,r,px)=>, chips:[[val,label]], chip:(r,val)=>bool, onPick(r,D)} */
const pick=o=>{pickClose();PK={...o,q:'',c:'all',n:120,back:document.activeElement};document.body.classList.add('plpk-on');
 const w=document.createElement('div');w.id='plpk';w.className='plpk';w.setAttribute('role','dialog');w.setAttribute('aria-modal','true');w.setAttribute('aria-labelledby','plpkt');
 w.innerHTML=`<div class="plpkb"><div class="plpkh"><h3 id="plpkt">${esc(o.title)}</h3><button type="button" class="plx" id="plpkx" aria-label="Fechar">×</button></div>
  <input type="search" id="plpkq" placeholder="Buscar pelo nome (português ou inglês)" autocomplete="off" aria-label="Buscar">
  ${o.chips&&o.chips.length>1?`<div class="plpkc" role="group" aria-label="Filtro">${o.chips.map(([v,l],i)=>`<button type="button" data-c="${esc(v)}" aria-pressed="${i===0}">${esc(l)}</button>`).join('')}</div>`:''}
  <div id="plpkl" class="plpkl" role="listbox" aria-label="Resultados"><p class="meta">Carregando a lista…</p></div>${o.free?`<div class="plpkf"><button type="button" class="btn sm ghost" id="plpkfree">Não achei: escrever o nome</button></div>`:''}</div>`;
 w.addEventListener('click',e=>{if(e.target===w)pickClose()});
 w.addEventListener('keydown',e=>{if(e.key==='Escape'){e.stopPropagation();pickClose()}if(e.key==='Tab'){const f=[...w.querySelectorAll('button,input')].filter(x=>!x.disabled&&x.offsetParent);if(!f.length)return;const a=f[0],z=f[f.length-1];if(e.shiftKey&&document.activeElement===a){e.preventDefault();z.focus()}else if(!e.shiftKey&&document.activeElement===z){e.preventDefault();a.focus()}}});
 document.body.appendChild(w);const q=$('plpkq');q.focus();
 let D=null,t=0;const draw=()=>{if(!PK||!D)return;const s=PK.q.trim().toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'');
  const all=o.rows(D).filter(r=>(PK.c==='all'||o.chip(r,PK.c))&&(!s||(r[0]+' '+(r[1]||'')+' '+(o.sub?o.sub(r):'')).toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').includes(s)));
  const L=$('plpkl');if(!L)return;
  L.innerHTML=all.length?all.slice(0,PK.n).map((r,i)=>`<button type="button" role="option" class="plpki" data-i="${i}" style="--rc:${RCOL[o.rar?o.rar(r):'']||'#cfc8bd'}">${o.picon(D,r,40)}<span><b>${esc(o.name(r))}</b>${o.sub&&o.sub(r)?`<small>${esc(o.sub(r))}</small>`:''}</span></button>`).join('')+(all.length>PK.n?`<button type="button" class="btn sm ghost plmore" id="plpkm">Mostrar mais (${all.length-PK.n})</button>`:''):`<p class="meta">Nada encontrado com “${esc(PK.q)}”.</p>`;
  PK.cur=all;const m=$('plpkm');if(m)m.onclick=()=>{PK.n+=200;draw()}};
 $('plpkl').addEventListener('click',e=>{const b=e.target.closest('.plpki');if(!b||!PK)return;const r=PK.cur[+b.dataset.i],cb=o.onPick;pickClose();cb(r,D)});
 q.addEventListener('input',()=>{clearTimeout(t);t=setTimeout(()=>{if(PK){PK.q=q.value;PK.n=120;draw()}},120)});
 q.addEventListener('keydown',e=>{if(e.key==='Enter'){const b=w.querySelector('.plpki');if(b){e.preventDefault();b.click()}}});
 w.querySelectorAll('[data-c]').forEach(b=>b.onclick=()=>{PK.c=b.dataset.c;PK.n=120;w.querySelectorAll('[data-c]').forEach(x=>x.setAttribute('aria-pressed',String(x===b)));draw()});
 const fr=$('plpkfree');if(fr)fr.onclick=()=>{const v=(PK.q||'').trim()||prompt('Nome do item:')||'';const cb=o.onFree;pickClose();if(v.trim()&&cb)cb(v.trim())};
 o.load().then(d=>{D=d;draw()}).catch(()=>{const L=$('plpkl');if(L)L.innerHTML='<p class="meta">Não foi possível carregar a lista. Confira a internet e tente de novo.</p>'})};

const itemName=r=>r[1]||r[0];
const itemSub=r=>[r[1]&&r[1]!==r[0]?r[0]:'',RAR[r[3]]||'',r[4]].filter(Boolean).join(' · ');
const pickItem=(slot,label,cats)=>{const g=cur.game;
 const chips=[['all','Todos']];
 cat(g).then(D=>{const have=new Set(D.it.filter(r=>cats.includes(r[2])).map(r=>r[3]));['mythic','unique','set','runeword','base','charm','gem','rune','seal'].forEach(k=>{if(have.has(k))chips.push([k,RAR[k]+(k==='unique'||k==='base'?'s':k==='set'?'s':'')])});
  pick({title:'Escolher: '+label,load:()=>Promise.resolve(D),rows:D=>D.it.filter(r=>cats.includes(r[2])&&r[3]!=='aspect'&&(!r[5]||!cur.cls||r[5].split(',').includes(cur.cls))),
   name:itemName,sub:itemSub,rar:r=>r[3],picon:(D,r,px)=>pic(D,r[6],px,r[0]),chips,chip:(r,c)=>r[3]===c,free:1,
   onFree:n=>{F().gear[slot]={n,r:'txt',nt:'',asp:'',soc:[]};mark();drawDoll();openSlot(slot)},
   onPick:r=>{const o=F().gear[slot]||{};F().gear[slot]={n:r[0],r:r[3]==='base'?(o.r==='rare'||o.r==='magic'||o.r==='normal'?o.r:'rare'):r[3],nt:o.nt||'',asp:r[3]==='base'?o.asp||'':'',soc:o.soc||[]};mark();drawDoll();openSlot(slot)}})}).catch(()=>say('Não foi possível carregar a lista de itens.',true))};
const pickAspect=slot=>{const g=cur.game;pick({title:'Escolher o aspect',load:()=>cat(g),rows:D=>D.it.filter(r=>r[3]==='aspect'&&(!r[5]||!cur.cls||r[5].split(',').includes(cur.cls))),name:itemName,sub:r=>r[1]?r[0]:'',rar:()=>'aspect',picon:(D,r,px)=>`<span class="pli none asp" aria-hidden="true" style="width:${px}px;height:${px}px">✦</span>`,
 onPick:r=>{F().gear[slot].asp=r[0];mark();openSlot(slot)}})};
const pickSock=slot=>{const g=cur.game;pick({title:'Gema ou runa no soquete',load:()=>cat(g),rows:D=>D.it.filter(r=>r[2]==='gema'||r[2]==='runa'),name:itemName,sub:itemSub,rar:r=>r[3],picon:(D,r,px)=>pic(D,r[6],px,r[0]),chips:[['all','Todas'],['gem','Gemas'],['rune','Runas']],chip:(r,c)=>r[3]===c,
 onPick:r=>{const it=F().gear[slot];it.soc=(it.soc||[]).concat(r[0]).slice(0,3);mark();openSlot(slot)}})};

/* ---------- boneco ---------- */
let CD=null;
const allSlots=g=>[...G[g].doll.s.map(s=>[s[0],s[1],s[2]]),...G[g].extra.flatMap(e=>e[1])];
const slotDef=k=>allSlots(cur.game).find(s=>s[0]===k);
const cell=(k,lab,big)=>{const it=F().gear[k],r=it&&CD&&IDX[cur.game]?IDX[cur.game].get(it.n.toLowerCase()):null,rr=it?(it.r||(r&&r[3])||'txt'):'';
 const nm=it?(r?(r[1]||r[0]):it.n):'';
 return `<button type="button" class="plc${it?'':' empty'}${slotOn===k?' on':''}${big?'':' sm'}" data-slot="${k}" style="${it?`--rc:${RCOL[rr]||'#cfc8bd'}`:''}" aria-label="${esc(lab)}: ${it?esc(nm):'vazio'}">${it?(r&&r[6]>=0?pic(CD,r[6],big?56:40,r[0]):`<span class="pln">${esc(nm)}</span>`):`<small>${esc(lab)}</small>`}${it&&it.soc&&it.soc.length?`<i>${it.soc.length}</i>`:''}</button>`};
const dollHtml=()=>{const g=cur.game,d=G[g].doll,h=G[g].hide||{};
 return `<div class="pldoll"><div class="plgrid" style="grid-template-columns:${d.cols};grid-template-rows:${d.rows}">${d.s.filter(s=>!(h[s[0]]&&h[s[0]](cur.cls))).map(s=>`<div class="plgc" style="grid-area:${s[3][1]}/${s[3][0]}/span ${s[3][3]}/span ${s[3][2]}">${cell(s[0],s[1],1)}</div>`).join('')}</div>
  <div class="plext">${G[g].extra.map(([t,ss])=>`<div><small>${esc(t)}</small><div>${ss.map(s=>cell(s[0],s[1],0)).join('')}</div></div>`).join('')}</div></div><div id="plslot" class="plslot" aria-live="polite"></div>`};
const drawDoll=()=>{const w=$('pldollw');if(!w)return;w.innerHTML=dollHtml();if(slotOn)openSlot(slotOn,true)};
const openSlot=(k,quiet)=>{slotOn=k;const box=$('plslot');if(!box)return;document.querySelectorAll('.plc').forEach(c=>c.classList.toggle('on',c.dataset.slot===k));
 const d=slotDef(k);if(!d){box.innerHTML='';return}const it=F().gear[k],g=cur.game,r=it&&IDX[g]?IDX[g].get(it.n.toLowerCase()):null;
 const isBase=it&&(it.r==='rare'||it.r==='magic'||it.r==='normal'||(r&&r[3]==='base'));
 box.innerHTML=`<div class="plsl" style="--rc:${it?RCOL[it.r]||'#cfc8bd':'rgba(255,255,255,.2)'}"><div class="plslh">${it?(r&&r[6]>=0?pic(CD,r[6],64,r[0]):pic(null,-1,64,it.n)):pic(null,-1,64,d[1])}<div><small>${esc(d[1])}</small>
  <b>${it?esc(r?(r[1]||r[0]):it.n):'Vazio'}</b>${it?`<small>${esc([r&&r[1]&&r[1]!==r[0]?r[0]:'',r?(r[4]||''):'',RAR[it.r]||''].filter(Boolean).join(' · '))}</small>`:''}</div></div>
  <div class="plslb"><button type="button" class="btn sm" data-act="pick">${it?'Trocar item':'Escolher item'}</button>${it?`<button type="button" class="btn sm ghost" data-act="clr">Tirar</button>`:''}${k!=='w1'&&!it&&prevHas(k)?`<button type="button" class="btn sm ghost" data-act="prev">Usar o da fase anterior</button>`:''}</div>
  ${it&&isBase?`<label class="plf"><span>Raridade</span><select data-act="rar">${['rare','magic','normal'].map(x=>`<option value="${x}"${it.r===x?' selected':''}>${RAR[x]}</option>`).join('')}</select></label>`:''}
  ${it&&g==='d4'&&(isBase||it.r==='txt')?`<div class="plf"><span>Aspect (lendário)</span><div class="plchips">${it.asp?`<span class="plchip asp">✦ ${esc(aspPt(it.asp))}<button type="button" data-act="aspx" aria-label="Tirar o aspect">×</button></span>`:''}<button type="button" class="btn sm ghost" data-act="asp">${it.asp?'Trocar aspect':'+ Aspect'}</button></div></div>`:''}
  ${it&&g==='d4'?`<div class="plf"><span>Soquetes (gemas e runas)</span><div class="plchips">${(it.soc||[]).map((s,i)=>{const q=IDX.d4&&IDX.d4.get(s.toLowerCase());return `<span class="plchip">${q?pic(CD,q[6],22,s):''}${esc(q?(q[1]||q[0]):s)}<button type="button" data-soc="${i}" aria-label="Tirar">×</button></span>`}).join('')}${(it.soc||[]).length<3?`<button type="button" class="btn sm ghost" data-act="soc">+ Gema/runa</button>`:''}</div></div>`:''}
  ${it?`<label class="plf"><span>O que procurar neste item (opcional)</span><textarea data-act="nt" rows="2" maxlength="600" placeholder="ex.: vida, resistências, +1 nas skills">${esc(it.nt||'')}</textarea></label>`:''}</div>`;
 box.onclick=e=>{const b=e.target.closest('[data-act],[data-soc]');if(!b)return;const a=b.dataset.act,f=F();
  if(a==='pick')pickItem(k,d[1],d[2]);
  else if(a==='clr'){delete f.gear[k];mark();drawDoll();openSlot(k)}
  else if(a==='prev'){const p=prevF();if(p&&p.gear[k]){f.gear[k]=JSON.parse(JSON.stringify(p.gear[k]));mark();drawDoll();openSlot(k)}}
  else if(a==='asp')pickAspect(k);else if(a==='aspx'){f.gear[k].asp='';mark();openSlot(k)}
  else if(a==='soc')pickSock(k);else if(b.dataset.soc!=null){f.gear[k].soc.splice(+b.dataset.soc,1);mark();openSlot(k)}};
 box.onchange=e=>{if(e.target.dataset.act==='rar'){F().gear[k].r=e.target.value;mark();drawDoll()}};
 box.oninput=e=>{if(e.target.dataset.act==='nt'){F().gear[k].nt=e.target.value;mark()}};
 if(!quiet&&matchMedia('(max-width:700px)').matches)box.scrollIntoView({behavior:'smooth',block:'nearest'})};
const aspPt=n=>{const r=IDX.d4&&IDX.d4.get(String(n).toLowerCase());return r?(r[1]||r[0]):n};
const prevF=()=>{const a=G[cur.game].fases,i=a.findIndex(x=>x[0]===fase);return i>0?cur.data.fases[a[i-1][0]]:null};
const prevHas=k=>{const p=prevF();return !!(p&&p.gear[k])};

/* ---------- gemas (PoE 2 e PoE 1) ---------- */
let SD=null;
const gemChip=(n,kind,i,j)=>{const r=SD&&skFind(SD,n);return `<span class="plchip ${kind}">${skPic(cur.game,SD,r,24,n)}<span>${esc(r&&r[1]?r[1]:n)}</span><button type="button" data-gx="${i}" data-gj="${j}" aria-label="Tirar ${esc(n)}">×</button></span>`};
const gemsHtml=()=>{const f=F();return `<div id="plgems">${f.gems.map((g,i)=>`<div class="plgrow"><div class="plgsk">${g.s?`<button type="button" class="plgs" data-gs="${i}">${skPic(cur.game,SD,SD&&skFind(SD,g.s),40,g.s)}<b>${esc((SD&&skFind(SD,g.s)||[])[1]||g.s)}</b></button>`:`<button type="button" class="btn sm" data-gs="${i}">Escolher a skill</button>`}
  <button type="button" class="plx" data-gdel="${i}" aria-label="Tirar a linha ${i+1}">×</button></div>
  <div class="plchips">${g.sup.map((s,j)=>gemChip(s,'sup',i,j)).join('')}${g.sup.length<6?`<button type="button" class="btn sm ghost" data-gsup="${i}">+ Suporte</button>`:''}</div></div>`).join('')}</div>
  <button type="button" class="btn sm" id="pladdg"${f.gems.length>=MAXG?' disabled':''}>+ Gema de skill</button>`};
const gemSrc=kind=>({title:kind==='skill'?'Escolher a gema de skill':'Escolher a gema de suporte',load:()=>skl(cur.game).then(D=>{SD=D;return D}),
 rows:D=>D.it.filter(r=>r[2]===kind),name:r=>r[1]||r[0],sub:r=>[r[1]?r[0]:'',String(r[3]||'').split('|').slice(-1)[0]].filter(Boolean).join(' · '),rar:()=>'gem',picon:(D,r,px)=>skPic(cur.game,D,r,px,r[0]),
 chips:cur.game==='poe1'?[['all','Todas'],['red','Força (vermelhas)'],['green','Destreza (verdes)'],['blue','Inteligência (azuis)']]:[['all','Todas'],['r','Força'],['g','Destreza'],['b','Inteligência']],
 chip:(r,c)=>String(r[3]).split('|')[0].includes(c)});
const bindGems=()=>{const box=$('plgemsw');if(!box)return;
 box.onclick=e=>{const b=e.target.closest('button');if(!b)return;const f=F();
  if(b.id==='pladdg'){if(f.gems.length>=MAXG)return;pick({...gemSrc('skill'),onPick:r=>{f.gems.push({s:r[0],sup:[]});mark();redrawGems()}});return}
  if(b.dataset.gs!=null){const i=+b.dataset.gs;pick({...gemSrc('skill'),onPick:r=>{f.gems[i].s=r[0];mark();redrawGems()}});return}
  if(b.dataset.gsup!=null){const i=+b.dataset.gsup;pick({...gemSrc('support'),onPick:r=>{if(!f.gems[i].sup.includes(r[0]))f.gems[i].sup.push(r[0]);mark();redrawGems()}});return}
  if(b.dataset.gdel!=null){f.gems.splice(+b.dataset.gdel,1);mark();redrawGems();return}
  if(b.dataset.gx!=null){f.gems[+b.dataset.gx].sup.splice(+b.dataset.gj,1);mark();redrawGems()}}};
const redrawGems=()=>{const w=$('plgemsw');if(w){w.innerHTML=gemsHtml()}};

/* ---------- skills (D4, D3, D2) e passivas do D3 ---------- */
const skillOK=r=>!cur.cls||r[2]===cur.cls;
const skSrc=(kind)=>({title:kind==='passive'?'Escolher a passiva':'Escolher a skill',load:()=>skl(cur.game).then(D=>{SD=D;return D}),
 rows:D=>D.it.filter(r=>skillOK(r)&&(cur.game!=='d3'||String(r[3]).startsWith(kind))),name:r=>r[1]||r[0],
 sub:r=>[r[1]?r[0]:'',cur.cls?'':pt(cur.game,r[2]),skTag(r)].filter(Boolean).join(' · '),rar:()=>'gem',picon:(D,r,px)=>skPic(cur.game,D,r,px,r[0])});
const D4TAG={Basic:'Básica',Core:'Principal',Defensive:'Defensiva',Ultimate:'Suprema',Mastery:'Maestria',Conjuration:'Conjuração',Brawling:'Luta',Weapon_Mastery:'Maestria com armas',Subterfuge:'Subterfúgio',Agility:'Agilidade',Imbuements:'Imbuições',Wrath:'Ira',Companion:'Companheiro',Macabre:'Macabra',Corpse:'Cadáver',Curse:'Maldição',Minion:'Lacaio',Focus:'Foco',Potency:'Potência',Valor:'Valor',Justice:'Justiça',Aura:'Aura',Archfiend:'Arquidemônio',Sigil:'Sigilo'};
const skTag=r=>{const t=String(r[3]||'');if(cur.game==='d4')return D4TAG[t]||t.replace(/_/g,' ');if(cur.game==='d2')return t.split('|')[0]+(t.split('|')[1]?' · nível '+t.split('|')[1]:'');return ''};
const runeOf=(n,ru)=>{if(!SD||!SD.ru)return ru;const r=skFind(SD,n);if(!r)return ru;const i=SD.it.indexOf(r),x=(SD.ru[i]||[]).find(z=>z[0]===ru);return x?(x[2]||x[1]):ru};
const skillsHtml=()=>{const g=cur.game,f=F(),N=G[g].skN;
 if(g==='d2')return `<div class="plsk2">${f.sk.map((s,i)=>{const r=SD&&skFind(SD,s.s);return `<div class="plskr">${skPic(g,SD,r,40,s.s)}<b>${esc(r&&r[1]||s.s)}</b><label class="plpts"><span>Pontos</span><input type="number" min="0" max="20" inputmode="numeric" data-skp="${i}" value="${s.p||''}"></label><button type="button" class="plx" data-skdel="${i}" aria-label="Tirar ${esc(s.s)}">×</button></div>`}).join('')}</div>
  <button type="button" class="btn sm" data-skadd="1">+ Skill</button> <span class="meta">Total: ${f.sk.reduce((t,s)=>t+(+s.p||0),0)} pontos</span>`;
 while(f.sk.length<N)f.sk.push({s:'',ru:'',p:0});
 const bar=`<div class="plbar6">${f.sk.slice(0,N).map((s,i)=>{const r=SD&&skFind(SD,s.s);return `<div class="plsks"><button type="button" class="plskb${s.s?'':' empty'}" data-sk="${i}" aria-label="Skill ${i+1}: ${esc(s.s||'vazia')}">${s.s?skPic(g,SD,r,48,s.s):`<span aria-hidden="true">+</span>`}</button><small>${esc(s.s?(r&&r[1]||s.s):'Skill '+(i+1))}</small>${g==='d3'&&s.s?`<select data-ru="${i}" aria-label="Runa de ${esc(s.s)}"><option value="">Runa…</option>${((SD&&SD.ru&&r&&SD.ru[SD.it.indexOf(r)])||[]).map(x=>`<option value="${x[0]}"${s.ru===x[0]?' selected':''}>${esc(x[2]||x[1])}</option>`).join('')}</select>`:''}${s.s?`<button type="button" class="plmini" data-skclr="${i}" aria-label="Tirar a skill ${i+1}">×</button>`:''}</div>`}).join('')}</div>`;
 const pas=g==='d3'?`<h4>Passivas</h4><div class="plbar6 p4">${[0,1,2,3].map(i=>{const n=f.pas[i]||'',r=SD&&skFind(SD,n);return `<div class="plsks"><button type="button" class="plskb${n?'':' empty'}" data-pas="${i}" aria-label="Passiva ${i+1}: ${esc(n||'vazia')}">${n?skPic(g,SD,r,48,n):'<span aria-hidden="true">+</span>'}</button><small>${esc(n?(r&&r[1]||n):'Passiva '+(i+1))}</small>${n?`<button type="button" class="plmini" data-pasclr="${i}" aria-label="Tirar a passiva ${i+1}">×</button>`:''}</div>`}).join('')}</div>`:'';
 return bar+pas};
const bindSkills=()=>{const box=$('plskw');if(!box)return;
 box.onclick=e=>{const b=e.target.closest('button');if(!b)return;const f=F();
  if(!cur.cls&&(b.dataset.sk!=null||b.dataset.skadd||b.dataset.pas!=null)){say('Escolha a classe primeiro: a lista de skills depende dela.',true);$('plc').focus();return}
  if(b.dataset.sk!=null){const i=+b.dataset.sk;pick({...skSrc('skill'),onPick:r=>{f.sk[i]={s:r[0],ru:'',p:0};mark();redrawSkills()}})}
  else if(b.dataset.skclr!=null){f.sk[+b.dataset.skclr]={s:'',ru:'',p:0};mark();redrawSkills()}
  else if(b.dataset.pas!=null){const i=+b.dataset.pas;pick({...skSrc('passive'),onPick:r=>{f.pas[i]=r[0];mark();redrawSkills()}})}
  else if(b.dataset.pasclr!=null){f.pas[+b.dataset.pasclr]='';mark();redrawSkills()}
  else if(b.dataset.skadd){pick({...skSrc('skill'),onPick:r=>{if(!f.sk.some(s=>s.s===r[0]))f.sk.push({s:r[0],ru:'',p:1});mark();redrawSkills()}})}
  else if(b.dataset.skdel!=null){f.sk.splice(+b.dataset.skdel,1);mark();redrawSkills()}};
 box.onchange=e=>{const t=e.target;if(t.dataset.ru!=null){F().sk[+t.dataset.ru].ru=t.value;mark()}};
 box.oninput=e=>{const t=e.target;if(t.dataset.skp!=null){F().sk[+t.dataset.skp].p=Math.max(0,Math.min(20,+t.value||0));mark();const m=box.querySelector('.meta');if(m)m.textContent='Total: '+F().sk.reduce((a,s)=>a+(+s.p||0),0)+' pontos'}}};
const redrawSkills=()=>{const w=$('plskw');if(w)w.innerHTML=skillsHtml()};

/* ---------- árvore de passivas ---------- */
const treeHtml=()=>{const f=F(),g=cur.game;
 return `${g==='poe2'?`<div class="pltree"><p class="meta">Toque nos nós para marcar o caminho da árvore nesta fase. ${f.nodes.length?`<b>${f.nodes.length}</b> pontos marcados.`:''}</p><button type="button" class="btn sm" id="pltreeo">${f.nodes.length?'Editar a árvore':'Abrir a árvore'}</button>${f.nodes.length?` <button type="button" class="btn sm ghost" id="pltreec">Limpar</button>`:''}<div id="pltreebox"></div></div>`:''}
 <label class="plf"><span>${g==='poe2'?'Observações sobre a árvore (opcional)':'Nós e keystones para pegar nesta fase'}</span><textarea id="pltree" rows="2" maxlength="2000">${esc(f.tree)}</textarea></label>`};

/* ---------- telas ---------- */
const head=(t,lede)=>`<h1 class="hh">${t}</h1>${lede?`<p class="lede">${lede}</p>`:''}`;
const drawOff=()=>{const a=acc();W().innerHTML=head('Grimório Planner','Monte as suas builds de Path of Exile 2, Path of Exile, Diablo IV, Diablo III e Diablo II, fase por fase: itens, gemas ou skills e árvore, tudo escolhido de listas com ícone.')+
 (a.on?`<div class="callout"><p>O Planner salva as builds na sua conta. Entre ou crie uma conta grátis para começar.</p><p><button type="button" class="btn" id="pllogin">Entrar ou criar conta</button></p></div>`:`<div class="callout"><p>As contas ainda não estão ligadas neste site.</p></div>`);
 const b=$('pllogin');if(b)b.onclick=()=>a.open()};
const tagG=g=>`<span class="tag r">${esc(G[g].tag)}</span>`;
const drawList=()=>{const w=W();
 w.innerHTML=head('Grimório Planner','Suas builds, fase por fase, nos 5 jogos. Só você vê as builds que cria aqui.')+
 `<div class="plbar"><button type="button" class="btn" id="plnew"${L&&L.length>=MAXB?' disabled':''}>+ Nova build</button><span class="meta">${L?L.length:0} de ${MAXB} builds</span></div><p id="plmsg" class="plmsg${err?' bad':''}" role="status">${esc(msg)}</p>`+
 (L&&L.length?`<div class="pllist">${L.map(b=>{const n=G[b.game].fases.filter(([k])=>filled(b.data.fases[k])).length;return `<a class="card plcard" href="#/planner/${b.id}"><div class="tags">${tagG(b.game)}${b.cls?`<span class="tag">${esc(pt(b.game,b.cls))}</span>`:''}${b.asc?`<span class="tag">${esc(pt(b.game,b.asc))}</span>`:''}</div><h3>${esc(b.title)}</h3><p class="meta">${n} de ${G[b.game].fases.length} fases preenchidas · salva em ${esc(when(b.updated_at))}</p><span class="bc-go">Abrir →</span></a>`}).join('')}</div>`:
 `<div class="empty-meta"><p><b>Você ainda não tem builds no Planner.</b> Comece com “Nova build”: escolha o jogo, dê um nome, escolha a classe e monte cada fase.</p></div>`);
 $('plnew').onclick=()=>{history.pushState(null,'','#/planner/nova');drawGame()}};
const drawGame=()=>{const w=W();w.innerHTML=`<p><a href="#/planner">← Minhas builds</a></p>`+head('Nova build','Para qual jogo é a build?')+
 `<div class="plgames">${ORD.map(g=>`<button type="button" class="card plgame" data-g="${g}"><img src="${esc(G[g].ico)}" alt="" width="44" height="44" onerror="this.style.visibility='hidden'"><b>${esc(G[g].nome)}</b><small>${G[g].fases.length} fases · ${G[g].fases.map(f=>f[1]).slice(0,3).join(', ')}…</small></button>`).join('')}</div>`;
 w.querySelectorAll('[data-g]').forEach(b=>b.onclick=()=>{cur=norm({title:'',game:b.dataset.g});dirty=false;fase=G[cur.game].fases[0][0];msg='';slotOn=null;drawEd()});
 const f=w.querySelector('[data-g]');if(f)f.focus()};

const faseHtml=()=>{const g=cur.game,f=F(),A=G[g].fases,ix=A.findIndex(x=>x[0]===fase),S=G[g].sec;
 return `<div class="plfase" role="tabpanel" id="plpanel" aria-labelledby="pltab-${fase}">
 <div class="plrow"><label class="plf"><span>Levels desta fase</span><input id="pllv" value="${esc(f.lv)}" maxlength="20"></label>${ix>0?`<button type="button" class="btn sm" id="plcopy">Copiar tudo de ${esc(A[ix-1][1])}</button>`:''}</div>
 <h3>Equipamento</h3><p class="meta">Toque num espaço para escolher o item. A lista mostra só o que cabe ali, com o nome em português e em inglês.</p>
 <div id="pldollw">${dollHtml()}</div>
 ${S.includes('gems')?`<h3>Gemas</h3><p class="meta">${esc(G[g].gemTxt)}</p><div id="plgemsw">${gemsHtml()}</div>`:''}
 ${S.includes('skills')?`<h3>Skills</h3><p class="meta">${esc(G[g].skTxt)}${cur.cls?'':' Escolha a classe acima para ver as skills dela.'}</p><div id="plskw">${skillsHtml()}</div>`:''}
 ${S.includes('tree')?`<h3>Árvore de passivas</h3><div id="pltreew">${treeHtml()}</div>`:''}
 <h3>Notas da fase</h3><label class="plf"><span>Como jogar, chefes, dicas</span><textarea id="plnotes" rows="3" maxlength="3000">${esc(f.notes)}</textarea></label></div>`};

const drawEd=()=>{const w=W(),b=cur,g=b.game,C=clsOf(g);
 w.innerHTML=`<p><a href="#/planner" id="plback">← Minhas builds</a></p>`+`<h1 class="hh">${b.id?esc(b.title||'Build sem nome'):'Nova build'} ${tagG(g)}</h1>`+
 `<div class="plhead"><label class="plf wide"><span>Nome da build</span><input id="plt" value="${esc(b.title)}" maxlength="80" placeholder="ex.: Minha Cyclone"></label>
 <label class="plf"><span>Classe</span><select id="plc"><option value="">Escolha</option>${Object.keys(C).map(c=>`<option value="${esc(c)}"${b.cls===c?' selected':''}>${esc(pt(g,c))}${pt(g,c)!==c?' ('+esc(c)+')':''}</option>`).join('')}</select></label>
 ${Object.values(C).some(a=>a.length)?`<label class="plf"><span>Ascendancy</span><select id="pla"><option value="">Escolha</option>${(C[b.cls]||[]).map(a=>`<option value="${esc(a)}"${b.asc===a?' selected':''}>${esc(pt(g,a))}${pt(g,a)!==a?' ('+esc(a)+')':''}</option>`).join('')}</select></label>`:''}
 <label class="plf wide"><span>Notas gerais da build</span><textarea id="pln" rows="2" maxlength="3000">${esc(b.data.notas)}</textarea></label></div>
 <div class="pltabs" role="tablist" aria-label="Fases da build">${G[g].fases.map(([k,t,lv])=>`<button type="button" role="tab" id="pltab-${k}" aria-controls="plpanel" aria-selected="${k===fase}" tabindex="${k===fase?0:-1}" data-f="${k}" class="${filled(b.data.fases[k])?'has':''}"><b>${esc(t)}</b><small>${esc(b.data.fases[k].lv||lv)}</small></button>`).join('')}</div>
 <div id="plbody">${faseHtml()}</div>
 <div class="plsave"><button type="button" class="btn" id="plsave">${b.id&&!dirty?'Salvo':'Salvar'}</button>${b.id?`<button type="button" class="btn ghost" id="pldel">Apagar build</button>`:''}<p id="plmsg" class="plmsg${err?' bad':''}" role="status">${esc(msg)}</p></div>`;
 bindEd();warm()};
/* carrega catálogo e lista de skills e redesenha com os ícones */
const warm=()=>{const g=cur.game;Promise.all([cat(g).then(D=>{CD=D}),G[g].sec.some(s=>s==='gems'||s==='skills')?skl(g).then(D=>{SD=D}):0]).then(()=>{if(!cur||cur.game!==g)return;drawDoll();redrawGems();redrawSkills()}).catch(()=>{})};

const bindEd=()=>{const b=cur;
 $('plback').onclick=e=>{if(dirty&&!confirm('Sair sem salvar as alterações?')){e.preventDefault();return}dirty=false};
 $('plt').oninput=e=>{cur.title=e.target.value;mark()};
 $('plc').onchange=e=>{cur.cls=e.target.value;cur.asc='';const a=$('pla');if(a)a.innerHTML='<option value="">Escolha</option>'+(clsOf(cur.game)[cur.cls]||[]).map(x=>`<option value="${esc(x)}">${esc(pt(cur.game,x))}</option>`).join('');mark();slotOn=null;$('plbody').innerHTML=faseHtml();bindFase();warm()};
 const a=$('pla');if(a)a.onchange=e=>{cur.asc=e.target.value;mark()};
 $('pln').oninput=e=>{cur.data.notas=e.target.value;mark()};
 document.querySelectorAll('.pltabs [data-f]').forEach(t=>{t.onclick=()=>{fase=t.dataset.f;slotOn=null;document.querySelectorAll('.pltabs [data-f]').forEach(x=>{x.setAttribute('aria-selected',String(x===t));x.tabIndex=x===t?0:-1});$('plbody').innerHTML=faseHtml();bindFase()};
  t.onkeydown=e=>{if(e.key!=='ArrowRight'&&e.key!=='ArrowLeft')return;const A=[...document.querySelectorAll('.pltabs [data-f]')],i=A.indexOf(t),n=A[(i+(e.key==='ArrowRight'?1:A.length-1))%A.length];n.focus();n.click()}});
 $('plsave').onclick=save;if($('pldel'))$('pldel').onclick=del;bindFase()};

const tabMark=()=>{const t=document.getElementById('pltab-'+fase);if(t&&cur){t.classList.toggle('has',!!filled(F()));t.querySelector('small').textContent=F().lv||''}};
const bindFase=()=>{const f=F();
 $('pllv').oninput=e=>{f.lv=e.target.value;mark()};
 $('plnotes').oninput=e=>{f.notes=e.target.value;mark()};
 const tr=()=>{const t=$('pltree');if(t)t.oninput=e=>{f.tree=e.target.value;mark()};const o=$('pltreeo');if(o)o.onclick=openTree;const c=$('pltreec');if(c)c.onclick=()=>{if(!confirm('Tirar todos os pontos marcados nesta fase?'))return;f.nodes=[];mark();$('pltreew').innerHTML=treeHtml();tr()}};tr();
 $('pldollw').onclick=e=>{const c=e.target.closest('[data-slot]');if(!c)return;const k=c.dataset.slot;if(!F().gear[k])pickItem(k,slotDef(k)[1],slotDef(k)[2]);openSlot(k)};
 bindGems();bindSkills();
 const c=$('plcopy');if(c)c.onclick=()=>{const p=prevF();if(!p)return;if(filled(f)&&!confirm('Isto troca tudo desta fase (itens, gemas, skills, árvore e notas) pelo da fase anterior. Continuar?'))return;
  const lv=f.lv;cur.data.fases[fase]=Object.assign(JSON.parse(JSON.stringify(p)),{lv});slotOn=null;$('plbody').innerHTML=faseHtml();bindFase();mark()}};

/* ---------- árvore do PoE 2 (clicável) ---------- */
const openTree=()=>{const box=$('pltreebox');if(!box)return;if(!window.__plTree){box.innerHTML='<p class="meta">A árvore clicável não carregou. Recarregue a página.</p>';return}
 box.innerHTML='<p class="meta">Carregando a árvore…</p>';
 window.__plTree(box,{cls:cur.cls,asc:cur.asc,nodes:F().nodes.slice(),prev:(prevF()||{}).nodes||[],onChange:ids=>{F().nodes=ids;mark();const m=$('pltreew').querySelector('.meta b');if(m)m.textContent=ids.length}})};

const body=()=>{const d=JSON.parse(JSON.stringify(cur.data));G[cur.game].fases.forEach(([k])=>{const f=d.fases[k];f.gems=f.gems.filter(g=>g.s||g.sup.length);f.sk=f.sk.filter(s=>s.s);f.pas=f.pas.filter(Boolean)});return{game:cur.game,title:cur.title.trim(),cls:cur.cls,asc:cur.asc,data:d}};
const save=async()=>{if(busy)return;const a=acc(),bt=$('plsave');
 if(!cur.title.trim()){say('Dê um nome para a build antes de salvar.',true);$('plt').focus();return}
 busy=true;bt.disabled=true;say('Salvando…');
 try{const r=cur.id?await a.api('/planner/builds/'+encodeURIComponent(cur.id),{method:'PUT',auth:1,body:body()}):await a.api('/planner/builds',{method:'POST',auth:1,body:body()});
  const n=norm(r);const was=cur.id;cur.id=n.id;cur.updated_at=n.updated_at;dirty=false;
  if(L){const i=L.findIndex(x=>x.id===n.id);i>=0?L[i]=n:L.unshift(n);L.sort((x,y)=>(y.updated_at||0)-(x.updated_at||0))}
  if(!was)history.replaceState(null,'','#/planner/'+n.id);
  const h=document.querySelector('#plw h1');if(h)h.firstChild.textContent=cur.title+' ';bt.textContent='Salvo';say('Build salva na sua conta às '+new Date().toLocaleTimeString('pt-BR',{hour:'2-digit',minute:'2-digit'})+'.');
  if(!was&&!$('pldel')){const d=document.createElement('button');d.type='button';d.className='btn ghost';d.id='pldel';d.textContent='Apagar build';d.onclick=del;bt.after(d)}}
 catch(x){say(errTxt(x),true)}finally{busy=false;bt.disabled=false}};
const del=async()=>{if(!cur||!cur.id||busy)return;if(!confirm('Apagar a build “'+cur.title+'”? Não dá para desfazer.'))return;busy=true;
 try{await acc().api('/planner/builds/'+encodeURIComponent(cur.id),{method:'DELETE',auth:1});if(L)L=L.filter(x=>x.id!==cur.id);dirty=false;cur=null;msg='Build apagada.';err=false;location.hash='#/planner'}
 catch(x){say(errTxt(x),true)}finally{busy=false}};

const load=async()=>{const w=W();w.innerHTML=head('Grimório Planner')+'<p class="meta">Carregando as suas builds…</p>';
 try{L=((await acc().api('/planner/builds',{auth:1}))||[]).map(norm);return true}catch(x){w.innerHTML=head('Grimório Planner')+`<div class="callout"><p>${esc(errTxt(x))}</p><p><button type="button" class="btn" id="plre">Tentar de novo</button></p></div>`;$('plre').onclick=()=>draw(sub);return false}};

let sub='';
const draw=async s=>{sub=s||'';const a=acc();if(!W())return;await clsLoad;pickClose();
 if(!a.user||!a.user()){L=null;cur=null;dirty=false;drawOff();return}
 if(!L&&!(await load()))return;
 if(!sub){if(dirty&&cur&&!confirm('Você tem alterações não salvas. Sair mesmo assim?')){history.pushState(null,'','#/planner/'+(cur.id||'nova'));return}cur=null;dirty=false;drawList();msg='';return}
 if(sub==='nova'){if(!cur||cur.id){drawGame();return}drawEd();return}
 if(cur&&String(cur.id)===sub){drawEd();return}
 const b=L.find(x=>String(x.id)===sub);if(!b){msg='Essa build não existe mais.';err=true;history.replaceState(null,'','#/planner');sub='';drawList();return}
 cur=JSON.parse(JSON.stringify(b));fase=G[cur.game].fases[0][0];dirty=false;msg='';err=false;slotOn=null;drawEd()};
window.__drawPlanner=draw;
/* para testes e para o painel: monta o editor sem conta */
window.__plDemo=g=>{cur=norm({title:'Teste',game:g||'poe2'});fase=G[cur.game].fases[0][0];dirty=false;slotOn=null;drawEd()};
addEventListener('poe2-acc',()=>{const a=acc();if(document.body.dataset.view!=='planner')return;const u=a.user&&a.user();if(!u||!L)draw(sub)});
if(window.__plPend!=null){const p=window.__plPend;window.__plPend=null;draw(p)}
})();
