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
/* posições [coluna,linha,largura,altura] em unidades do inventário do jogo */
const POE_DOLL={c:8,r:6,swap:{w1:'w2',o1:'o2'},
 s:[['w1','Arma',['arma'],[1,1,2,4]],['hm','Elmo',['elmo'],[4,1,2,2]],['o1','Mão secundária',['offhand','arma'],[7,1,2,4]],['am','Amuleto',['amuleto'],[6,3,1,1]],
  ['r1','Anel',['anel'],[3,4,1,1]],['bd','Armadura',['armadura'],[4,3,2,3]],['r2','Anel',['anel'],[6,4,1,1]],['gl','Luvas',['luvas'],[1,5,2,2]],['bt','Cinto',['cinto'],[4,6,2,1]],['bo','Botas',['botas'],[7,5,2,2]]]};
const D2_DOLL={c:8,r:7,swap:{w1:'w2',o1:'o2'},
 s:[['hm','Elmo',['elmo'],[4,1,2,2]],['am','Amuleto',['amuleto'],[6,2,1,1]],['w1','Arma',['arma'],[1,2,2,4]],['bd','Armadura',['armadura'],[4,3,2,3]],['o1','Escudo / mão secundária',['offhand','arma'],[7,2,2,4]],
  ['gl','Luvas',['luvas'],[1,6,2,2]],['r1','Anel',['anel'],[3,6,1,1]],['bt','Cinto',['cinto'],[4,6,2,1]],['r2','Anel',['anel'],[6,6,1,1]],['bo','Botas',['botas'],[7,6,2,2]]]};
const ex=(p,l,c,n)=>Array.from({length:n},(_,i)=>[p+(i+1),n>1?l+' '+(i+1):l,c]);
const G={
 poe2:{nome:'Path of Exile 2',tag:'PoE 2',ico:'icons/poe2.png',
  fases:[['act1','Act 1','1–15'],['act2','Act 2','15–27'],['act3','Act 3','27–38'],['act4','Act 4','38–47'],['act5','Act 5','47–56'],['act6','Act 6','56–65'],['early','Early Endgame','65–80'],['end','Endgame','80–90'],['late','Late Endgame','90+']],
  doll:{...POE_DOLL,swap3:{w1:'w3',o1:'o3'}},belt:[['f1','Frasco de vida',['frasco'],2],...ex('c','Charm',['charm'],3).map(x=>[...x,1]),['f2','Frasco de mana',['frasco'],2]],extra:[['Joias (vão na árvore de passivas)',ex('j','Joia',['joia'],6)]],
  sec:['gems','tree'],gemTxt:'Uma linha por skill, com as gemas de suporte (support) ligadas nela.'},
 poe1:{nome:'Path of Exile',tag:'PoE 1',ico:'icons/poe1.png',
  fases:[['a1','Acts 1–3','1–33'],['a4','Acts 4–6','33–55'],['a7','Acts 7–10','55–68'],['white','Mapas brancos','68–75'],['yellow','Mapas amarelos','75–85'],['red','Mapas vermelhos','85–92'],['uber','Pinnacle e Uber','92+']],
  doll:POE_DOLL,belt:ex('f','Frasco',['frasco'],5).map(x=>[...x,2]),extra:[['Joias (vão na árvore de passivas)',ex('j','Joia',['joia'],8)]],
  sec:['gems','tree'],gemTxt:'Uma linha por skill, com as gemas de suporte ligadas nela (o grupo de links).',
  cls:{Marauder:['Juggernaut','Berserker','Chieftain'],Duelist:['Slayer','Gladiator','Champion'],Ranger:['Deadeye','Pathfinder','Raider'],Shadow:['Assassin','Trickster','Saboteur'],Witch:['Occultist','Elementalist','Necromancer'],Templar:['Inquisitor','Hierophant','Guardian'],Scion:['Ascendant','Reliquarian','Luminary']}},
 d4:{nome:'Diablo IV',tag:'D4',ico:'icons/d4.png',
  fases:[['lv','Leveling','1–70'],['end','Endgame','Paragon']],vars:6,
  doll:{c:8,r:10,port:[3,1,4,8],
   s:[['hm','Elmo',['elmo'],[1,1,2,2]],['ch','Peitoral',['armadura'],[1,3,2,2]],['gl','Luvas',['luvas'],[1,5,2,2]],['pa','Calças',['calca'],[1,7,2,2]],['bo','Botas',['botas'],[1,9,2,2]],
    ['am','Amuleto',['amuleto'],[7,1,2,2]],['r1','Anel',['anel'],[7,3,2,2]],['r2','Anel',['anel'],[7,5,2,2]],
    ['w1','Arma',['arma'],[3,9,2,2]],['w2','Mão secundária',['offhand','arma'],[5,9,2,2]],['w3','Arma 3',['arma'],[3,11,2,2]],['w4','Arma 4',['arma'],[5,11,2,2]]]},
  extra:[['Talismã (charms e selo)',[...ex('c','Charm',['charm'],6),['s1','Selo',['selo']]]]],
  sec:['skills'],skN:6,skTxt:'As 6 skills da barra.',
  cls:{Barbarian:[],Druid:[],Necromancer:[],Rogue:[],Sorcerer:[],Spiritborn:[],Paladin:[],Warlock:[]},
  hide:{w3:c=>c!=='Barbarian'&&c!=='Rogue',w4:c=>c!=='Barbarian'}},
 d3:{nome:'Diablo III',tag:'D3',ico:'icons/d3.png',
  fases:[['lv','Leveling','1–70'],['t','Torment e set inicial','70'],['gr','Greater Rifts','70+']],
  doll:{c:6,r:10,
   s:[['sh','Ombros',['ombros'],[1,2,2,2]],['hm','Elmo',['elmo'],[3,1,2,2]],['am','Amuleto',['amuleto'],[5,2,1,1]],['gl','Luvas',['luvas'],[1,4,2,2]],['ch','Peitoral',['armadura'],[3,3,2,3]],
    ['br','Braçadeiras',['bracadeiras'],[5,4,2,2]],['r1','Anel',['anel'],[2,6,1,1]],['bt','Cinto',['cinto'],[3,6,2,1]],['r2','Anel',['anel'],[5,6,1,1]],['w1','Arma',['arma'],[1,7,2,3]],
    ['pa','Calças',['calca'],[3,7,2,2]],['o1','Mão secundária',['offhand','arma'],[5,7,2,3]],['bo','Botas',['botas'],[3,9,2,2]]]},
  extra:[['Cubo de Kanai (poderes extraídos)',[['kw','Arma',['arma','offhand']],['ka','Armadura',['elmo','ombros','armadura','bracadeiras','luvas','cinto','calca','botas']],['kj','Joia',['anel','amuleto']]]],['Legendary Gems',ex('lg','Gema',['gema'],3)]],
  sec:['skills','pas'],skN:6,skTxt:'As 6 skills da barra, cada uma com a runa escolhida.',
  cls:{barbarian:[],crusader:[],demonhunter:[],monk:[],necromancer:[],witchdoctor:[],wizard:[]},
  clsN:{barbarian:'Bárbaro',crusader:'Cruzado',demonhunter:'Caçador de Demônios',monk:'Monge',necromancer:'Necromante',witchdoctor:'Feiticeiro',wizard:'Arcanista'}},
 d2:{nome:'Diablo II: Resurrected',tag:'D2R',ico:'icons/d2.png',
  fases:[['norm','Normal','1–40'],['nm','Nightmare','40–65'],['hell','Hell','65–85'],['end','Endgame','85+']],
  doll:D2_DOLL,extra:[['Charms',ex('c','Charm',['charm','joia'],6)],['Mercenário',[['mh','Elmo do merc',['elmo']],['mb','Armadura do merc',['armadura']],['mw','Arma do merc',['arma']]]]],
  sec:['skills'],skN:0,skTxt:'As skills em que você coloca pontos, com quantos pontos em cada uma.',
  cls:{Amazon:[],Assassin:[],Barbarian:[],Druid:[],Necromancer:[],Paladin:[],Sorceress:[],Warlock:[]}}};
const ORD=['poe2','poe1','d4','d3','d2'];
const RAR={legendary:'Lendário',mythic:'Mythic',unique:'Único',set:'Set',runeword:'Runeword',base:'Base',aspect:'Aspect',gem:'Gema',rune:'Runa',charm:'Charm',seal:'Selo',rare:'Raro',magic:'Mágico',normal:'Normal',txt:'Texto'};
/* cores de raridade como em cada jogo */
const RCG={d4:{unique:'#d7bd85',legendary:'#f2811d',mythic:'#c48cff',rare:'#f3e37a',magic:'#7d9bff',aspect:'#f2811d'},
 d3:{unique:'#ff8a1e',legendary:'#ff8a1e',set:'#2ee62e'},d2:{unique:'#c7b377',set:'#3fd23f',runeword:'#c7b377',base:'#d8d8d8'},
 poe2:{unique:'#d8833f'},poe1:{unique:'#d8833f'}};
const rarL=k=>cur&&cur.game==='d3'&&k==='unique'?'Lendário':RAR[k];
const rcol=k=>(cur&&RCG[cur.game]&&RCG[cur.game][k])||RCOL[k];
const RCOL={legendary:'#f0a65a',mythic:'#d99bff',unique:'#e8a25a',set:'#6fd36f',runeword:'#e6c46a',rare:'#f3e37a',magic:'#8fa8ff',base:'#cfc8bd',normal:'#cfc8bd',aspect:'#f0a65a',gem:'#8fd6ff',rune:'#e6c46a',charm:'#e8a25a',seal:'#e8a25a',txt:'#cfc8bd'};
const pt=(g,c)=>(G[g].clsN&&G[g].clsN[c])||((window.__GPT||{})[g]||{})[c]||c;

