"""Separa os nós de Weapon Set I/II/III (entradas {"id":n,"set":1|2|3} do histórico do Maxroll) nas builds de PoE 2.
Cada fase é casada com o perfil do Maxroll na mesma ordem da importação (txt/<id>.json 'perfis');
sem txt, usa o perfil com mais nós em comum."""
import json,glob,os,re,sys
SC='/tmp/claude-0/s/760956131925/scratchpad/mxr/'
SITE=sys.argv[1] if len(sys.argv)>1 else '/home/user/cyclone-duelist-estudo/'
def walk(h):
    st={}
    def go(x):
        if isinstance(x,int):st[x]=0
        elif isinstance(x,dict):
            if isinstance(x.get('id'),int):st[x['id']]=x.get('set') or 0
            for y in x.get('add',[]):go(y)
            for y in x.get('remove',[]):
                y=y.get('id') if isinstance(y,dict) else y
                st.pop(y,None)
        elif isinstance(x,list):
            for y in x:go(y)
    go(h);return st
def pst(p):
    pa=p.get('passives') or {}
    if not pa.get('variants'):return None
    return walk(pa['variants'][pa.get('active',0)].get('history',[]))
OURN={n[0] for n in json.load(open(SITE+'tree-data.json'))['nodes']}
fx=0;bl=set();log=[]
for f in sorted(glob.glob(SITE+'builds/*.json')):
    b=json.load(open(f))
    if not isinstance(b,dict) or 'fases' not in b:continue
    m=re.search(r'planner/([a-z0-9]{8})',b.get('planner') or '')
    if not m:continue
    fp=next((x for x in (SC+'fresh/p_'+m.group(1)+'.json',SC+'p_'+m.group(1)+'.json') if os.path.exists(x)),None)
    if not fp:continue
    d=json.load(open(fp))['data'];d=json.loads(d) if isinstance(d,str) else d
    P=d['profiles']
    tx=SC+'txt/'+b['id']+'.json'
    if os.path.exists(tx):
        keep=json.load(open(tx)).get('perfis')
        if keep:P=[p for p in P if p['name'] in keep]
    S=[pst(p) for p in P]
    byOrder=len(S)==len(b['fases'])
    for i,fa in enumerate(b['fases']):
        t=fa.get('tree') or {};cur=t.get('m',[])+t.get('s1',[])+t.get('s3',[])+t.get('w3',[])
        if not cur:continue
        st=S[i] if byOrder else max((x for x in S if x),key=lambda x:len(set(x)&set(cur)),default=None)
        if not st:continue
        g=lambda k:[n for n,v in st.items() if v==k and n in OURN]
        s1,s3,w3=g(1),g(2),g(3)
        old=(len(t.get('s1',[])),len(t.get('s3',[])),len(t.get('w3',[])))
        t['m']=[n for n in dict.fromkeys(cur) if st.get(n,0)==0]
        t['s1'],t['s3']=s1,s3
        if w3:t['w3']=w3
        else:t.pop('w3',None)
        if (len(s1),len(s3),len(w3))!=old:fx+=1;bl.add(b['id']);log.append((b['id'],fa['tab'],old,(len(s1),len(s3),len(w3)),'ordem' if byOrder else 'semelhança'))
    json.dump(b,open(f,'w'),ensure_ascii=False,separators=(',',':'))
for l in log:print(*l)
print('fases alteradas',fx,'builds',len(bl))
