"""Corrige nomes de gemas das builds PoE2 (Maxroll usa IDs internos antigos):
nome oficial atual pelo gameId (PoB2 Gems.lua), criatura de Spectre/Companion,
nome PT e ícone pelo poe2db; ícones novos entram no fim do atlas icons/p2g-atlas.webp."""
import json,glob,os,re,sys,hashlib,subprocess,html
S='/tmp/claude-0/s/760956131925/scratchpad/';C='/home/user/cyclone-duelist-estudo/'
sys.path.insert(0,'/home/user/poe2-f-site/tools');import pobdata
sys.path.insert(0,S+'mxr');import phnames as FE
M=json.load(open(S+'pob2g/gid2name.json'))
def lst(f):
    s=open(f,errors='ignore').read();R={}
    for m in re.finditer(r'<a href="([^"]+)" data-hover2="[^"]*"><img height="44" loading="lazy" src="([^"]+)"></a></div><figcaption[^>]*><a class="[^"]*" data-hover="[^"]*" href="/(?:pt|us)/[^"]+">([^<]+)</a>',s):
        R[m.group(1)]=(html.unescape(m.group(3)).strip(),m.group(2))
    return R
G={}
for k in ['Support_Gems','Skill_Gems','Spirit_Gems']:
    P=lst(S+'pt/L_'+k+'.html') if os.path.exists(S+'pt/L_'+k+'.html') else {};E=lst(S+'pt/E_'+k+'.html')
    for sl,(en,img) in E.items():G.setdefault(en,{'pt':P.get(sl,(None,))[0],'img':img})
OLD=json.load(open(S+'mxr/eq/p2names.json'))
def name(x):
    gid=x['id'];n=M.get(gid) or M.get(gid.replace('/Gem/','/Gems/')) or pobdata.gem_name(gid)
    if '{0}' in n:n=n.replace('{0}',x.get('minion') or '').rstrip(': ').strip()
    return n
def ptimg(en):
    base=re.sub(r': .*$',': {0}',en)
    v=G.get(en) or G.get(base) or OLD.get(en) or {}
    pt=v.get('pt')
    if pt and base!=en and '{0}' in pt:pt=pt.replace('{0}',en.split(': ',1)[1])
    return pt,v.get('img')
# índice antigo nome->si (para reaproveitar ícones já no atlas)
SI={};maxi=-1
files=[f for f in glob.glob(C+'builds/*.json') if not f.endswith('index.json')]+[C+'builds/eq/cyclone-duelist.json']
def eqof(b,f):return b if f.endswith('eq/cyclone-duelist.json') else b.get('eq')
for f in files:
    b=json.load(open(f));eq=eqof(b,f)
    if not eq:continue
    for ph in eq.get('fases',[]):
        for st in ph.get('gems',[]):
            for g in st['g']:
                for o in [g['s']]+g['sup']:
                    if 'si' in o:SI.setdefault(o['en'],o['si']);maxi=max(maxi,o['si'])
NEWU={}
def info(en,kind):
    o={'en':en,'k':kind};pt,img=ptimg(en)
    if pt and pt!=en:o['n']=pt
    if en in SI:o['si']=SI[en]
    elif img:NEWU.setdefault(img,[]).append(o)
    return o