/* ---------- dados (carregados só quando precisa) ---------- */
const CACHE={};
const getJ=u=>CACHE[u]||(CACHE[u]=fetch(u).then(r=>{if(!r.ok)throw 0;return r.json()}).catch(e=>{delete CACHE[u];throw e}));
let CLS2={};const clsLoad=getJ('passives-data.json').then(d=>{(d.cls||[]).forEach(c=>{CLS2[c.n]=c.asc||[]})}).catch(()=>{});
const clsOf=g=>g==='poe2'?CLS2:G[g].cls;
const IDX={};
const cat=g=>getJ('items/'+g+'.json').then(D=>{if(!IDX[g]){const m=new Map();D.it.forEach(r=>{const k=r[0].toLowerCase();if(!m.has(k))m.set(k,r)});IDX[g]=m}return D});
const MDG={},MIXG={},mgk=()=>cur.game==='poe1'?'poe1':'poe2';const mods2=()=>{const g=mgk();return getJ(`items/${g}-mods.json`).then(D=>{if(!MIXG[g]){MIXG[g]=new Map();D.m.forEach((r,i)=>MIXG[g].set(r[2],i))}MDG[g]=D;return D})};
const modOf=x=>{const g=mgk(),MD=MDG[g],i=MD&&MIXG[g].get(x.e);if(i==null)return null;const r=MD.m[i],t=r[3].findIndex(q=>q[0]===x.l);return {r,i,t:t<0?r[3].length-1:t}};
let AD=null;const AIDX=new Map();
const asps=()=>getJ('items/d4-aspects.json').then(D=>{if(!AIDX.size)D.it.forEach(r=>{const k=r[0].toLowerCase();if(!AIDX.has(k))AIDX.set(k,r)});AD=D;return D});
const aspOk=(r,cats)=>{const c=String(r[3]||'').split('|')[0].split(',');return (!cats||cats.some(x=>c.includes(x)))&&(!r[2]||!cur.cls||r[2].split(',').includes(cur.cls))};
const aspIco=(n,px)=>{const r=AIDX.get(String(n||'').toLowerCase());return r&&AD?pic(AD,r[4],px,r[0]):''};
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
const blankF=lv=>({lv,gear:{},gems:[],sk:[],pas:[],nodes:[],w1:[],w2:[],tree:'',notes:'',st:{},pg:[],mc:{m:'',r:'',n:{}},wp:{}});
const ranks=o=>{const r={};if(o&&typeof o==='object')for(const [k,v] of Object.entries(o)){const i=+k,n=+v;if(Number.isInteger(i)&&i>=0&&i<2000&&n>0)r[i]=Math.min(20,Math.round(n))}return r};
const FA=b=>{const g=b.game,v=G[g].vars&&b.data&&Array.isArray(b.data.vars)?b.data.vars:[];return [...G[g].fases,...v.map(x=>[x.k,x.n,'Endgame',1])]};
const blank=g=>({v:2,notas:'',fases:Object.fromEntries(G[g].fases.map(([k,,lv])=>[k,blankF(lv)]))});
const OLDSLOT={helm:'hm',body:'bd',gloves:'gl',boots:'bo',amulet:'am',ring1:'r1',ring2:'r2',belt:'bt',flask:'f1',charm:'c1',jewel:'j1'};
const normF=(f,lv)=>{const t=blankF(lv);if(!f||typeof f!=='object')return t;if(f.lv!=null)t.lv=String(f.lv);
 if(f.gear&&typeof f.gear==='object')for(const [k,v] of Object.entries(f.gear)){if(!v)continue;const kk=OLDSLOT[k]||k;t.gear[kk]=typeof v==='string'?{n:v,r:'txt'}:{n:String(v.n||''),r:String(v.r||''),nt:String(v.nt||''),asp:v.asp?String(v.asp):'',soc:Array.isArray(v.soc)?v.soc.map(String).slice(0,3):[],...(Array.isArray(v.af)&&v.af.length?{af:v.af.filter(x=>x&&x.k).slice(0,5).map(x=>({k:String(x.k).slice(0,120),...(x.ga?{ga:1}:{})}))}:{}),...(Array.isArray(v.tp)&&v.tp.length?{tp:v.tp.filter(x=>x&&x.k).slice(0,2).map(x=>({k:String(x.k).slice(0,120),m:String(x.m||'').slice(0,80)}))}:{}),...(Array.isArray(v.mods)&&v.mods.length?{mods:v.mods.filter(m=>m&&m.e).slice(0,8).map(m=>({e:String(m.e).slice(0,200),l:+m.l||0}))}:{})}}
 t.gems=Array.isArray(f.gems)?f.gems.slice(0,MAXG).map(g=>({...(g.ws===1||g.ws===2?{ws:g.ws}:{}),s:String(g.s||''),sup:Array.isArray(g.sup)?g.sup.map(String).slice(0,6):String(g.sup||'').split(',').map(x=>x.trim()).filter(Boolean).slice(0,6)})):[];
 t.sk=Array.isArray(f.sk)?f.sk.slice(0,40).map(s=>({s:String(s.s||''),ru:String(s.ru||''),p:+s.p||0})):[];
 t.pas=Array.isArray(f.pas)?f.pas.map(String).slice(0,5):[];t.nodes=Array.isArray(f.nodes)?f.nodes.map(Number).filter(Number.isFinite).slice(0,400):[];t.w1=Array.isArray(f.w1)?f.w1.map(Number).filter(Number.isFinite).slice(0,60):[];t.w2=Array.isArray(f.w2)?f.w2.map(Number).filter(Number.isFinite).slice(0,60):[];t.w3=Array.isArray(f.w3)?f.w3.map(Number).filter(Number.isFinite).slice(0,60):[];t.a=Array.isArray(f.a)?f.a.map(Number).filter(Number.isFinite).slice(0,40):[];
 t.tree=String(f.tree||'');t.notes=String(f.notes||'');
 t.st=ranks(f.st);t.pg=Array.isArray(f.pg)?f.pg.slice(0,10).filter(b=>b&&b.b).map(b=>({b:String(b.b),r:((+b.r||0)%4+4)%4,g:String(b.g||''),gl:Math.max(0,Math.min(100,+b.gl||0)),n:Array.isArray(b.n)?[...new Set(b.n.map(Number).filter(i=>Number.isInteger(i)&&i>=0&&i<900))]:[]})):[];
 const mc=f.mc&&typeof f.mc==='object'?f.mc:{};t.mc={m:String(mc.m||''),r:String(mc.r||''),n:ranks(mc.n)};
 t.wp={};if(f.wp&&typeof f.wp==='object')for(const [k,v] of Object.entries(f.wp))if(/^Warplans_\w+$/.test(k)){const r=ranks(v);if(Object.keys(r).length)t.wp[k]=r}
 return t};
const norm=b=>{const g=G[b&&b.game]?b.game:'poe2',d=b&&b.data&&typeof b.data==='object'?b.data:{},o=blank(g);o.notas=String(d.notas||'');
 const df=Object.assign({},d.fases||{});if(g==='d4'&&!df.end&&(df.pit||df.t14))df.end=df.pit||df.t14;if(g==='d4'&&!df.lv&&df.camp)df.lv=df.camp;
 G[g].fases.forEach(([k,,lv])=>{o.fases[k]=normF(df[k],lv)});
 if(G[g].vars){o.vars=(Array.isArray(d.vars)?d.vars:[]).filter(v=>v&&/^v\d+$/.test(v.k)).slice(0,G[g].vars).map(v=>({k:v.k,n:String(v.n||'Variante').slice(0,40)}));o.vars.forEach(v=>{o.fases[v.k]=normF(df[v.k],'Endgame')})}
 return {id:b.id||null,title:String(b.title||''),cls:String(b.cls||''),asc:String(b.asc||''),game:g,updated_at:b.updated_at||0,data:o}};
const filled=f=>Object.keys(f.gear).length||Object.keys(f.st||{}).length||(f.pg||[]).length||(f.mc&&f.mc.m)||Object.keys(f.wp||{}).length||f.gems.some(g=>g.s||g.sup.length)||f.sk.some(s=>s.s)||f.pas.some(Boolean)||f.nodes.length||f.tree||f.notes;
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
 const w=document.createElement('div');w.id='plpk';w.className='plpk';w.setAttribute('data-noptn','');w.setAttribute('role','dialog');w.setAttribute('aria-modal','true');w.setAttribute('aria-labelledby','plpkt');
 w.innerHTML=`<div class="plpkb"><div class="plpkh"><h3 id="plpkt">${esc(o.title)}</h3><button type="button" class="plx" id="plpkx" aria-label="Fechar">×</button></div>
  <input type="search" id="plpkq" placeholder="Buscar pelo nome (português ou inglês)" autocomplete="off" aria-label="Buscar">
  ${o.chips&&o.chips.length>1?`<div class="plpkc" role="group" aria-label="Filtro">${o.chips.map(([v,l],i)=>`<button type="button" data-c="${esc(v)}" aria-pressed="${i===0}">${esc(l)}</button>`).join('')}</div>`:''}
  <div id="plpkl" class="plpkl" role="listbox" aria-label="Resultados"><p class="meta">Carregando a lista…</p></div>${o.free?`<div class="plpkf"><button type="button" class="btn sm ghost" id="plpkfree">Não achei: escrever o nome</button></div>`:''}</div>`;
 w.addEventListener('click',e=>{if(e.target===w)pickClose()});
 w.querySelector('#plpkx').onclick=e=>{e.preventDefault();pickClose()};
 w.addEventListener('keydown',e=>{if(e.key==='Escape'){e.stopPropagation();pickClose()}if(e.key==='Tab'){const f=[...w.querySelectorAll('button,input')].filter(x=>!x.disabled&&x.offsetParent);if(!f.length)return;const a=f[0],z=f[f.length-1];if(e.shiftKey&&document.activeElement===a){e.preventDefault();z.focus()}else if(!e.shiftKey&&document.activeElement===z){e.preventDefault();a.focus()}}});
 document.body.appendChild(w);const q=$('plpkq');q.focus();
 let D=null,t=0;const draw=()=>{if(!PK||!D)return;const s=PK.q.trim().toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'');
  const all=o.rows(D).filter(r=>(PK.c==='all'||o.chip(r,PK.c))&&(!s||(r[0]+' '+(r[1]||'')+' '+(o.sub?o.sub(r):'')).toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').includes(s)));
  const L=$('plpkl');if(!L)return;
  L.innerHTML=all.length?all.slice(0,PK.n).map((r,i)=>`<button type="button" role="option" class="plpki" data-i="${i}" style="--rc:${rcol(o.rar?o.rar(r):'')||'#cfc8bd'}">${o.picon(D,r,40)}<span><b>${esc(o.name(r))}</b>${o.sub&&o.sub(r)?`<small>${esc(o.sub(r))}</small>`:''}</span></button>`).join('')+(all.length>PK.n?`<button type="button" class="btn sm ghost plmore" id="plpkm">Mostrar mais (${all.length-PK.n})</button>`:''):`<p class="meta">Nada encontrado com “${esc(PK.q)}”.</p>`;
  PK.cur=all;const m=$('plpkm');if(m)m.onclick=()=>{PK.n+=200;draw()}};
 $('plpkl').addEventListener('click',e=>{const b=e.target.closest('.plpki');if(!b||!PK)return;const r=PK.cur[+b.dataset.i],cb=o.onPick;pickClose();cb(r,D)});
 q.addEventListener('input',()=>{clearTimeout(t);t=setTimeout(()=>{if(PK){PK.q=q.value;PK.n=120;draw()}},120)});
 q.addEventListener('keydown',e=>{if(e.key==='Enter'){const b=w.querySelector('.plpki');if(b){e.preventDefault();b.click()}}});
 w.querySelectorAll('[data-c]').forEach(b=>b.onclick=()=>{PK.c=b.dataset.c;PK.n=120;w.querySelectorAll('[data-c]').forEach(x=>x.setAttribute('aria-pressed',String(x===b)));draw()});
 const fr=$('plpkfree');if(fr)fr.onclick=()=>{const v=(PK.q||'').trim()||prompt('Nome do item:')||'';const cb=o.onFree;pickClose();if(v.trim()&&cb)cb(v.trim())};
 o.load().then(d=>{D=d;draw()}).catch(()=>{const L=$('plpkl');if(L)L.innerHTML='<p class="meta">Não foi possível carregar a lista. Confira a internet e tente de novo.</p>'})};

