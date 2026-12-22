"""Separa os nós de Weapon Set I/II (entradas {"id":n,"set":1|2} do histórico do Maxroll) nas builds de PoE 2."""
import json,glob,os,re,sys
FRESH='/tmp/claude-0/s/760956131925/scratchpad/mxr/fresh/'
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
OURN={n[0] for n in json.load(open(SITE+'tree-data.json'))['nodes']}
tot=0;fx=0;bl=set()
for f in sorted(glob.glob(SITE+'builds/*.json')):
    b=json.load(open(f))
    if not isinstance(b,dict) or 'fases' not in b:continue
    m=re.search(r'planner/([a-z0-9]+)',b.get('planner') or '')
    if not m or not os.path.exists(FRESH+'p_'+m.group(1)+'.json'):continue
    D=json.load(open(FRESH+'p_'+m.group(1)+'.json'));d=D['data'];d=json.loads(d) if isinstance(d,str) else d
    P=d['profiles'];ch=False
    for fa in b['fases']:
        t=fa.get('tree') or {};cur=set(t.get('m',[]))|set(t.get('s1',[]))|set(t.get('s3',[]))
        if not cur:continue
        best=None
        for p in P:
            pv=p['passives']['variants'][p['passives'].get('active',0)] if p['passives'].get('variants') else None
            if not pv:continue
            st=walk(pv.get('history',[]));keys={k for k in st if k in cur}
            if len(keys)>=len(cur)*0.8 and (best is None or len(keys)>best[0]):best=(len(keys),st)
        tot+=1
        if not best:continue
        st=best[1];s1=[n for n,v in st.items() if v==1 and n in OURN];s3=[n for n,v in st.items() if v==2 and n in OURN]
        if s1 or s3:
            t['m']=[n for n in t.get('m',[])+t.get('s1',[])+t.get('s3',[]) if st.get(n,0) not in (1,2)]
            t['s1']=s1;t['s3']=s3;fx+=1;ch=True;bl.add(b['id'])
    if ch:json.dump(b,open(f,'w'),ensure_ascii=False,separators=(',',':'))
print('fases vistas',tot,'fases com weapon set',fx,'builds',len(bl))