SPI={K for K in G if False}
REN={};chg=0;skip=[];BB={}
for f in files:
    if f.endswith('eq/cyclone-duelist.json'):continue
    b=json.load(open(f));eq=b.get('eq')
    m=re.search(r'planner/([a-z0-9]{8})',b.get('planner') or '')
    if not eq or not m:continue
    fp=S+'mxr/fresh/p_'+m.group(1)+'.json'
    if not os.path.exists(fp):skip.append(b['id']);continue
    d=json.load(open(fp))['data'];d=json.loads(d) if isinstance(d,str) else d
    if len(d['profiles'])!=len(eq['fases']):skip.append((b['id'],len(d['profiles']),len(eq['fases'])));continue
    for ph,pr in zip(eq['fases'],d['profiles']):
        steps=[]
        for st in pr['skills'].get('steps') or []:
            g=[]
            for s in st.get('skills',[]):
                gs=[x for x in (s.get('gems') or []) if x and x.get('id')]
                if not gs:continue
                old=[pobdata.gem_name(x['id']) for x in gs];new=[name(x) for x in gs]
                for a,c in zip(old,new):
                    if a!=c:REN[a]=c if '{0}' not in a else REN.get(a,c)
                if new[0].startswith(('Player Default','Default')):continue
                kind='spi' if (G.get(new[0]) and 'Spirit' in '') else 'sk'
                g.append({'s':info(new[0],kind),'lv':gs[0].get('level'),'ws':s.get('weaponSet'),'sup':[info(n,'sup') for n,x in zip(new[1:],gs[1:]) if 'Support' in x['id']]})
            steps.append({'t':FE.ptph(st.get('name','').strip() or 'Etapa'),'g':g})
        # mantém o tipo (sk/spi) que já estava, pelo nome antigo
        oldk={}
        for st in ph.get('gems',[]):
            for gg in st['g']:oldk[gg['s']['en']]=gg['s'].get('k')
        for st in steps:
            for gg in st['g']:
                for a,c in REN.items():
                    if c==gg['s']['en'] and a in oldk:gg['s']['k']=oldk[a]
                if gg['s']['en'] in oldk:gg['s']['k']=oldk[gg['s']['en']]
        ph['gems']=steps;chg+=1
    # listas da build (formato do importador)
    def fix(v):
        if isinstance(v,str):return REN.get(v,v) if '{0}' not in v else v
        if isinstance(v,list):return [fix(x) for x in v]
        if isinstance(v,dict):return {k:(fix(x) if k!='eq' else x) for k,x in v.items()}
        return v
    for fa in b['fases']:
        for k in ('gems','rot','supOrd'):
            if k in fa:fa[k]=fix(fa[k])
    for k in ('skillsAll','gl'):
        if k in b:b[k]=fix(b[k])
    BB[f]=b
# ícones novos no fim do atlas
from PIL import Image
A=Image.open(C+'icons/p2g-atlas.webp').convert('RGBA');T=48;cols=A.width//T
n0=maxi+1;urls=list(NEWU);need=n0+len(urls);rows=(need+cols-1)//cols
if rows*T>A.height:
    B=Image.new('RGBA',(A.width,rows*T),(0,0,0,0));B.paste(A,(0,0));A=B
os.makedirs(S+'mxr/gi',exist_ok=True);ok=0
for j,u in enumerate(urls):
    p=S+'mxr/gi/'+hashlib.md5(u.encode()).hexdigest()+'.img'
    if not os.path.exists(p):subprocess.run(['curl','-s','-f','-A','Mozilla/5.0','-o',p,u])
    try:im=Image.open(p).convert('RGBA')
    except Exception:continue
    i=n0+j;im.thumbnail((T,T),Image.LANCZOS);A.paste(im,((i%cols)*T+(T-im.width)//2,(i//cols)*T+(T-im.height)//2))
    for o in NEWU[u]:o['si']=i
    ok+=1
A.save(C+'icons/p2g-atlas.webp','WEBP',quality=82,method=6)
# grava de novo com si e gatlas atualizados
for f,b in BB.items():
    if b.get('eq'):b['eq']['gatlas']={'f':'icons/p2g-atlas.webp','c':cols,'r':A.height//T}
    json.dump(b,open(f,'w'),ensure_ascii=False,separators=(',',':'))
cy=json.load(open(C+'builds/eq/cyclone-duelist.json'));cy['gatlas']={'f':'icons/p2g-atlas.webp','c':cols,'r':A.height//T};json.dump(cy,open(C+'builds/eq/cyclone-duelist.json','w'),ensure_ascii=False,separators=(',',':'))
print('fases de equipamento refeitas',chg,'| renomeadas',len(REN),'| ícones novos',ok,'de',len(urls),'| pulei',skip)
for a,c in sorted(REN.items())[:60]:print('  ',a,'->',c)