const itemName=r=>r[1]||r[0];
const itemSub=r=>[r[1]&&r[1]!==r[0]?r[0]:'',rarL(r[3])||'',r[4]].filter(Boolean).join(' · ');
const pickItem=(slot,label,cats)=>{const g=cur.game;
 const chips=[['all','Todos']];
 Promise.all([cat(g),g==='d4'?asps():null]).then(([D,A])=>{if(A&&A.it.some(r=>aspOk(r,cats)))chips.push(['legendary','Lendários (aspects)']);else A=null;const have=new Set(D.it.filter(r=>cats.includes(r[2])).map(r=>r[3]));['mythic','unique','set','runeword','base','charm','gem','rune','seal'].forEach(k=>{if(have.has(k))chips.push([k,RAR[k]+(k==='unique'||k==='base'?'s':k==='set'?'s':'')])});
  pick({title:'Escolher: '+label,load:()=>Promise.resolve(D),rows:D=>[...D.it.filter(r=>cats.includes(r[2])&&r[3]!=='aspect'&&(!r[5]||!cur.cls||r[5].split(',').includes(cur.cls))),...(A?A.it.filter(r=>aspOk(r,cats)).map(r=>Object.assign([r[0],r[1],'', 'legendary',String(r[3]).split('|')[1]||'',r[2],-1],{a:r})):[])],
   name:itemName,sub:r=>r.a?['Lendário',r[4],r[1]?r[0]:''].filter(Boolean).join(' · '):itemSub(r),rar:r=>r[3],picon:(D,r,px)=>r.a?pic(A,r.a[4],px,r[0]):pic(D,r[6],px,r[0]),chips,chip:(r,c)=>r[3]===c,free:1,
   onFree:n=>{F().gear[slot]={n,r:'txt',nt:'',asp:'',soc:[]};mark();drawDoll();openSlot(slot)},
   onPick:r=>{const o=F().gear[slot]||{};if(r.a){F().gear[slot]={n:r[0],r:'legendary',nt:o.nt||'',asp:r[0],soc:o.soc||[]};mark();drawDoll();openSlot(slot);return}F().gear[slot]={n:r[0],r:r[3]==='base'?(o.r==='rare'||o.r==='magic'||o.r==='normal'?o.r:'rare'):r[3],nt:o.nt||'',asp:r[3]==='base'?o.asp||'':'',soc:o.soc||[]};mark();drawDoll();openSlot(slot)}})}).catch(()=>say('Não foi possível carregar a lista de itens.',true))};
const pickAspect=slot=>{const d=slotDef(slot);pick({title:'Escolher o aspect',load:asps,rows:D=>D.it.filter(r=>aspOk(r,d&&d[2])),name:itemName,sub:r=>[String(r[3]).split('|')[1],r[1]?r[0]:''].filter(Boolean).join(' · '),rar:()=>'legendary',picon:(D,r,px)=>pic(D,r[4],px,r[0]),
 chips:[['all','Todos'],...['Ofensivo','Defensivo','Utilitário','Recurso','Mobilidade'].map(x=>[x,x])],chip:(r,c)=>String(r[3]).split('|')[1]===c,
 onPick:r=>{const it=F().gear[slot];it.asp=r[0];if(it.r==='legendary')it.n=r[0];mark();drawDoll();openSlot(slot)}})};
const pickSock=slot=>{const g=cur.game;pick({title:'Gema ou runa no soquete',load:()=>cat(g),rows:D=>D.it.filter(r=>r[2]==='gema'||r[2]==='runa'),name:itemName,sub:itemSub,rar:r=>r[3],picon:(D,r,px)=>pic(D,r[6],px,r[0]),chips:[['all','Todas'],['gem','Gemas'],['rune','Runas']],chip:(r,c)=>r[3]===c,
 onPick:r=>{const it=F().gear[slot];it.soc=(it.soc||[]).concat(r[0]).slice(0,3);mark();openSlot(slot)}})};

/* ---------- boneco ---------- */
let CD=null;
const SW={w1:'w2',o1:'o2'};let swap=0;
const allSlots=g=>{const d=G[g].doll;return [...d.s.map(s=>[s[0],s[1],s[2]]),...(d.swap?d.s.filter(s=>d.swap[s[0]]).map(s=>[d.swap[s[0]],s[1]+' (troca II)',s[2]]):[]),...(d.swap3?d.s.filter(s=>d.swap3[s[0]]).map(s=>[d.swap3[s[0]],s[1]+' (troca III)',s[2]]):[]),...(G[g].belt||[]).map(s=>[s[0],s[1],s[2]]),...G[g].extra.flatMap(e=>e[1])]};
const slotDef=k=>allSlots(cur.game).find(s=>s[0]===k);
const SIL={elmo:'M5 14a7 7 0 0 1 14 0v5h-4v-3H9v3H5zM12 7v4',armadura:'M8 3h8l4 3-2 5-2-1v11H8V10l-2 1-2-5z',luvas:'M7 21v-8L4.5 8.5 6.5 7.5 9 11V4h2v6V3h2v7V4h2v7l2-2.5 1.8 1.2L15 16v5z',botas:'M8 3h5v10l6 3v5H6v-5l2-3z',
 anel:'M12 9a6 6 0 1 0 .01 0zM10 4h4l-2 3z',amuleto:'M5 3c0 6 3.5 9 7 9s7-3 7-9M12 12l-3.5 4 3.5 4 3.5-4z',cinto:'M2 10h20v5H2zM10 8.5h4v8h-4z',arma:'M12 2l2.5 3v11h-5V5zM7 16h10M12 16v6',
 offhand:'M12 3l7 3v6c0 5-3 8-7 9-4-1-7-4-7-9V6z',frasco:'M10 3h4M10.5 3v5l-4.5 7a4 4 0 0 0 3.5 6h5a4 4 0 0 0 3.5-6l-4.5-7V3M7 15h10',calca:'M6 3h12l1.5 18h-5L12 10l-2.5 11h-5z',
 ombros:'M3 16c0-6 4-10 9-10s9 4 9 10l-4-2-5 2-5-2z',bracadeiras:'M7 4h10l-1 16H8zM7.4 9h9.2M7.8 14h8.4',charm:'M12 3l6 6-6 12-6-12zM6 9h12',joia:'M12 3l8 5v8l-8 5-8-5V8zM12 3v18',gema:'M7 4h10l4 5-9 12L3 9zM3 9h18',selo:'M12 3a9 9 0 1 0 .01 0zM12 7l1.5 3.5L17 11l-2.7 2.4.8 3.6-3.1-1.9-3.1 1.9.8-3.6L7 11l3.5-.5z'};
const sil=c=>`<svg class="plsil" viewBox="0 0 24 24" aria-hidden="true"><path d="${SIL[c]||SIL.charm}"/></svg>`;
const cell=(k,lab,px,cats)=>{const it=F().gear[k],r=it&&CD&&IDX[cur.game]?IDX[cur.game].get(it.n.toLowerCase()):null,rr=it?(it.r||(r&&r[3])||'txt'):'';
 const nm=it?(r?(r[1]||r[0]):it.r==='legendary'?aspPt(it.n):it.n):'';
 const ai=it&&!r&&it.asp&&cur.game==='d4'?aspIco(it.asp,px):'';
 return `<button type="button" class="plc${it?' r-'+esc(rr):' empty'}${slotOn===k?' on':''}" data-slot="${k}" title="${esc(lab)}${it?': '+esc(nm):''}" style="${it?`--rc:${rcol(rr)||'#cfc8bd'}`:''}" aria-label="${esc(lab)}: ${it?esc(nm):'vazio'}">${it?(r&&r[6]>=0?pic(CD,r[6],px,r[0]):ai||`<span class="pln">${esc(nm)}</span>`):sil((cats||[])[0])}${it&&it.soc&&it.soc.length?`<span class="plso" aria-hidden="true">${it.soc.map(n=>{const q=(IDX[cur.game]&&IDX[cur.game].get(String(n).toLowerCase()))||(CD&&CD.it.find(x=>x[0]===n));return pic(CD,q?q[6]:-1,px>50?18:14,n,'round')}).join('')}</span>`:''}</button>`};
const unit=c=>{const dw=$('pldollw'),w=Math.min((dw&&dw.clientWidth?dw.clientWidth:($('plw')||document.body).clientWidth-40)-56,c>6?460:400);return Math.max(26,Math.min(50,Math.floor((w-(c-1)*4)/c)))};
const dollHtml=()=>{const g=cur.game,d=G[g].doll,h=G[g].hide||{},u=unit(d.c),vis=d.s.filter(s=>!(h[s[0]]&&h[s[0]](cur.cls))),rows=Math.max(d.r,...vis.map(s=>s[3][1]+s[3][3]-1));
 const SWM=swap===2&&d.swap3?d.swap3:swap?d.swap:null,key=s=>SWM&&SWM[s[0]]?SWM[s[0]]:s[0];const px=s=>Math.round(Math.min(s[3][2],s[3][3])*u+(Math.min(s[3][2],s[3][3])-1)*4-8);
 const cn=G[g].clsN?G[g].clsN[cur.cls]:pt(g,cur.cls);
 return `<div class="pldoll" data-g="${g}" data-sw="${d.swap?swap:''}" style="--u:${u}px"><div class="plinv"><i class="plco tl" aria-hidden="true"></i><i class="plco tr" aria-hidden="true"></i><i class="plco bl" aria-hidden="true"></i><i class="plco br" aria-hidden="true"></i>
  ${d.swap?`<div class="plswap" role="group" aria-label="Conjunto de armas (Weapon Set)"><button type="button" data-swap="0" aria-pressed="${!swap}">I</button><button type="button" data-swap="1" aria-pressed="${swap===1}">II</button>${d.swap3?`<button type="button" data-swap="2" aria-pressed="${swap===2}">III</button>`:''}</div>`:''}
  <div class="plgrid" style="grid-template-columns:repeat(${d.c},var(--u));grid-template-rows:repeat(${rows},var(--u))">${d.port?`<div class="plport" style="grid-area:${d.port[1]}/${d.port[0]}/span ${d.port[3]}/span ${d.port[2]}"><img src="icons/sigil.svg" alt=""><b>${esc(cur.cls?cn||cur.cls:'Escolha a classe')}</b></div>`:''}${vis.map(s=>`<div class="plgc${SWM!==undefined&&d.swap&&d.swap[s[0]]?' plwcell':''}" style="grid-area:${s[3][1]}/${s[3][0]}/span ${s[3][3]}/span ${s[3][2]}">${cell(key(s),s[1]+(SWM&&SWM[s[0]]?(swap===2?' (troca III)':' (troca II)'):''),px(s),s[2])}${d.swap&&d.swap[s[0]]?`<em class="plsb" aria-hidden="true">${['I','II','III'][swap]}</em>`:''}</div>`).join('')}</div>
  ${G[g].belt?`<div class="plbelt">${G[g].belt.map(s=>`<div class="plgc" style="width:var(--u);height:calc(var(--u)*${s[3]} + ${(s[3]-1)*4}px)">${cell(s[0],s[1],u-8,s[2])}</div>`).join('')}</div>`:''}</div>
  <div class="plext">${G[g].extra.map(([t,ss])=>`<div><small>${esc(t)}</small><div>${ss.map(s=>`<div class="plgc plsm">${cell(s[0],s[1],Math.min(u,46)-8,s[2])}</div>`).join('')}</div></div>`).join('')}</div></div><div id="plslot" class="plslot" aria-live="polite"></div>`};
