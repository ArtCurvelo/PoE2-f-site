"""Ficha completa de cada item (poe2db em português): propriedades, requisitos, efeitos, texto e onde cai.
Atualiza builds/eq/*.json com props, req, fx, flav e src."""
import json,glob,os,re,html,subprocess,time,urllib.parse as UP
S='/tmp/claude-0/s/760956131925/scratchpad/';C='/home/user/cyclone-duelist-estudo/'
M=json.load(open(S+'pt/map2.json'))
K=lambda t:re.sub(r'[^a-z0-9]','',(t or '').lower())
SL={K(UP.unquote(h).replace('_',' ')):h for h in M}
os.makedirs(S+'uq',exist_ok=True)
def page(en):
    h=SL.get(K(en)) or re.sub(r"[',]",'',en).replace(' ','_')
    f=S+'uq/'+re.sub(r'[^A-Za-z0-9_-]','',UP.unquote(h))+'.html'
    if not os.path.exists(f):
        r=subprocess.run(['curl','-s','-f','-A','Mozilla/5.0','-o',f,'https://poe2db.tw/pt/'+h]);time.sleep(0.35)
        if r.returncode:open(f,'w').write('')
    return open(f,encoding='utf-8',errors='ignore').read()
def txt(x):
    x=re.sub(r'<br\s*/?>','\n',x);x=re.sub(r'<span class="ndash">—</span>','–',x)
    return re.sub(r'[ \t]+',' ',html.unescape(re.sub(r'<[^>]+>','',x))).strip()
def parse(en):
    s=page(en)
    i=s.find('class="newItemPopup')
    if i<0:return None
    j=s.find('class="itemboximage"',i);p=s[i:j if j>0 else i+20000]
    o={}
    props=[txt(m) for m in re.findall(r'<div class="property">(.*?)</div>',p,re.S)]
    PR={'Base Movement Speed':'Velocidade de movimento base','Throw Time':'Tempo de arremesso','Detonation Type':'Tipo de detonação','Proximity':'Proximidade','Reload Time':'Tempo de recarga','Sec':'s'}
    def pr(x):
        for a,b in PR.items():x=x.replace(a,b)
        return x
    o['props']=[pr(x) for x in props if x and not x.startswith('Qualidade')]
    r=re.search(r'<div class="requirements">(.*?)</div>',p,re.S)
    if r:o['req']=re.sub(r'^Requer:\s*','',txt(r.group(1)))
    fx=[]
    for cls,m in re.findall(r'<div class="(implicitMod|explicitMod|enchantMod|runeMod)">(.*?)</div>',p,re.S):
        t=txt(m)
        if t and 'Hidden' not in t and '[' not in t and not re.fullmatch(r'[a-z ]+',t):fx.append(t)
    o['fx']=fx
    fl=re.search(r'<div class="FlavourText">(.*?)</div>',p,re.S)
    if fl:o['flav']=txt(fl.group(1))
    lim=re.search(r'<div class="name">Limit</div>\s*<div class="value">(.*?)</div>',s,re.S)
    if lim:o['lim']=txt(lim.group(1))
    return o
def src_of(lim):
    if not lim:return None
    m=re.match(r'「(.+?)」\s*Dropped by',lim)
    MEC={'Expedition':'da mecânica Expedição (Expedition)','Breach':'da mecânica Fenda (Breach)','Delirium':'da mecânica Delírio (Delirium)','Ritual':'da mecânica Ritual','Abyss':'do Abismo (Abyss)'}
    if m:
        b=m.group(1)
        if b in MEC:return {'k':'boss','t':f'Só vem {MEC[b]}. Não cai de monstros comuns: faça essa mecânica nos mapas ou compre no Trade.','b':b}
        return {'k':'boss','t':f'Só cai do chefe {b}. Não cai de monstros comuns: para garantir, mate esse chefe ou compre no Trade.','b':b}
    return {'k':'unknown','t':'Restrição de drop (poe2db): '+lim}
EN=lambda it:it.get('en') or it['n']
def base_en(it):
    b=it.get('base') or ''
    m=re.search(r'\(([^()]+)\)$',b);return m.group(1) if m else (b or None)
stat={'u':0,'boss':0,'r':0,'miss':[]}
def enrich(it):
    u=it.get('r')=='unique'
    info=parse(EN(it)) if u else None
    b=None
    if not u or not info:
        b=parse(base_en(it) or EN(it)) if (base_en(it) or not u) else None
    if u:stat['u']+=1
    if info:
        for k in ('props','req','fx','flav'):
            if info.get(k):it[k]=info[k]
        s=src_of(info.get('lim'))
        if s:it['src']=s;stat['boss']+=s['k']=='boss'
    elif u:stat['miss'].append(EN(it))
    if b:
        stat['r']+=1
        if b.get('props'):it['props']=b['props']
        if b.get('req'):it['req']=b['req']
        if b.get('fx'):it['imp']=b['fx']   # implícitos da base
def walk(o):
    if isinstance(o,dict):
        if 'n' in o and 'r' in o:enrich(o)
        for v in o.values():
            if isinstance(v,(dict,list)):walk(v)
    elif isinstance(o,list):
        for v in o:walk(v)
for f in sorted(glob.glob(C+'builds/eq/*.json')):
    d=json.load(open(f))
    for ph in d['fases']:walk(ph['sets'])
    json.dump(d,open(f,'w'),ensure_ascii=False,separators=(',',':'))
    print(os.path.basename(f),flush=True)
print('únicos',stat['u'],'com chefe fixo',stat['boss'],'bases',stat['r'],'sem página',sorted(set(stat['miss'])))
