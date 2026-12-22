"""Ressincroniza a árvore de cada fase das builds PoE 2 com o perfil atual do Maxroll.
Respeita nós removidos no histórico, separa Weapon Set I/II/III e guarda a ascendência da fase
(fa['ascN'] quando a fase usa outra ascendência que a da build)."""
import json,glob,os,re,sys
SC='/tmp/claude-0/s/760956131925/scratchpad/mxr/'
SITE=sys.argv[1] if len(sys.argv)>1 else '/home/user/cyclone-duelist-estudo/'
T=json.load(open('/tmp/claude-0/s/760956131925/scratchpad/dl/tree_us.json'));TN=T['nodes']
ANM={}
for c in T['classes']:
    for i,a in enumerate(c.get('ascendancies') or []):
        nm=a.get('name') if isinstance(a,dict) else a
        if nm:ANM[c['name']+str(i+1)]=nm
OURN={n[0] for n in json.load(open(SITE+'tree-data.json'))['nodes']}
def walk(h):
    st={}
    def go(x):
        if isinstance(x,int):st[x]=st.get(x,0)
        elif isinstance(x,dict):
            if isinstance(x.get('id'),int):st[x['id']]=x.get('set') or 0
            for y in x.get('add',[]):go(y)
            for y in x.get('remove',[]):
                st.pop(y.get('id') if isinstance(y,dict) else y,None)
        elif isinstance(x,list):
            for y in x:go(y)
    go(h);return st
def pst(p):
    pa=p.get('passives') or {}
    if not pa.get('variants'):return None
    return walk(pa['variants'][pa.get('active',0)].get('history',[]))
log=[];nb=0
for f in sorted(glob.glob(SITE+'builds/*.json')):
    b=json.load(open(f))
    if not isinstance(b,dict) or 'fases' not in b:continue
    m=re.search(r'planner/([a-z0-9]{8})',b.get('planner') or '')
    fp=m and next((x for x in (SC+'fresh/p_'+m.group(1)+'.json',SC+'p_'+m.group(1)+'.json') if os.path.exists(x)),None)
    if not fp:log.append((b['id'],'sem planner do Maxroll: mantido'));continue
    d=json.load(open(fp))['data'];d=json.loads(d) if isinstance(d,str) else d
    P=d['profiles'];tx=SC+'txt/'+b['id']+'.json'
    keep=json.load(open(tx)).get('perfis') if os.path.exists(tx) else None
    if keep:P=sorted([p for p in P if p['name'] in keep],key=lambda p:keep.index(p['name']))
    if len(P)!=len(b['fases']):log.append((b['id'],'perfis',len(P),'fases',len(b['fases']),'— mantido'));continue
    ch=0
    for fa,p in zip(b['fases'],P):
        st=pst(p)
        if st is None:continue
        aid=p.get('ascendancy');an=ANM.get(aid)
        t=fa.get('tree') or {}
        old=(len(t.get('m',[])),len(t.get('s1',[])),len(t.get('s3',[])),len(t.get('w3',[])),len(t.get('a',[])))
        mainN=[n for n in st if str(n) in TN and not TN[str(n)].get('ascendancyName') and n in OURN]
        g=lambda k:[n for n in mainN if st[n]==k]
        a=[n for n in st if str(n) in TN and TN[str(n)].get('ascendancyName')==aid]
        nt={'m':g(0),'s1':g(1),'s3':g(2),'a':a}
        if g(3):nt['w3']=g(3)
        new=(len(nt['m']),len(nt['s1']),len(nt['s3']),len(nt.get('w3',[])),len(a))
        fa['tree']=nt
        fa['nt']=[TN[str(n)]['name'] for n in mainN if TN[str(n)].get('isNotable') or TN[str(n)].get('isKeystone')]
        fa['asc']=[TN[str(n)]['name'] for n in a if TN[str(n)].get('isNotable')]
        if an and an!=b.get('ascN'):fa['ascN']=an
        else:fa.pop('ascN',None)
        if new!=old:ch+=1;log.append((b['id'],fa['tab'],old,'->',new,fa.get('ascN','')))
    if ch:nb+=1
    json.dump(b,open(f,'w'),ensure_ascii=False,separators=(',',':'))
for l in log:print(*l)
print('builds alteradas',nb)