const drawDoll=()=>{const w=$('pldollw');if(!w)return;w.innerHTML=dollHtml();hoverTip();if(slotOn)openSlot(slotOn,true)};
const openSlot=(k,quiet)=>{slotOn=k;const box=$('plslot');if(!box)return;document.querySelectorAll('.plc').forEach(c=>c.classList.toggle('on',c.dataset.slot===k));
 const d=slotDef(k);if(!d){box.innerHTML='';return}const it=F().gear[k],g=cur.game,r=it&&IDX[g]?IDX[g].get(it.n.toLowerCase()):null;
 const isBase=it&&(it.r==='rare'||it.r==='magic'||it.r==='normal'||(r&&r[3]==='base'));
 box.innerHTML=`<div class="plsl" style="--rc:${it?rcol(it.r)||'#cfc8bd':'rgba(255,255,255,.2)'}">${it?`<div id="pltip">${tipHtml(k)}</div>`:`<div class="plslh">${pic(null,-1,64,d[1])}<div><small>${esc(d[1])}</small><b>Vazio</b></div></div>`}
  <div class="plslb"><button type="button" class="btn sm" data-act="pick">${it?'Trocar item':'Escolher item'}</button>${it?`<button type="button" class="btn sm ghost" data-act="clr">Tirar</button>`:''}${k!=='w1'&&!it&&prevHas(k)?`<button type="button" class="btn sm ghost" data-act="prev">Usar o da fase anterior</button>`:''}</div>
  ${it&&isBase?`<label class="plf"><span>Raridade</span><select data-act="rar">${['rare','magic','normal'].map(x=>`<option value="${x}"${it.r===x?' selected':''}>${RAR[x]}</option>`).join('')}</select></label>`:''}
  ${it&&(g==='poe2'||g==='poe1')&&isBase&&(it.r==='rare'||it.r==='magic')?`<div class="plf"><span>Modificadores (afixos)</span><div id="plmods" class="plmods"><p class="meta">Carregando…</p></div></div>`:''}
  ${it&&g==='d4'&&(isBase||it.r==='txt'||it.r==='legendary')?`<div class="plf"><span>Aspect (lendário)</span><div class="plchips">${it.asp?`<span class="plchip asp">✦ ${esc(aspPt(it.asp))}<button type="button" data-act="aspx" aria-label="Tirar o aspect">×</button></span>`:''}<button type="button" class="btn sm ghost" data-act="asp">${it.asp?'Trocar aspect':'+ Aspect'}</button></div></div>`:''}
  ${it&&g==='d4'?(AFD?`<div class="plf"><span>Atributos do item (afixos) <small class="plh">Toque na ★ para marcar como GA (Greater Affix)</small></span><div class="plchips">${(it.af||[]).map((x,i)=>`<span class="plchip d4af${x.ga?' ga':''}"><button type="button" class="plga" data-afga="${i}" aria-pressed="${x.ga?'true':'false'}" title="${x.ga?'É GA (Greater Affix)':'Marcar como GA'}">★</button><span>${esc(afT(x.k))}</span><button type="button" data-afx="${i}" aria-label="Tirar">×</button></span>`).join('')}${(it.af||[]).length<4?`<button type="button" class="btn sm ghost" data-act="af">+ Atributo</button>`:''}</div></div>
  <div class="plf"><span>Têmpera (Tempering) <small class="plh">até 2 por item</small></span><div class="plchips">${(it.tp||[]).map((x,i)=>`<span class="plchip d4tp"><span>${esc(afT(x.k))}${x.m?` <small>· Manual: ${esc(x.m)}</small>`:''}</span><button type="button" data-tpx="${i}" aria-label="Tirar">×</button></span>`).join('')}${(it.tp||[]).length<2?`<button type="button" class="btn sm ghost" data-act="tp">+ Têmpera</button>`:''}</div></div>`:`<p class="meta" data-afload>Carregando atributos…</p>`):''}
  ${it&&g==='d4'?`<div class="plf"><span>Soquetes (gemas e runas)</span><div class="plchips">${(it.soc||[]).map((s,i)=>{const q=IDX.d4&&IDX.d4.get(s.toLowerCase());return `<span class="plchip">${q?pic(CD,q[6],22,s):''}${esc(q?(q[1]||q[0]):s)}<button type="button" data-soc="${i}" aria-label="Tirar">×</button></span>`}).join('')}${(it.soc||[]).length<3?`<button type="button" class="btn sm ghost" data-act="soc">+ Gema/runa</button>`:''}</div></div>`:''}
  ${it?`<label class="plf"><span>O que procurar neste item (opcional)</span><textarea data-act="nt" rows="2" maxlength="600" placeholder="ex.: vida, resistências, +1 nas skills">${esc(it.nt||'')}</textarea></label>`:''}</div>`;
 box.onclick=e=>{const b=e.target.closest('[data-act],[data-soc],[data-afga],[data-afx],[data-tpx]');if(!b)return;const a=b.dataset.act,f=F();
  if(b.dataset.afga!=null){const x=f.gear[k].af[+b.dataset.afga];if(x.ga)delete x.ga;else x.ga=1;mark();drawDoll();openSlot(k,true);return}
  if(b.dataset.afx!=null){f.gear[k].af.splice(+b.dataset.afx,1);if(!f.gear[k].af.length)delete f.gear[k].af;mark();drawDoll();openSlot(k,true);return}
  if(b.dataset.tpx!=null){f.gear[k].tp.splice(+b.dataset.tpx,1);if(!f.gear[k].tp.length)delete f.gear[k].tp;mark();drawDoll();openSlot(k,true);return}
  if(a==='af'){pickAf(k,0);return}if(a==='tp'){pickAf(k,1);return}
  if(a==='pick')pickItem(k,d[1],d[2]);
  else if(a==='clr'){delete f.gear[k];mark();drawDoll();openSlot(k)}
  else if(a==='prev'){const p=prevF();if(p&&p.gear[k]){f.gear[k]=JSON.parse(JSON.stringify(p.gear[k]));mark();drawDoll();openSlot(k)}}
  else if(a==='asp')pickAspect(k);else if(a==='aspx'){if(f.gear[k].r==='legendary')delete f.gear[k];else f.gear[k].asp='';mark();drawDoll();openSlot(k)}
  else if(a==='soc')pickSock(k);else if(b.dataset.soc!=null){f.gear[k].soc.splice(+b.dataset.soc,1);mark();openSlot(k)}};
 box.onchange=e=>{if(e.target.dataset.act==='rar'){F().gear[k].r=e.target.value;mark();drawDoll();openSlot(k,true)}};
 modsUI(k);
 if(cur.game==='d4'&&!AFD)afx().then(()=>{if(slotOn===k&&$('plslot')&&document.querySelector('[data-afload]'))openSlot(k,true)});
 box.oninput=e=>{if(e.target.dataset.act==='nt'){F().gear[k].nt=e.target.value;mark();tipUp(k)}};
 if(!quiet&&matchMedia('(max-width:700px)').matches)box.scrollIntoView({behavior:'smooth',block:'nearest'})};
/* atributos (afixos), GA e têmpera do D4 */
let AFD=null;const afx=()=>AFD?Promise.resolve(AFD):getJ('items/d4-affix.json').then(D=>{D.ix=new Map(D.a.map((r,i)=>[r[0],i]));AFD=D;return D});
const afT=k=>{const i=AFD&&AFD.ix.get(k);return i==null?String(k):AFD.a[i][1]};
const afEn=k=>{const i=AFD&&AFD.ix.get(k);return i==null?'':AFD.a[i][2]};
const C4O=['Sorcerer','Druid','Barbarian','Rogue','Necromancer','Spiritborn','Paladin','Warlock'];
const D4SL={hm:'Helm',ch:'ChestArmor',gl:'Gloves',pa:'Legs',bo:'Boots',am:'Amulet',r1:'Ring',r2:'Ring',s1:'HoradricSeal'};
const afLabs=(k,it)=>{const r=IDX.d4&&IDX.d4.get(String(it.n||'').toLowerCase());let t=r&&AFD.ty[r[4]]?r[4]:D4SL[k]||(/^c\d/.test(k)?'Charm':null);
 if(t&&AFD.ty[t])return AFD.ty[t];return /^w/.test(k)?[0]:[]};
const afCls=m=>{const i=C4O.indexOf(cur.cls);return !m||i<0||((m>>i)&1)};
const pickAf=(k,tp)=>afx().then(D=>{const it=F().gear[k],L=afLabs(k,it),ok=r=>r[4].some(l=>L.includes(l))&&afCls(r[3]);
 if(!tp){const have=new Set((it.af||[]).map(x=>x.k));
  pick({title:'Escolher o atributo',load:()=>Promise.resolve(D),rows:()=>D.a.slice(0,D.na).filter(r=>ok(r)&&!have.has(r[0])),name:r=>r[1],sub:r=>r[2]&&r[2]!==r[1]?r[2]:'',rar:()=>'rare',
   picon:(D,r,px)=>`<span class="pli none" aria-hidden="true" style="width:${px}px;height:${px}px">A</span>`,chips:[['all','Todos']],chip:()=>true,
   onPick:r=>{(it.af||(it.af=[])).push({k:r[0]});mark();drawDoll();openSlot(k)}})}
 else{const rows=[];D.t.forEach(t=>{if(!afCls(t[3])||!(D.tg[t[2]]||[]).some(l=>L.includes(l)))return;t[4].forEach(i=>{const r=D.a[i];if(afCls(r[3]))rows.push([r[0],r[1],r[2],t[0],t[1],t[2]])})});
  const G4={Weapons:'Armas',Offensive:'Ofensivo',Defensive:'Defensivo',Utility:'Utilitário',Mobility:'Mobilidade',Resource:'Recurso'};
  pick({title:'Escolher a têmpera',load:()=>Promise.resolve(D),rows:()=>rows,name:r=>r[1],sub:r=>`Manual: ${r[3]}${r[4]&&r[4]!==r[3]?` (${r[4]})`:''}`,rar:()=>'legendary',
   picon:(D,r,px)=>`<span class="pli none" aria-hidden="true" style="width:${px}px;height:${px}px">T</span>`,
   chips:[['all','Todos'],...[...new Set(rows.map(r=>r[5]))].map(x=>[x,G4[x]||x])],chip:(r,c)=>r[5]===c,
   onPick:r=>{(it.tp||(it.tp=[])).push({k:r[0],m:r[3]});mark();drawDoll();openSlot(k)}})}});
const aspPt=n=>{const r=AIDX.get(String(n).toLowerCase())||(IDX.d4&&IDX.d4.get(String(n).toLowerCase()));return r?(r[1]||r[0]):n};
const prevF=()=>{const a=FA(cur),i=a.findIndex(x=>x[0]===fase);return i>0?cur.data.fases[a[i-1][0]]:null};
const prevHas=k=>{const p=prevF();return !!(p&&p.gear[k])};

