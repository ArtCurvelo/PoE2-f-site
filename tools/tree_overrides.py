"""Nós da árvore de PoE 2 que mudam por classe (overridePairs + skillOverrides do tree_us.json oficial).
Grava em tree-data.json: ov = {Classe: {nodeId: [nome, [stats], iconIdx]}} só onde nome/efeito diferem da versão base."""
import json,re,sys
S='/tmp/claude-0/s/760956131925/scratchpad/';C='/home/user/cyclone-duelist-estudo/'
T=json.load(open(S+'dl/tree_us.json'));O=T['skillOverrides'];N=T['nodes']
D=json.load(open(C+'tree-data.json'))
ours={n[0]:n for n in D['nodes']}
clean=lambda s:re.sub(r'\[([^\]|]*\|)?([^\]]*)\]',r'\2',s)
ico={}
for k,v in N.items():
    if k.isdigit() and int(k) in ours and v.get('icon'):ico.setdefault(v['icon'],ours[int(k)][5])
ov={};tot=0;noico=0
for c in T['classes']:
    P=c.get('overridePairs') or {};m={}
    for nid,sid in P.items():
        b=N.get(nid,{});o=O.get(str(sid),{})
        if int(nid) not in ours or not o:continue
        if (b.get('name'),b.get('stats'))==(o.get('name'),o.get('stats')):continue
        ix=ico.get(o.get('icon'))
        if ix is None:ix=ours[int(nid)][5];noico+=1
        m[int(nid)]=[o.get('name',''),[clean(x) for x in o.get('stats',[])],ix]
    if m:ov[c['name']]=m;tot+=len(m)
D['ov']=ov
json.dump(D,open(C+'tree-data.json','w'),ensure_ascii=False,separators=(',',':'))
print({k:len(v) for k,v in ov.items()},'total',tot,'sem ícone próprio',noico)
