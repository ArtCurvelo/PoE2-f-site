"""Gemas de cada etapa (todas as fases) das builds PoE2 -> campo 'gems' em builds/eq/<id>.json + atlas de ícones de gemas."""
import json,glob,os,re,sys,subprocess,hashlib,html,concurrent.futures as cf
S='/tmp/claude-0/s/760956131925/scratchpad/';C='/home/user/cyclone-duelist-estudo/'
sys.path.insert(0,'/home/user/poe2-f-site/tools');import pobdata
sys.path.insert(0,S+'mxr');import names_p2 as NP
K=lambda t:re.sub(r'[^a-z0-9]','',(t or '').lower())
P=json.load(open(S+'mxr/eq/p2names.json'));PK={K(k):v for k,v in P.items()}
SPI={K(html.unescape(re.sub(r'_',' ',h))) for h in re.findall(r'href="(?:/pt/)?([A-Z][^"#?/]*)"',open(S+'pt/L_Spirit_Gems.html',encoding='utf-8').read())}
SUPN={K(x['n']):x['n'] for x in json.load(open(C+'supports-data.json'))}
for x in json.load(open(C+'supports-data.json')):
    for l in x.get('lv',[]):SUPN[K(l[0])]=l[0]
def info(en,kind,ico=None):
    v=P.get(en) or PK.get(K(en)) or NP.look(en) or {}
    o={'en':en,'k':kind}
    if v.get('pt') and v['pt']!=en:o['n']=v['pt']
    u=v.get('img') or ico
    if u:o['u']=u
    return o
def kind_sk(en):return 'spi' if K(en) in SPI else 'sk'
def maxroll(pid):
    d=json.load(open(S+f'mxr/fresh/p_{pid}.json'));data=json.loads(d['data']) if isinstance(d.get('data'),str) else d['data']
    out=[]
    for pr in data['profiles']:
        steps=[]
        for st in pr['skills']['steps']:
            g=[]
            for s in st['skills']:
                gs=s.get('gems') or []
                if not gs:continue
                nm=[pobdata.gem_name(x['id']) for x in gs if x.get('id')]
                if not nm or nm[0].startswith(('Player Default','Default')):continue
                main=nm[0];sup=[n for n,x in zip(nm[1:],gs[1:]) if 'Support' in x['id']]
                g.append({'s':info(main,kind_sk(main)),'lv':gs[0].get('level'),'ws':s.get('weaponSet'),'sup':[info(n,'sup') for n in sup]})
            steps.append({'t':st.get('name','').strip() or 'Etapa','g':g})
        out.append(steps)
    return out
def mob(f):
    import mob_eq_state as M
    d=M.state(f);V=[];TT={}
    def walk(o):
        if isinstance(o,dict):
            if 'buildVariants' in o and not V:V.append(o['buildVariants'])
            if 'title' in o and 'id' in o and isinstance(o.get('title'),str) and 'childrenIds' in o:TT[o['id']]=o['title']
            for v in o.values():walk(v)
        elif isinstance(o,list):
            for v in o:walk(v)
    walk(d);res={}
    for v in V[0]['values']:
        t=TT.get(v['id'])
        if not t or not v.get('equipment'):continue
        g=[]
        for x in ((v.get('skillGems') or {}).get('gems') or []):
            a=x.get('activeSkill') or {}
            if not a.get('name'):continue
            sup=[]
            for s in x.get('subSkills') or []:
                en=SUPN.get(K(s['gemSlug'])) or s['gemSlug'].replace('-',' ').title().replace(' Ii',' II').replace(' Iii',' III').replace(' I ',' I ')
                en=re.sub(r'\bIi\b','II',re.sub(r'\bIii\b','III',en))
                sup.append(info(en,'sup',s.get('iconURL')))
            g.append({'s':info(a['name'],kind_sk(a['name']),a.get('gemIconURL') or a.get('iconURL')),'lv':a.get('level'),'ws':x.get('weaponSet'),'sup':sup})
        res[t]=g
    return res