/* ---------- gemas (PoE 2 e PoE 1) ---------- */
let SD=null;
const gemChip=(n,kind,i,j)=>{const r=SD&&skFind(SD,n);return `<span class="plchip ${kind}">${skPic(cur.game,SD,r,24,n)}<span>${esc(r&&r[1]?r[1]:n)}</span><button type="button" data-gx="${i}" data-gj="${j}" aria-label="Tirar ${esc(n)}">×</button></span>`};
const gemsHtml=()=>{const f=F();return `<div id="plgems">${f.gems.map((g,i)=>`<div class="plgrow"><div class="plgsk">${g.s?`<button type="button" class="plgs" data-gs="${i}">${skPic(cur.game,SD,SD&&skFind(SD,g.s),40,g.s)}<b>${esc((SD&&skFind(SD,g.s)||[])[1]||g.s)}</b></button>`:`<button type="button" class="btn sm" data-gs="${i}">Escolher a skill</button>`}
  ${cur.game==='poe2'?`<button type="button" class="plws w${g.ws||0}" data-gws="${i}" title="Em qual weapon set esta skill fica">${['Os dois sets','Set I','Set II'][g.ws||0]}</button>`:''}<button type="button" class="plx" data-gdel="${i}" aria-label="Tirar a linha ${i+1}">×</button></div>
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
  if(b.dataset.gws!=null){const g=f.gems[+b.dataset.gws];g.ws=((g.ws||0)+1)%3;if(!g.ws)delete g.ws;mark();redrawGems();return}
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
 return `${g==='poe2'?`<div class="pltree"><p class="meta">Toque nos nós para marcar o caminho da árvore nesta fase. Use Weapon Set I (vermelho) e II (verde) para os pontos que só valem com cada set de armas; o Mestre de Armas (Master at Arms) tem também o Set III (azul). <span id="pltrc">${f.nodes.length+f.w1.length+f.w2.length+(f.w3||[]).length?`<b>${f.nodes.length+f.w1.length+f.w2.length+(f.w3||[]).length}</b> pontos marcados.`:''}</span></p><button type="button" class="btn sm" id="pltreeo">${f.nodes.length+f.w1.length+f.w2.length+(f.w3||[]).length?'Editar a árvore':'Abrir a árvore'}</button>${f.nodes.length+f.w1.length+f.w2.length+(f.w3||[]).length?` <button type="button" class="btn sm ghost" id="pltreec">Limpar</button>`:''}<div id="pltreebox"></div></div>`:''}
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
 (L&&L.length?`<div class="pllist">${L.map(b=>{const n=FA(b).filter(([k])=>b.data.fases[k]&&filled(b.data.fases[k])).length;return `<a class="card plcard" href="#/planner/${b.id}"><div class="tags">${tagG(b.game)}${b.cls?`<span class="tag">${esc(pt(b.game,b.cls))}</span>`:''}${b.asc?`<span class="tag">${esc(pt(b.game,b.asc))}</span>`:''}</div><h3>${esc(b.title)}</h3><p class="meta">${n} de ${G[b.game].fases.length} fases preenchidas · salva em ${esc(when(b.updated_at))}</p><span class="bc-go">Abrir →</span></a>`}).join('')}</div>`:
 `<div class="empty-meta"><p><b>Você ainda não tem builds no Planner.</b> Comece com “Nova build”: escolha o jogo, dê um nome, escolha a classe e monte cada fase.</p></div>`);
 $('plnew').onclick=()=>{history.pushState(null,'','#/planner/nova');drawGame()}};
const drawGame=()=>{const w=W();w.innerHTML=`<p><a href="#/planner">← Minhas builds</a></p>`+head('Nova build','Para qual jogo é a build?')+
 `<div class="plgames">${ORD.map(g=>`<button type="button" class="card plgame" data-g="${g}"><img src="${esc(G[g].ico)}" alt="" width="44" height="44" onerror="this.style.visibility='hidden'"><b>${esc(G[g].nome)}</b><small>${G[g].fases.length} fases · ${G[g].fases.map(f=>f[1]).slice(0,3).join(', ')}…</small></button>`).join('')}</div>`;
 w.querySelectorAll('[data-g]').forEach(b=>b.onclick=()=>{cur=norm({title:'',game:b.dataset.g});dirty=false;fase=G[cur.game].fases[0][0];msg='';slotOn=null;drawEd()});
 const f=w.querySelector('[data-g]');if(f)f.focus()};

const faseHtml=()=>{const g=cur.game,f=F(),A=FA(cur),ix=A.findIndex(x=>x[0]===fase),S=G[g].sec;
 return `<div class="plfase" role="tabpanel" id="plpanel" aria-labelledby="pltab-${fase}">
 ${A[ix]&&A[ix][3]?`<div class="plrow plvar"><label class="plf"><span>Nome da variante</span><input id="plvn" value="${esc(A[ix][1])}" maxlength="40"></label><button type="button" class="btn sm ghost" id="plvdel">Apagar variante</button></div>`:''}<div class="plrow"><label class="plf"><span>${g==='d4'&&ix>0?'Paragon / foco':'Levels desta fase'}</span><input id="pllv" value="${esc(f.lv)}" maxlength="20"></label>${ix>0?`<button type="button" class="btn sm" id="plcopy">Copiar tudo de ${esc(A[ix-1][1])}</button>`:''}</div>
 ${g==='d4'?`<div class="plsub" role="tablist" aria-label="Partes da build">${SUB4.map(([k,t])=>`<button type="button" role="tab" data-s4="${k}" aria-selected="${k===sub4}">${t}</button>`).join('')}</div>`:''}
 <div${g==='d4'&&sub4!=='eq'?' hidden':''}><h3>Equipamento</h3><p class="meta">Toque num espaço para escolher o item. A lista mostra só o que cabe ali, com o nome em português e em inglês.</p>
 <div id="pldollw"></div></div>
 ${S.includes('gems')?`<h3>Gemas</h3><p class="meta">${esc(G[g].gemTxt)}</p><div id="plgemsw">${gemsHtml()}</div>`:''}
 ${g==='d4'?d4Html():''}
 ${S.includes('skills')&&!(g==='d4'&&sub4!=='sk')?`<h3>Skills</h3><p class="meta">${esc(G[g].skTxt)}${cur.cls?'':' Escolha a classe acima para ver as skills dela.'}</p><div id="plskw">${skillsHtml()}</div>`:''}
 ${S.includes('tree')?`<h3>Árvore de passivas</h3><div id="pltreew">${treeHtml()}</div>`:''}
 <h3>Notas da fase</h3><label class="plf"><span>Como jogar, chefes, dicas</span><textarea id="plnotes" rows="3" maxlength="3000">${esc(f.notes)}</textarea></label></div>`};

const drawEd=()=>{const w=W(),b=cur,g=b.game,C=clsOf(g);
 w.innerHTML=`<p><a href="#/planner" id="plback">← Minhas builds</a></p>`+`<h1 class="hh">${b.id?esc(b.title||'Build sem nome'):'Nova build'} ${tagG(g)}</h1>`+
 `<div class="plhead"><label class="plf wide"><span>Nome da build</span><input id="plt" value="${esc(b.title)}" maxlength="80" placeholder="ex.: Minha Cyclone"></label>
 <label class="plf"><span>Classe</span><select id="plc"><option value="">Escolha</option>${Object.keys(C).map(c=>`<option value="${esc(c)}"${b.cls===c?' selected':''}>${esc(pt(g,c))}${pt(g,c)!==c?' ('+esc(c)+')':''}</option>`).join('')}</select></label>
 ${Object.values(C).some(a=>a.length)?`<label class="plf"><span>Ascendancy</span><select id="pla"><option value="">Escolha</option>${(C[b.cls]||[]).map(a=>`<option value="${esc(a)}"${b.asc===a?' selected':''}>${esc(pt(g,a))}${pt(g,a)!==a?' ('+esc(a)+')':''}</option>`).join('')}</select></label>`:''}
 <label class="plf wide"><span>Notas gerais da build</span><textarea id="pln" rows="2" maxlength="3000">${esc(b.data.notas)}</textarea></label></div>
 <div class="pltabs" role="tablist" aria-label="Fases da build">${FA(b).map(([k,t,lv])=>`<button type="button" role="tab" id="pltab-${k}" aria-controls="plpanel" aria-selected="${k===fase}" tabindex="${k===fase?0:-1}" data-f="${k}" class="${filled(b.data.fases[k])?'has':''}"><b>${esc(t)}</b><small>${esc(b.data.fases[k].lv||lv)}</small></button>`).join('')}${G[g].vars&&b.data.vars.length<G[g].vars?`<button type="button" class="plvadd" id="plvadd" title="Variante do endgame: mais Paragon, speed farm, Pit alto…"><b>+ Variante</b><small>do endgame</small></button>`:''}</div>
 ${G[g].vars?`<p class="meta plvh">Crie variantes do endgame, como “280+ Paragon”, “300 Paragon” ou “Speed farm”. Cada uma tem equipamento e skills próprios.</p>`:''}
 <div id="plbody">${faseHtml()}</div>
 <div class="plsave"><button type="button" class="btn" id="plsave">${b.id&&!dirty?'Salvo':'Salvar'}</button>${b.id?`<button type="button" class="btn ghost" id="pldel">Apagar build</button>`:''}<p id="plmsg" class="plmsg${err?' bad':''}" role="status">${esc(msg)}</p></div>`;
 bindEd();warm()};
/* carrega catálogo e lista de skills e redesenha com os ícones */
const warm=()=>{const g=cur.game;Promise.all([cat(g).then(D=>{CD=D}),g==='d4'?asps():0,G[g].sec.some(s=>s==='gems'||s==='skills')?skl(g).then(D=>{SD=D}):0]).then(()=>{if(!cur||cur.game!==g)return;drawDoll();redrawGems();redrawSkills()}).catch(()=>{})};

const bindEd=()=>{const b=cur;
 $('plback').onclick=e=>{if(dirty&&!confirm('Sair sem salvar as alterações?')){e.preventDefault();return}dirty=false};
 $('plt').oninput=e=>{cur.title=e.target.value;mark()};
 $('plc').onchange=e=>{cur.cls=e.target.value;cur.asc='';const a=$('pla');if(a)a.innerHTML='<option value="">Escolha</option>'+(clsOf(cur.game)[cur.cls]||[]).map(x=>`<option value="${esc(x)}">${esc(pt(cur.game,x))}</option>`).join('');mark();slotOn=null;$('plbody').innerHTML=faseHtml();bindFase();warm()};
 const a=$('pla');if(a)a.onchange=e=>{cur.asc=e.target.value;mark()};
 const va=$('plvadd');if(va)va.onclick=()=>{const V=cur.data.vars;let i=1;while(V.some(v=>v.k==='v'+i))i++;const k='v'+i;V.push({k,n:'Variante '+(V.length+1)});
  cur.data.fases[k]=Object.assign(JSON.parse(JSON.stringify(cur.data.fases.end||blankF('Endgame'))),{lv:''});fase=k;slotOn=null;mark();drawEd();const n=$('plvn');if(n){n.focus();n.select()}};
 $('pln').oninput=e=>{cur.data.notas=e.target.value;mark()};
 document.querySelectorAll('.pltabs [data-f]').forEach(t=>{t.onclick=()=>{fase=t.dataset.f;slotOn=null;document.querySelectorAll('.pltabs [data-f]').forEach(x=>{x.setAttribute('aria-selected',String(x===t));x.tabIndex=x===t?0:-1});$('plbody').innerHTML=faseHtml();bindFase()};
  t.onkeydown=e=>{if(e.key!=='ArrowRight'&&e.key!=='ArrowLeft')return;const A=[...document.querySelectorAll('.pltabs [data-f]')],i=A.indexOf(t),n=A[(i+(e.key==='ArrowRight'?1:A.length-1))%A.length];n.focus();n.click()}});
 $('plsave').onclick=save;if($('pldel'))$('pldel').onclick=del;bindFase()};

const tabMark=()=>{const t=document.getElementById('pltab-'+fase);if(t&&cur){t.classList.toggle('has',!!filled(F()));t.querySelector('small').textContent=F().lv||''}};
const bindFase=()=>{const f=F();if(cur.game==='d4'&&sub4!=='eq'){const d=$('pldollw');if(d)d.innerHTML=''}else drawDoll();bind4();
 const vn=$('plvn');if(vn)vn.oninput=()=>{const v=cur.data.vars.find(x=>x.k===fase);if(!v)return;v.n=vn.value.slice(0,40)||'Variante';const t=document.querySelector(`#pltab-${fase} b`);if(t)t.textContent=v.n;mark()};
 const vd=$('plvdel');if(vd)vd.onclick=()=>{if(filled(f)&&!confirm('Apagar esta variante e tudo o que tem nela?'))return;cur.data.vars=cur.data.vars.filter(x=>x.k!==fase);delete cur.data.fases[fase];fase='end';slotOn=null;mark();drawEd()};
 $('pllv').oninput=e=>{f.lv=e.target.value;mark()};
 $('plnotes').oninput=e=>{f.notes=e.target.value;mark()};
 const tr=()=>{const t=$('pltree');if(t)t.oninput=e=>{f.tree=e.target.value;mark()};const o=$('pltreeo');if(o)o.onclick=openTree;const c=$('pltreec');if(c)c.onclick=()=>{if(!confirm('Tirar todos os pontos marcados nesta fase?'))return;f.nodes=[];f.w1=[];f.w2=[];f.w3=[];f.a=[];mark();$('pltreew').innerHTML=treeHtml();tr()}};tr();
 $('pldollw').onclick=e=>{const sw=e.target.closest('[data-swap]');if(sw){swap=+sw.dataset.swap;slotOn=null;drawDoll();return}const c=e.target.closest('[data-slot]');if(!c)return;const k=c.dataset.slot;if(!F().gear[k])pickItem(k,slotDef(k)[1],slotDef(k)[2]);openSlot(k)};
 bindGems();bindSkills();
 const c=$('plcopy');if(c)c.onclick=()=>{const p=prevF();if(!p)return;if(filled(f)&&!confirm('Isto troca tudo desta fase (itens, gemas, skills, árvore e notas) pelo da fase anterior. Continuar?'))return;
  const lv=f.lv;cur.data.fases[fase]=Object.assign(JSON.parse(JSON.stringify(p)),{lv});slotOn=null;$('plbody').innerHTML=faseHtml();bindFase();mark()}};

/* ---------- árvore do PoE 2 (clicável) ---------- */
const openTree=()=>{const box=$('pltreebox');if(!box)return;if(!window.__plTree){box.innerHTML='<p class="meta">A árvore clicável não carregou. Recarregue a página.</p>';return}
 box.innerHTML='<p class="meta">Carregando a árvore…</p>';
 window.__plTree(box,{cls:cur.cls,asc:cur.asc,nodes:F().nodes.slice(),w1:(F().w1||[]).slice(),w2:(F().w2||[]).slice(),w3:(F().w3||[]).slice(),a:(F().a||[]).slice(),prev:(prevF()||{}).nodes||[],onChange:(ids,a,b,c,asc)=>{const f=F();f.nodes=ids;f.w1=a||[];f.w2=b||[];f.w3=c||[];if(asc)f.a=asc;mark();const m=$('pltrc');if(m){const n=ids.length+f.w1.length+f.w2.length+f.w3.length;m.innerHTML=n?`<b>${n}</b> pontos marcados.`:''}}})};

const body=()=>{const d=JSON.parse(JSON.stringify(cur.data));FA(cur).forEach(([k])=>{const f=d.fases[k];f.gems=f.gems.filter(g=>g.s||g.sup.length);f.sk=f.sk.filter(s=>s.s);f.pas=f.pas.filter(Boolean)});return{game:cur.game,title:cur.title.trim(),cls:cur.cls,asc:cur.asc,data:d}};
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
let rzT=0,rzU=0;addEventListener('resize',()=>{clearTimeout(rzT);rzT=setTimeout(()=>{if(!cur||!$('pldollw'))return;const u=unit(G[cur.game].doll.c);if(u!==rzU){rzU=u;drawDoll()}},150)});
/* ---------- D4: árvore de skills, Paragon, mercenários e War Plan ---------- */
const SUB4=[['eq','Equipamento'],['sk','Skills e árvore'],['pg','Paragon'],['mc','Mercenários'],['wp','War Plan']];let sub4='eq';
let P4=null;const d4p=()=>getJ('items/d4-plan.json').then(D=>{P4=D;return D});
const p4i=(i,px,extra='')=>{if(!P4||i==null||i<0)return '';const c=P4.ic,sc=px/c.t;return `<span class="pli p4i ${extra}" aria-hidden="true" style="width:${px}px;height:${px}px;background-image:url(${c.sh});background-size:${c.cols*px}px auto;background-position:-${(i%c.cols)*px}px -${Math.floor(i/c.cols)*px}px"></span>`};
const TKEY={Paladin:'Paladin_NEW'};
const sumR=o=>Object.values(o||{}).reduce((a,b)=>a+b,0);
const d4Html=()=>{const f=F();if(sub4==='eq'||sub4==='sk'&&false)return '';
 if(sub4==='sk')return `<h3>Árvore de skills</h3><p class="meta">Toque num nó para ver o que ele faz e marcar pontos. Arraste para andar pela árvore.</p><div id="plst4" class="pl4t">${cur.cls?'<p class="meta">Carregando a árvore…</p>':'<p class="meta">Escolha a classe acima.</p>'}</div>`;
 if(sub4==='pg')return `<h3>Paragon</h3><p class="meta">Adicione os tabuleiros (boards) na ordem da build, marque os nós e escolha o glyph de cada um.</p><div id="plpg4">${cur.cls?'<p class="meta">Carregando…</p>':'<p class="meta">Escolha a classe acima.</p>'}</div>`;
 if(sub4==='mc')return `<h3>Mercenários</h3><p class="meta">Escolha o mercenário contratado, o de reforço e as skills do contratado.</p><div id="plmc4"><p class="meta">Carregando…</p></div>`;
 if(sub4==='wp')return `<h3>War Plan</h3><p class="meta">Escolha um plano e marque os pontos de cada árvore.</p><div id="plwp4"><p class="meta">Carregando…</p></div>`;return ''};
/* árvore genérica (classe, mercenário, War Plan) */
/* números dos tooltips do D4: ⟦i|formato⟧ trocado pelo valor no rank escolhido */
const d4V=(r,rk)=>{const V=r[6]||[],k=Math.min(Math.max(rk||1,1),15);return String(r[5]||'').replace(/⟦(\d+)\|([^⟧]*)⟧/g,(m,i,f)=>{let v=V[+i];if(Array.isArray(v))v=v[k-1];if(v==null)return '#';const d=+((f.match(/\d/)||[])[0]||1);
 return v.toLocaleString('pt-BR',{maximumFractionDigits:d})+(f.includes('%')?'%':'')+(f.includes('x')?' [×]':f.includes('+')?' [+]':'')}).replace(/(\d+(?:,\d+)?)?(\s*)\|\d([^:;|⟦⟧\n]{1,24}):([^;|⟦⟧\n]{1,24});/g,(m,n,sp,a,b)=>(n||'')+sp+(n==='1'?a:b))};