# --- gerar
import importlib.util
spec=importlib.util.spec_from_file_location('mob_eq_state',S+'mob/mob_state.py')
open(S+'mob/mob_state.py','w').write("""import json\ndef state(f):\n    s=open(f,encoding='utf-8').read();i=s.index('window.__PRELOADED_STATE__');j=s.index('=',i)+1;k=s.index('</script>',j)\n    return json.loads(s[j:k].strip().rstrip(';'))\n""")
sys.path.insert(0,S+'mob');import mob_state as _m;sys.modules['mob_eq_state']=_m
U='/root/.claude/uploads/43088f6d-5b38-54a2-831e-9bcbfdba7118/'
MOB={'cyclone-duelist':glob.glob(U+'7fdef9fe-*.html')[0],'edc-infernalist':glob.glob(U+'c875de35-*.html')[0]}
import phnames as FE
URLS={}
for f in sorted(glob.glob(C+'builds/eq/*.json')):
    d=json.load(open(f));bid=d['id']
    if bid in MOB:
        src=json.load(open(S+f'mxr/eq/{bid}.json'));R=mob(MOB[bid])
        # mesma ordem das fases do arquivo final: casa pelo título traduzido
        tmap={FE.ptph(t):g for t,g in R.items()}
        for ph in d['fases']:ph['gems']=[{'t':'Gemas','g':tmap.get(ph['t'],[])}]
    else:
        b=json.load(open(C+f'builds/{bid}.json'));pid=b['planner'].rstrip('/').split('/')[-1]
        R=maxroll(pid)
        for ph,st in zip(d['fases'],R):
            for s in st:s['t']=FE.ptph(s['t'])
            ph['gems']=st
    for ph in d['fases']:
        for st in ph['gems']:
            for g in st['g']:
                for o in [g['s']]+g['sup']:
                    if o.get('u'):URLS[o['u']]=1
    json.dump(d,open(f,'w'),ensure_ascii=False,separators=(',',':'))
    print(bid,[(p['t'],[(s['t'],len(s['g'])) for s in p['gems']]) for p in d['fases']][:3])
# atlas de gemas
T=48;os.makedirs(S+'mxr/gi',exist_ok=True)
def dl(u):
    p=S+'mxr/gi/'+hashlib.md5(u.encode()).hexdigest()+'.img'
    if not os.path.exists(p):subprocess.run(['curl','-s','-f','-A','Mozilla/5.0','-o',p,u])
    return u,p if os.path.exists(p) else None
with cf.ThreadPoolExecutor(4) as ex:got=dict(ex.map(dl,list(URLS)))
from PIL import Image
ok=[u for u,p in got.items() if p];cols=20;rows=(len(ok)+cols-1)//cols
A=Image.new('RGBA',(cols*T,rows*T),(0,0,0,0));IX={}
for i,u in enumerate(ok):
    try:im=Image.open(got[u]).convert('RGBA')
    except Exception:continue
    im.thumbnail((T,T),Image.LANCZOS);A.paste(im,((i%cols)*T+(T-im.width)//2,(i//cols)*T+(T-im.height)//2));IX[u]=i
A.save(C+'icons/p2g-atlas.webp','WEBP',quality=82,method=6)
for f in glob.glob(C+'builds/eq/*.json'):
    d=json.load(open(f))
    for ph in d['fases']:
        for st in ph['gems']:
            for g in st['g']:
                for o in [g['s']]+g['sup']:
                    u=o.pop('u',None)
                    if u in IX:o['si']=IX[u]
    d['gatlas']={'f':'icons/p2g-atlas.webp','c':cols,'r':rows}
    json.dump(d,open(f,'w'),ensure_ascii=False,separators=(',',':'))
print('icones gemas',len(IX),'de',len(URLS),A.size,os.path.getsize(C+'icons/p2g-atlas.webp')//1024,'KB')