const d4Tree=(host,key,al,onCh)=>{const T=P4&&P4.tr[key];if(!T){host.innerHTML='<p class="meta">Árvore não encontrada.</p>';return}
 const [N,C]=T,R=P4.rw,xs=N.map(n=>n[0]),ys=N.map(n=>n[1]),x0=Math.min(...xs),y0=Math.min(...ys),W=Math.max(...xs)-x0||1,H=Math.max(...ys)-y0||1;
 const RN=N.map((n,i)=>[n,i]).filter(([n])=>n[2]>=0);let dmin=1e9;for(const [a] of RN)for(const [b] of RN)if(a!==b){const d=Math.hypot(a[0]-b[0],a[1]-b[1]);if(d<dmin)dmin=d}
 const fit=Math.min((host.clientWidth-20)/(W+600),9),base=Math.max(fit,Math.min(0.2,38/dmin));let z=host._z!=null?host._z:(N.length>40?base:fit),sel=host._sel;
 const sz=n=>{if(n[2]<0)return 12;const t=R[n[2]][0];return t===0?42:t===2?32:26};
 const draw=()=>{const pad=40,X=n=>(n[0]-x0)*z+pad,Y=n=>(n[1]-y0)*z+pad,w=W*z+2*pad,h=H*z+2*pad,pts=sumR(al);
  const sc=host.querySelector('.pl4sc'),sl=sc?sc.scrollLeft:null,stp=sc?sc.scrollTop:null;
  host.innerHTML=`<div class="pl4bar"><b>${pts}</b> ponto${pts===1?'':'s'}<span></span><button type="button" class="btn sm ghost" data-z="1" aria-label="Aproximar">+</button><button type="button" class="btn sm ghost" data-z="-1" aria-label="Afastar">−</button>${pts?'<button type="button" class="btn sm ghost" data-z="0">Limpar</button>':''}</div>
  <div class="pl4sc"><div class="pl4cv" style="width:${w}px;height:${h}px"><svg width="${w}" height="${h}" aria-hidden="true">${C.map(([a,b])=>{const A=N[a],B=N[b];if(!A||!B)return '';const on=(al[a]||A[3])&&(al[b]||B[3]);return `<line x1="${X(A)}" y1="${Y(A)}" x2="${X(B)}" y2="${Y(B)}" class="${on?'on':''}"/>`}).join('')}</svg>
  ${N.map((n,i)=>{const r=n[2]>=0?R[n[2]]:null,s=sz(n),v=al[i]||0;if(!r)return `<i class="pl4r${n[3]?' root':''}" style="left:${X(n)-s/2}px;top:${Y(n)-s/2}px;width:${s}px;height:${s}px"></i>`;
   return `<button type="button" class="pl4n t${r[0]}${v?' on':''}${sel===i?' sel':''}" data-n="${i}" style="left:${X(n)-s/2}px;top:${Y(n)-s/2}px;width:${s}px;height:${s}px" aria-label="${esc(r[1])}: ${v} de ${r[3]}">${p4i(r[4],s-6)}${v?`<em>${v}</em>`:''}</button>`}).join('')}</div></div>
  <div class="pl4info" aria-live="polite">${sel!=null&&N[sel]&&N[sel][2]>=0?(()=>{const r=R[N[sel][2]],v=al[sel]||0;return `<div class="pl4ih">${p4i(r[4],44)}<div><b>${esc(r[1])}</b>${r[2]&&r[2]!==r[1]?`<small>${esc(r[2])}</small>`:''}<small>${['Skill','Melhoria','Passiva'][r[0]]||''} · ${v} de ${r[3]} ponto${r[3]===1?'':'s'}</small></div></div>
   <div class="pl4ib"><button type="button" class="btn sm ghost" data-r="-1"${v?'':' disabled'}>−</button><button type="button" class="btn sm" data-r="1"${v<r[3]?'':' disabled'}>+</button>${r[3]>1?`<button type="button" class="btn sm ghost" data-r="9"${v<r[3]?'':' disabled'}>Máximo</button>`:''}</div>${r[3]>=5?`<div class="pl4rk" role="group" aria-label="Escolher o rank"><small>Rank:</small>${[...Array(r[3]+1).keys()].map(k=>`<button type="button" data-rv="${k}" aria-pressed="${k===v}">${k}</button>`).join('')}</div>`:''}
   <p>${esc(d4V(r,v)).replace(/\n/g,'<br>')}</p>${r[6]&&r[6].some(Array.isArray)?`<p class="meta">Valores no rank ${Math.min(Math.max(v,1),15)}${v?'':' (sem pontos: mostrando o rank 1)'}. Bônus de itens e Paragon não entram na conta.</p>`:''}${/#/.test(d4V(r,v))?'<p class="meta">“#”: valor que depende dos atributos do personagem (vida, velocidade de ataque, itens).</p>':''}`})():'<p class="meta">Toque num nó para ver a descrição.</p>'}</div>`;
  const nsc=host.querySelector('.pl4sc');if(sl!=null){nsc.scrollLeft=sl;nsc.scrollTop=stp}else{const rt=N.findIndex(n=>n[3]);const c=rt>=0?N[rt]:[x0+W/2,y0+H/2];nsc.scrollLeft=Math.max(0,X(c)-nsc.clientWidth/2);nsc.scrollTop=Math.max(0,Y(c)-nsc.clientHeight/2)}};
 host.onclick=e=>{const b=e.target.closest('[data-n],[data-r],[data-z],[data-rv]');if(!b)return;
  if(b.dataset.rv!=null&&sel!=null){const r=R[N[sel][2]],k=Math.max(0,Math.min(r[3],+b.dataset.rv));if(k)al[sel]=k;else delete al[sel];onCh();draw();return}
  if(b.dataset.z!=null){const k=+b.dataset.z;if(!k){if(!confirm('Tirar todos os pontos desta árvore?'))return;for(const i in al)delete al[i];onCh()}else{const sc=host.querySelector('.pl4sc'),cx=(sc.scrollLeft+sc.clientWidth/2)/z,cy=(sc.scrollTop+sc.clientHeight/2)/z;z=Math.max(fit,Math.min(0.6,z*(k>0?1.3:1/1.3)));host._z=z;draw();sc.scrollLeft=cx*z-sc.clientWidth/2;const s2=host.querySelector('.pl4sc');s2.scrollLeft=cx*z-s2.clientWidth/2;s2.scrollTop=cy*z-s2.clientHeight/2;return}draw();return}
  if(b.dataset.n!=null){const i=+b.dataset.n;if(sel===i||!al[i]){const r=R[N[i][2]];if(!al[i]&&r){al[i]=1;onCh()}}sel=host._sel=i;draw();return}
  if(b.dataset.r!=null&&sel!=null){const r=R[N[sel][2]],k=+b.dataset.r,v=al[sel]||0;const nv=k===9?r[3]:Math.max(0,Math.min(r[3],v+k));if(nv)al[sel]=nv;else delete al[sel];onCh();draw()}};
 /* arrastar para andar */
 let dr=null;host.onpointerdown=e=>{const sc=e.target.closest('.pl4sc');if(!sc||e.pointerType==='touch'||e.target.closest('button'))return;dr={x:e.clientX,y:e.clientY,l:sc.scrollLeft,t:sc.scrollTop,sc}};
 host.onpointermove=e=>{if(!dr)return;dr.sc.scrollLeft=dr.l-(e.clientX-dr.x);dr.sc.scrollTop=dr.t-(e.clientY-dr.y)};host.onpointerup=host.onpointerleave=()=>{dr=null};
 draw()};
/* Paragon */
const PGC=['#8a8378','#8a8378','#5f8ff0','#e3c74a','#f2811d'];
const d4Para=host=>{const f=F(),B=(P4.pb[cur.cls]||[]),NT=P4.nt;let info=host._info||'';
 const bd=k=>B.find(b=>b[0]===k);const tot=f.pg.reduce((a,b)=>a+b.n.length,0);
 const cell=(w,r,i)=>{const x=i%w,y=Math.floor(i/w);return r===1?[w-1-y,x]:r===2?[w-1-x,w-1-y]:r===3?[y,w-1-x]:[x,y]};
 const glN=k=>{const g=P4.gl.find(x=>x[0]===k);return g?g[1]:''};
 host.innerHTML=`<div class="pl4bar"><b>${tot}</b> pontos de Paragon<span></span>${f.pg.length<10?`<button type="button" class="btn sm" data-pa="add">+ Tabuleiro</button>`:''}</div>
 ${f.pg.length?'':'<p class="meta">Nenhum tabuleiro ainda. O primeiro costuma ser o inicial (Start).</p>'}
 ${f.pg.map((p,bi)=>{const b=bd(p.b);if(!b)return '';const w=b[3],P=b[4].map((t,i)=>t<0?null:cell(w,p.r,i)).filter(Boolean),mx=Math.min(...P.map(q=>q[0])),my=Math.min(...P.map(q=>q[1])),gw=Math.max(...P.map(q=>q[0]))-mx+1,gh=Math.max(...P.map(q=>q[1]))-my+1,cs=Math.max(9,Math.min(20,Math.floor((host.clientWidth-30)/gw)));
  return `<div class="pl4pb"><div class="pl4pbh"><b>${bi+1}. ${esc(b[1])}</b>${b[2]&&b[2]!==b[1]?`<small>${esc(b[2])}</small>`:''}<small>${p.n.length} pontos</small><span></span>
  <button type="button" class="btn sm ghost" data-pa="glyph" data-b="${bi}">${p.g?'Glyph: '+esc(glN(p.g)):'+ Glyph'}</button>${p.g?`<label class="pl4gl">Nível <input type="number" min="0" max="100" inputmode="numeric" data-gl="${bi}" value="${p.gl||''}"></label>`:''}
  <button type="button" class="btn sm ghost" data-pa="rot" data-b="${bi}" aria-label="Girar o tabuleiro">⟳</button>${bi?`<button type="button" class="btn sm ghost" data-pa="up" data-b="${bi}" aria-label="Subir">↑</button>`:''}<button type="button" class="plx" data-pa="del" data-b="${bi}" aria-label="Tirar o tabuleiro">×</button></div>
  <div class="pl4grid" style="--cs:${cs}px;width:${gw*cs}px;height:${gh*cs}px">${b[4].map((t,i)=>{if(t<0)return '';const [x,y]=cell(w,p.r,i),nd=NT[t],on=p.n.includes(i);
   return `<button type="button" class="pl4c k${nd[5]||''}${on?' on':''}" data-b="${bi}" data-c="${i}" style="left:${(x-mx)*cs}px;top:${(y-my)*cs}px;--pc:${nd[5]==='gate'?'#4fc3c3':nd[5]==='socket'?'#b67cff':nd[5]==='start'?'#fff':PGC[nd[1]]||'#888'}" aria-label="${esc(nd[2]||nd[3].split('\n')[0])}"></button>`}).join('')}</div></div>`}).join('')}
 <div class="pl4info" aria-live="polite">${info}</div>`;
 host.onclick=e=>{const c=e.target.closest('[data-c]');if(c){const p=f.pg[+c.dataset.b],i=+c.dataset.c,b=bd(p.b),nd=NT[b[4][i]];const k=p.n.indexOf(i);if(k>=0)p.n.splice(k,1);else p.n.push(i);
   host._info=`<b>${esc(nd[2]||(['Nó comum','','Nó mágico','Nó raro','Nó lendário'][nd[1]]||'Nó'))}</b>${nd[4]&&nd[4]!==nd[2]?` <small>(${esc(nd[4])})</small>`:''}<p>${esc(nd[3]||'').replace(/\n/g,'<br>')}</p>${nd[5]==='socket'?'<p class="meta">Encaixe de glyph: escolha o glyph no botão do tabuleiro.</p>':''}`;mark();d4Para(host);return}
  const a=e.target.closest('[data-pa]');if(!a)return;const bi=+a.dataset.b,t=a.dataset.pa;
  if(t==='add'){const used=new Set(f.pg.map(p=>p.b));pick({title:'Escolher o tabuleiro',load:()=>Promise.resolve(P4),rows:()=>B.filter(b=>!used.has(b[0])),name:r=>r[1],sub:r=>r[2]&&r[2]!==r[1]?r[2]:'',rar:()=>'rare',picon:(D,r,px)=>`<span class="pli none" aria-hidden="true" style="width:${px}px;height:${px}px">▦</span>`,onPick:r=>{f.pg.push({b:r[0],r:0,g:'',gl:0,n:[]});mark();d4Para(host)}})}
  else if(t==='del'){if(f.pg[bi].n.length&&!confirm('Tirar este tabuleiro e os pontos dele?'))return;f.pg.splice(bi,1);mark();d4Para(host)}
  else if(t==='rot'){f.pg[bi].r=(f.pg[bi].r+1)%4;mark();d4Para(host)}
  else if(t==='up'){const x=f.pg.splice(bi,1)[0];f.pg.splice(bi-1,0,x);mark();d4Para(host)}
  else if(t==='glyph')pick({title:'Escolher o glyph',load:()=>Promise.resolve(P4),rows:()=>P4.gl.filter(g=>!g[3]||g[3].split(',').includes(cur.cls)),name:r=>r[1],sub:r=>[r[2]&&r[2]!==r[1]?r[2]:'',r[4]>=2?'Lendário':'Raro',(r[6]||'').split('\n')[0]].filter(Boolean).join(' · '),rar:r=>r[4]>=2?'legendary':'rare',picon:(D,r,px)=>p4i(r[5],px)||`<span class="pli none" style="width:${px}px;height:${px}px">◆</span>`,
   chips:[['all','Todos'],['1','Raros'],['2','Lendários']],chip:(r,c)=>c==='1'?r[4]<2:r[4]>=2,onPick:r=>{f.pg[bi].g=r[0];mark();d4Para(host)}})};
 host.oninput=e=>{const g=e.target.closest('[data-gl]');if(g){f.pg[+g.dataset.gl].gl=Math.max(0,Math.min(100,+g.value||0));mark()}}};
const d4Merc=host=>{const f=F(),M=P4.mer,m=f.mc;
 host.innerHTML=`<div class="plf"><span>Contratado</span><div class="plchips">${M.map(x=>`<button type="button" class="plchip${m.m===x[0]?' on':''}" data-m="${x[0]}" aria-pressed="${m.m===x[0]}">${esc(x[1])}</button>`).join('')}</div></div>
 <div class="plf"><span>Reforço</span><div class="plchips">${M.filter(x=>x[0]!==m.m).map(x=>`<button type="button" class="plchip${m.r===x[0]?' on':''}" data-rf="${x[0]}" aria-pressed="${m.r===x[0]}">${esc(x[1])}</button>`).join('')}</div></div>
 ${m.m?`<h4>Skills de ${esc((M.find(x=>x[0]===m.m)||[])[1]||'')}</h4><div id="plmct" class="pl4t"></div>`:''}`;
 host.querySelectorAll('[data-m]').forEach(b=>b.onclick=()=>{if(m.m!==b.dataset.m){m.m=b.dataset.m;m.n={};if(m.r===m.m)m.r=''}mark();d4Merc(host)});
 host.querySelectorAll('[data-rf]').forEach(b=>b.onclick=()=>{m.r=m.r===b.dataset.rf?'':b.dataset.rf;mark();d4Merc(host)});
 const t=$('plmct');if(t)d4Tree(t,(M.find(x=>x[0]===m.m)||[])[2],m.n,mark)};
let wp4='Warplans_General';
const d4WP=host=>{const f=F();host.innerHTML=`<div class="plchips pl4wp">${P4.wp.map(w=>{const n=sumR(f.wp[w[0]]);return `<button type="button" class="plchip${wp4===w[0]?' on':''}" data-w="${w[0]}" aria-pressed="${wp4===w[0]}">${p4i(w[3],22)}${esc(w[1])}${n?` <b>${n}</b>`:''}</button>`}).join('')}</div><div id="plwpt" class="pl4t"></div>`;
 host.querySelectorAll('[data-w]').forEach(b=>b.onclick=()=>{wp4=b.dataset.w;const t=$('plwpt');if(t){t._z=null;t._sel=null}d4WP(host)});
 const al=f.wp[wp4]||(f.wp[wp4]={});d4Tree($('plwpt'),wp4,al,()=>{mark();if(!Object.keys(al).length)delete f.wp[wp4];const c=host.querySelector(`[data-w="${wp4}"]`);if(c){const n=sumR(f.wp[wp4]);let x=c.querySelector('b');if(n){if(!x){x=document.createElement('b');c.append(' ',x)}x.textContent=n}else if(x)x.remove()}})};
const bind4=()=>{if(cur.game!=='d4')return;document.querySelectorAll('[data-s4]').forEach(b=>b.onclick=()=>{sub4=b.dataset.s4;slotOn=null;$('plbody').innerHTML=faseHtml();bindFase()});
 if(sub4==='eq')return;d4p().then(()=>{if(!cur||cur.game!=='d4')return;const f=F();
  if(sub4==='sk'&&cur.cls){const h=$('plst4');if(h)d4Tree(h,TKEY[cur.cls]||cur.cls,f.st,mark)}
  if(sub4==='pg'&&cur.cls){const h=$('plpg4');if(h)d4Para(h)}
  if(sub4==='mc'){const h=$('plmc4');if(h)d4Merc(h)}
  if(sub4==='wp'){const h=$('plwp4');if(h)d4WP(h)}}).catch(()=>say('Não foi possível carregar os dados do D4.',true))};
/* janela do item no estilo do jogo */
const TIPK={poe2:'poe',poe1:'poe',d4:'d4',d3:'d3',d2:'d2'};
const tipHtml=k=>{const it=F().gear[k];if(!it)return '';const g=cur.game,d=slotDef(k)||[k,k],r=IDX[g]?IDX[g].get(it.n.toLowerCase()):null;
 const leg=it.r==='legendary',nm=r?(r[1]||r[0]):leg?aspPt(it.n):it.n,en=r&&r[1]&&r[1]!==r[0]?r[0]:leg&&aspPt(it.n)!==it.n?it.n:'';
 const base=r?String(r[4]||'').split(' / '):[],ico=r&&r[6]>=0?pic(CD,r[6],g.startsWith('poe')?78:64,r[0]):(it.asp&&aspIco(it.asp,64))||'';
 const rl=rarL(it.r)||'',L=[];
 if(base[0]&&r&&r[3]!=='base')L.push(`<p class="tk">${esc(base[1]||base[0])}${base[1]&&base[1]!==base[0]?` <i>(${esc(base[0])})</i>`:''}</p>`);
 L.push(`<p class="tk">${esc(d[1])} · ${esc(rl)}</p>`);
 const mods=(it.mods||[]).map(modOf).filter(Boolean);
 if(mods.length){L.push('<hr>');mods.forEach(m=>L.push(`<p class="tm g${m.r[0]}${m.r[4]?' des':''}">${esc(m.r[3][m.t][1]).replace(/\n/g,'<br>')}</p>`))}
 if(g==='d4'&&((it.af&&it.af.length)||(it.tp&&it.tp.length))){L.push('<hr>');(it.af||[]).forEach(x=>L.push(`<p class="tm${x.ga?' ga':''}">${x.ga?'★ ':''}${esc(afT(x.k))}</p>`));(it.tp||[]).forEach(x=>L.push(`<p class="tm tp">⚒ ${esc(afT(x.k))}</p>`))}
 if(it.asp&&!leg)L.push(`<hr><p class="tm asp">✦ ${esc(aspPt(it.asp))}</p>`);else if(leg)L.push(`<hr><p class="tm asp">✦ Aspect lendário</p>`);
 if(it.soc&&it.soc.length)L.push(`<hr><p class="ts">${it.soc.map(s=>{const q=IDX[g]&&IDX[g].get(s.toLowerCase());return `<span>${q?pic(CD,q[6],22,s):'◆'} ${esc(q?(q[1]||q[0]):s)}</span>`}).join('')}</p>`);
 if(it.nt)L.push(`<hr><p class="tn">${esc(it.nt)}</p>`);
 return `<div class="tip t-${TIPK[g]} r-${it.r||'txt'}" style="--rc:${rcol(it.r)||'#cfc8bd'}"><div class="tip-h"><b>${esc(nm)}</b>${en?`<small>${esc(en)}</small>`:''}</div><div class="tip-b">${ico?`<div class="tip-i">${ico}</div>`:''}${L.join('')}</div></div>`};
const tipUp=k=>{const t=$('pltip');if(t&&slotOn===k)t.innerHTML=tipHtml(k)};
/* janela ao passar o mouse no boneco (computador) */
const hoverTip=()=>{const w=$('pldollw');if(!w||!matchMedia('(hover:hover)').matches)return;let fl=$('plfloat');
 if(!fl){fl=document.createElement('div');fl.id='plfloat';fl.setAttribute('data-noptn','');fl.hidden=true;document.body.appendChild(fl)}
 w.onpointerover=e=>{const c=e.target.closest('[data-slot]');if(!c||!F().gear[c.dataset.slot]){fl.hidden=true;return}fl.innerHTML=tipHtml(c.dataset.slot);fl.hidden=false;const b=c.getBoundingClientRect(),fw=fl.offsetWidth,fh=fl.offsetHeight;
  let x=b.right+10;if(x+fw>innerWidth-8)x=b.left-fw-10;if(x<8)x=8;let y=Math.min(innerHeight-fh-8,Math.max(8,b.top));fl.style.left=x+'px';fl.style.top=y+'px'};
 w.onpointerleave=()=>{fl.hidden=true}};
/* afixos do PoE 2 */
const modsUI=k=>{const box=$('plmods');if(!box)return;mods2().then(D=>{const it=F().gear[k];if(!it||!$('plmods'))return;const pg=D.b[it.n];
 if(!pg){box.innerHTML='<p class="meta">Esta base não tem lista de afixos.</p>';return}
 const L=(it.mods||[]).map(x=>({x,m:modOf(x)})),cnt=g=>L.filter(o=>o.m&&o.m.r[0]===g).length,mx=it.r==='magic'?1:3;
 box.innerHTML=`${L.map(({x,m},j)=>m?`<div class="plmod g${m.r[0]}${m.r[4]?' des':''}"><small>${m.r[0]===1?'Prefixo':'Sufixo'}${m.r[4]?' · Desecrated':''}</small><select data-mt="${j}" aria-label="Tier">${m.r[3].map((q,ti)=>`<option value="${q[0]}"${ti===m.t?' selected':''}>T${m.r[3].length-ti} (nível ${q[0]}) ${esc(q[1].split('\n')[0])}</option>`).join('')}</select><button type="button" class="plx" data-mx="${j}" aria-label="Tirar">×</button></div>`:'').join('')}
 <div class="plmodb">${cnt(1)<mx?`<button type="button" class="btn sm ghost" data-ma="1">+ Prefixo</button>`:''}${cnt(2)<mx?`<button type="button" class="btn sm ghost" data-ma="2">+ Sufixo</button>`:''}<small>${cnt(1)}/${mx} prefixos · ${cnt(2)}/${mx} sufixos</small></div>`;
 box.onchange=e=>{const s=e.target.closest('[data-mt]');if(s){it.mods[+s.dataset.mt].l=+s.value;mark();drawDoll();tipUp(k)}};tipUp(k);
 box.onclick=e=>{const b=e.target.closest('button');if(!b)return;
  if(b.dataset.mx!=null){it.mods.splice(+b.dataset.mx,1);if(!it.mods.length)delete it.mods;mark();modsUI(k);return}
  if(b.dataset.ma){const gen=+b.dataset.ma,have=new Set(L.map(o=>o.m&&o.m.i));
   const tx=r=>(r[2]+' '+r[1]).toLowerCase();
   pick({title:gen===1?'Escolher o prefixo':'Escolher o sufixo',load:()=>Promise.resolve(D),rows:()=>D.pg[pg].map(i=>D.m[i]).filter(r=>r[0]===gen&&!have.has(MIXG[mgk()].get(r[2]))),name:r=>r[1].split('\n').join(' · '),sub:r=>(r[4]?'Desecrated · ':'')+r[3].length+' tiers · '+r[2].split('\n').join(' · '),rar:r=>r[4]?'unique':gen===1?'magic':'rare',
    picon:(D,r,px)=>`<span class="pli none" aria-hidden="true" style="width:${px}px;height:${px}px">${gen===1?'P':'S'}</span>`,
    chips:[['all','Todos'],['phys','Dano físico'],['ele','Elemental (fogo, frio, raio)'],['atk','Ataque e crítico'],['def','Vida, defesa e resistências'],['attr','Atributos'],...(cur.game==='poe2'?[['des','Desecrated']]:[])],
    chip:(r,c)=>{const t=tx(r);return c==='phys'?/physical/.test(t):c==='ele'?/fire|cold|lightning|elemental/.test(t):c==='atk'?/attack|critical|accuracy|speed/.test(t):c==='def'?/life|mana|armour|evasion|energy shield|resist|block/.test(t):c==='attr'?/strength|dexterity|intelligence|attribute/.test(t):c==='des'?!!r[4]:true},
    onPick:r=>{(it.mods||(it.mods=[])).push({e:r[2],l:r[3][r[3].length-1][0]});mark();openSlot(k);drawDoll()}})}}}).catch(()=>{box.innerHTML='<p class="meta">Não foi possível carregar os afixos.</p>'})};
window.__plDemo=g=>{cur=norm({title:'Teste',game:g||'poe2'});fase=G[cur.game].fases[0][0];dirty=false;slotOn=null;drawEd()};
addEventListener('poe2-acc',()=>{const a=acc();if(document.body.dataset.view!=='planner')return;const u=a.user&&a.user();if(!u||!L)draw(sub)});
if(window.__plPend!=null){const p=window.__plPend;window.__plPend=null;draw(p)}
})();
